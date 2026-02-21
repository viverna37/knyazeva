import asyncio
from datetime import date, timedelta
from typing import Any

from aiogram import Router, F
from aiogram.enums import ContentType
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery


from aiogram.utils.keyboard import InlineKeyboardBuilder

from config import Config
from database.db import DataBase
from database.models import User, UserSubscription, UserBalance
from keyboards.inline_keyboards.ikb import IKB
from states.admin_states import AdminStates

router = Router()


@router.callback_query(F.data.startswith("approve_"))
async def approve(callback: CallbackQuery, db: DataBase):
    user_id = int(callback.data.split("_")[-2])
    type_subscription = int(callback.data.split("_")[-3])
    points = int(callback.data.split("_")[-1])
    user_balance = await db.get_from_db(UserBalance, filters={"user_id": user_id})
    await db.delete_from_db(UserSubscription, filters={"user_id": user_id}, delete_all=True)
    await db.add_to_db(UserSubscription(user_id=user_id, type_subscription=type_subscription,
                                        date_ended=date.today() + timedelta(days=30), is_active=True))
    await db.update_db(UserBalance, filters={'user_id': user_id},
                       update_data={'balance': int(user_balance[0].balance) - points})
    await callback.bot.send_message(user_id, "Ваша подписка успешно активирована"),
    await callback.message.edit_caption("Подписка выдана")
    await callback.message.edit_reply_markup(None)


@router.callback_query(F.data.startswith("review_"))
async def approve(callback: CallbackQuery, db: DataBase, config: Config):
    user_id = int(callback.data.split("_")[1])
    points = int(callback.data.split("_")[2])

    if callback.message.text:
        await callback.message.bot.send_message(
            chat_id=config.tg_bot.review_channel,
            text=callback.message.text
        )
    elif callback.message.voice:
        await callback.message.bot.send_voice(
            chat_id=config.tg_bot.review_channel,
            voice=callback.message.voice.file_id,
            caption=callback.message.caption
        )
    elif callback.message.video_note:
        await callback.message.bot.send_video_note(
            chat_id=config.tg_bot.review_channel,
            video_note=callback.message.video_note.file_id,
        )

    await callback.message.edit_reply_markup(None)

    user_balance = await db.get_from_db(UserBalance, filters={'user_id': user_id})
    print(user_balance)
    await db.update_db(UserBalance, filters={"user_id": user_id},
                       update_data={"balance": int(user_balance[0].balance) + points})

    await callback.bot.send_message(user_id,
                                    f"Ваш отзыв был проверен и опубликован администрацией, вам начислено {points} баллов")

@router.callback_query(F.data.startswith("reviewreject_"))
async def approve(callback: CallbackQuery, db: DataBase, config: Config):
    user_id = int(callback.data.split("_")[1])
    await callback.bot.send_message(user_id,"Ваш отзыв был отклонен администрацией")
@router.message(F.text == "/admin")
async def admin(message: Message, config):
    if message.from_user.id in config.tg_bot.admin_ids:
        await message.answer("👨‍💻 Админ-панель\nВыберите действие:",
                             reply_markup=await IKB.Admin.admin_main_menu())


@router.callback_query(F.data == "admin_back")
async def start_broadcast(callback: CallbackQuery, state: FSMContext, config):
    await state.clear()
    if callback.from_user.id in config.tg_bot.admin_ids:
        await callback.message.edit_text("👨‍💻 Админ-панель\nВыберите действие:",
                             reply_markup=await IKB.Admin.admin_main_menu())

@router.callback_query(F.data == "admin_broadcast")
async def start_broadcast(callback: CallbackQuery, state: FSMContext):
    await state.set_state(AdminStates.waiting_for_broadcast_text)
    await callback.message.edit_text("📝 Отправьте текст для рассылки:")


@router.callback_query(F.data == "admin_broadcast_photo")
async def start_broadcast_photo(callback: CallbackQuery, state: FSMContext):
    await state.set_state(AdminStates.waiting_for_broadcast_image)
    await callback.message.edit_text("🖼 Отправьте картинку для рассылки:")


@router.callback_query(F.data == "admin_broadcast_video")
async def start_broadcast_video(callback: CallbackQuery, state: FSMContext):
    await state.set_state(AdminStates.waiting_for_broadcast_video)
    await callback.message.edit_text("🎥 Отправьте видео для рассылки:")

### — MEDIA CAPTURE

@router.message(AdminStates.waiting_for_broadcast_image, F.photo)
async def receive_image(message: Message, state: FSMContext):
    await state.update_data(media_type="photo", file_id=message.photo[-1].file_id)
    await state.set_state(AdminStates.waiting_for_broadcast_media_text)
    await message.answer("✍️ Отправьте подпись к картинке или ❌ для отмены:",
                         reply_markup=InlineKeyboardBuilder().button(text="❌ Отмена", callback_data="admin_back").as_markup())


@router.message(AdminStates.waiting_for_broadcast_video, F.video)
async def receive_video(message: Message, state: FSMContext):
    await state.update_data(media_type="video", file_id=message.video.file_id)
    await state.set_state(AdminStates.waiting_for_broadcast_media_text)
    await message.answer("✍️ Отправьте подпись к видео или ❌ для отмены:",
                         reply_markup=InlineKeyboardBuilder().button(text="❌ Отмена", callback_data="admin_back").as_markup())


### — UNIVERSAL SENDER

@router.message(AdminStates.waiting_for_broadcast_text)
async def process_text_broadcast(message: Message, state: FSMContext, db: DataBase):
    await run_broadcast(message, state, db, text_only=True)


@router.message(AdminStates.waiting_for_broadcast_media_text)
async def process_media_broadcast(message: Message, state: FSMContext, db: DataBase):
    await run_broadcast(message, state, db, text_only=False)


### — CORE BROADCAST LOGIC

async def run_broadcast(message: Message, state: FSMContext, db: DataBase, text_only: bool = False):
    if message.text == "❌ Отмена":
        await state.clear()
        await message.answer("❌ Рассылка отменена", reply_markup=await IKB.Admin.admin_main_menu())
        return

    data = await state.get_data()
    users = await db.get_from_db(User)
    success, failed = 0, 0
    status_message = await message.answer("⏳ Начинаем рассылку...")

    for user in users:
        try:
            if text_only:
                await message.bot.send_message(user.user_id, message.text, reply_markup=await IKB.User.get_main_menu())
            else:
                media_type = data.get("media_type")
                file_id = data.get("file_id")
                if media_type == "photo":
                    await message.bot.send_photo(user.user_id, photo=file_id, caption=message.text, reply_markup=await IKB.User.get_main_menu())
                elif media_type == "video":
                    await message.bot.send_video(user.user_id, video=file_id, caption=message.text, reply_markup=await IKB.User.get_main_menu())
            success += 1
        except Exception as e:
            print(f"Failed to send to {user.user_id}: {e}")
            failed += 1

        if (success + failed) % 5 == 0:
            await status_message.edit_text(
                f"✉️ Отправлено: {success}\n❌ Ошибок: {failed}"
            )
        await asyncio.sleep(0.07)

    await status_message.edit_text(
        f"✅ Рассылка завершена!\n\n📊 Статистика:\n✓ Успешно: {success}\n❌ Ошибок: {failed}\n📱 Всего пользователей: {len(users)}"
    )

    await state.clear()
    await message.answer("👨‍💻 Админ-панель\nВыберите действие:", reply_markup=await IKB.Admin.admin_main_menu())


@router.callback_query(F.data == "count_people")
async def start_broadcast(callback: CallbackQuery, db: DataBase):
    users = await db.get_from_db(User)
    await callback.message.edit_text(f"В бот зарегистрировалось: {len(users)} человек", reply_markup=await IKB.Admin.admin_main_menu())

@router.callback_query(F.data == "check_balance")
async def start_broadcast(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("Введи username пользователя или tg_id", reply_markup=await IKB.Admin.admin_cancel())
    await state.set_state(AdminStates.waiting_username)

@router.message(AdminStates.waiting_username)
async def process_broadcast_image_text(message: Message, state: FSMContext, db: DataBase):
    await state.clear()
    user_id = message.text
    try:
        user_id = int(user_id)
        user_data = await db.get_from_db(User, filters={"user_id": user_id})
        user_balance = await db.get_from_db(UserBalance, filters={"user_id": user_id})

    except Exception as e:
        user_data = await db.get_from_db(User, filters={"username": user_id})
        user_balance = await db.get_from_db(UserBalance, filters={"user_id": user_data[0].user_id})

    await message.answer(f"Баланс пользователя {user_data[0].name}: {user_balance[0].balance}\n балл", reply_markup=await IKB.Admin.admin_main_menu())

@router.callback_query(F.data == "minus_balance")
async def start_broadcast(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("Введи username пользователя или tg_id", reply_markup=await IKB.Admin.admin_cancel())
    await state.set_state(AdminStates.waiting_username_for_minus)

@router.message(AdminStates.waiting_username_for_minus)
async def process_broadcast_image_text(message: Message, state: FSMContext, db: DataBase):
    await state.set_state(AdminStates.waiting_points)
    user_id = message.text
    try:
        user_id = int(user_id)
        user_data = await db.get_from_db(User, filters={"user_id": user_id})
        user_balance = await db.get_from_db(UserBalance, filters={"user_id": user_id})

    except Exception as e:
        user_data = await db.get_from_db(User, filters={"username": user_id})
        user_balance = await db.get_from_db(UserBalance, filters={"user_id": user_data[0].user_id})

    await message.answer(f"Баланс пользователя {user_data[0].name}: {user_balance[0].balance}\n балл\n\nСколько списать?", reply_markup=await IKB.Admin.admin_cancel())
    await state.update_data(user_id=user_data[0].user_id, user_balance=user_balance[0].balance)

@router.message(AdminStates.waiting_points)
async def process_broadcast_image_text(message: Message, state: FSMContext, db: DataBase):
    data = await state.get_data()
    await state.clear()

    await db.update_db(UserBalance, filters={"user_id": int(data.get("user_id"))}, update_data={"balance": int(data.get("user_balance"))-int(message.text)})

    await message.answer(f"Списал {message.text} баллов", reply_markup=await IKB.Admin.admin_main_menu())