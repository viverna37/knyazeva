# handlers/subscriptions.py

from typing import Optional, List, Dict, Union

from aiogram import Router, F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    CallbackQuery,
    Message,
    InlineKeyboardMarkup,
)
from aiogram.utils.keyboard import InlineKeyboardBuilder  # <-- если у тебя aiogram, поправь на aiogram
# ↑ Примечание: в стандартном aiogram импорт должен быть:
# from aiogram.utils.keyboard import InlineKeyboardBuilder

from config import Config
from database.db import DataBase
from database.models import UserSubscription, Referral, UserBalance
from states.user_states import BuySubscriptionStates

router = Router()

# --- Цены тарифов (в рублях) ---
PRICES: Dict[int, int] = {
    0: 0,  # Стандарт — бесплатно
    1: 299,  # Улучшенный
    2: 399,  # Премиум
}

TIER_NAMES: Dict[int, str] = {
    0: "📦 Стандарт",
    1: "✨ Улучшенный",
    2: "👑 Премиум",
}

BENEFITS_TEXT: Dict[int, str] = {
    0: (
        "📦 <b>Стандарт</b>\n"
        "• Карта дня\n"
        "• Тест на уровень стресса\n"
        "• До 3 подсказок в ситуациях ежедневно\n"
        "💰 Бесплатно"
    ),
    1: (
        "✨ <b>Улучшенный</b>\n"
        "• Всё из «Стандарта»\n"
        "• Ежемесячный разбор с учётом даты рождения\n"
        "• Безлимитные подсказки в ситуациях\n"
        "➕ Максимум пользы в вашем ритме"
    ),
    2: (
        "👑 <b>Премиум</b>\n"
        "• Всё из «Улучшенного»\n"
        "• Безлимитная совместимость по числу рождения (партнёр, друзья, коллеги)\n"
        "• Понимание, как строится контакт и доверие"
    ),
}


def calculate_payment(subscription_price: int, user_points: int) -> Dict[str, int]:
    """
    Расчёт списания баллов и итоговой суммы к оплате (в рублях).
    Баллами можно покрыть до 30% цены.
    Возвращает: {"points_deduction": int, "final_price": int}
    """
    max_deduction = int(subscription_price * 0.30)
    points_deduction = min(max(user_points, 0), max_deduction)
    final_price = max(subscription_price - points_deduction, 0)
    return {"points_deduction": points_deduction, "final_price": final_price}


# ===== ЛОКАЛЬНЫЕ ПОМОЩНИКИ (работают через твой get_from_db, БД не трогаю) =====

async def _get_user_points(db: DataBase, user_id: int) -> int:
    recs: Optional[List[UserBalance]] = await db.get_from_db(
        UserBalance,
        filters={"user_id": user_id},
    )
    return recs[0].balance if recs else 0


async def _get_user_subscription(db: DataBase, user_id: int) -> Optional[UserSubscription]:
    recs: Optional[List[UserSubscription]] = await db.get_from_db(
        UserSubscription,
        filters={"user_id": user_id},
    )
    return recs[0] if recs else None


async def _get_referrals_count(db: DataBase, user_id: int) -> int:
    recs: Optional[List[Referral]] = await db.get_from_db(
        Referral,
        filters={"referrer_id": user_id},
    )
    return len(recs or [])


# ===== КНОПКИ / КЛАВИАТУРЫ (Только то, что нужно добавить) =====

class IKB:
    class User:
        @staticmethod
        async def cabinet_keyboard() -> InlineKeyboardMarkup:
            b = InlineKeyboardBuilder()
            b.button(text="🛒 Купить / продлить подписку", callback_data="buy_subscription")
            b.button(text="💎 Узнать преимущества подписки", callback_data="subscription_benefits")
            b.button(text="🏠 В главное меню",
                     callback_data="back_to_main_menu")

            b.adjust(1)
            return b.as_markup()

        @staticmethod
        async def back_to_main_menu_keyboard() -> InlineKeyboardMarkup:
            b = InlineKeyboardBuilder()
            b.button(text="❌ Назад", callback_data="cabinet")
            b.adjust(1)
            return b.as_markup()

        @staticmethod
        async def get_main_menu() -> InlineKeyboardMarkup:
            b = InlineKeyboardBuilder()
            b.button(text="🏠 В главное меню", callback_data="cabinet")
            b.adjust(1)
            return b.as_markup()

        @staticmethod
        async def subscription_benefits_menu() -> InlineKeyboardMarkup:
            """Меню выбора тарифа для просмотра преимуществ."""
            b = InlineKeyboardBuilder()
            b.button(text="📦 Стандарт", callback_data="benefits:0")
            b.button(text="✨ Улучшенный", callback_data="benefits:1")
            b.button(text="👑 Премиум", callback_data="benefits:2")
            b.button(text="❌ Назад", callback_data="cabinet")
            b.adjust(1)
            return b.as_markup()

        @staticmethod
        async def subscription_actions_keyboard(tier: int) -> InlineKeyboardMarkup:
            """Действия под экраном преимуществ: активировать/отзывы/назад."""
            b = InlineKeyboardBuilder()
            if tier in (1, 2):
                b.button(text="🔵 Активировать подписку", callback_data=f"activate_subscription:{tier}")
            b.button(text="⬅️ Назад", callback_data="subscription_benefits")
            b.adjust(1)
            return b.as_markup()

        @staticmethod
        async def back_to_benefits_menu_keyboard() -> InlineKeyboardMarkup:
            b = InlineKeyboardBuilder()
            b.button(text="⬅️ К преимуществам", callback_data="subscription_benefits")
            b.button(text="❌ В кабинет", callback_data="cabinet")
            b.adjust(1)
            return b.as_markup()

    class Admin:
        @staticmethod
        async def check_payment(user_id: int, points: List[int]) -> InlineKeyboardMarkup:
            b = InlineKeyboardBuilder()
            b.button(text="✅ Подтвердить", callback_data=f"admin_confirm:{user_id}")
            b.button(text="❌ Отклонить", callback_data=f"admin_reject:{user_id}")
            b.adjust(2)
            return b.as_markup()


# ===== ХЭНДЛЕРЫ =====

@router.callback_query(F.data == "cabinet")
async def open_cabinet(callback: CallbackQuery, db: DataBase):
    """
    Экран «Кабинет».
    Показываем тип и срок подписки, кол-во рефералов, баллы.
    """
    user_id = callback.from_user.id

    sub = await _get_user_subscription(db, user_id)
    points = await _get_user_points(db, user_id)
    refs_count = await _get_referrals_count(db, user_id)

    sub_until = sub.date_ended if (sub and getattr(sub, "is_active", False)) else "-"
    sub_type_map = {0: "📦 Стандарт", 1: "✨ Улучшенный", 2: "👑 Премиум"}
    sub_type = sub_type_map.get(sub.type_subscription if sub else 0, "📦 Стандарт")

    await callback.message.edit_text(
        f"""Ваш личный кабинет

<b>📅 Подписка активна до:</b> {sub_until}
<b>💎 Формат:</b> {sub_type}
<b>👥 Приглашённые друзья:</b> {refs_count}
<b>🔘 Баллы:</b> {points}""",
        reply_markup=await IKB.User.cabinet_keyboard()
    )


@router.callback_query(F.data == "buy_subscription")
async def start_buy_subscription(callback: CallbackQuery, db: DataBase, state: FSMContext):
    """
    Экран покупки подписки (прямой выбор из двух платных + описание).
    """
    user_id = callback.from_user.id
    points = await _get_user_points(db, user_id)
    sub = await _get_user_subscription(db, user_id)

    # Не даём купить Премиум поверх активного Премиума
    if sub and getattr(sub, "type_subscription", None) == 2:
        await callback.answer("У вас уже активна «Премиум»-подписка. Приходите после окончания.", show_alert=True)
        return

    pay_improved = calculate_payment(PRICES[1], points)
    pay_premium = calculate_payment(PRICES[2], points)

    text = f"""Выберите ваш формат подписки:

📦 <b>Стандарт</b> — для регулярной поддержки
• Карта дня
• Тест на уровень стресса
• До 3 подсказок в ситуациях ежедневно
💰 <i>Доступен бесплатно</i>

✨ <b>Улучшенный</b> — больше деталей
• Всё из «Стандарта»
• Ежемесячный разбор с учётом даты рождения
• Безлимитные подсказки в ситуациях
💰 <i>{pay_improved["final_price"]} ₽ в месяц</i> (спишется баллов: {pay_improved["points_deduction"]})

👑 <b>Премиум</b> — для личных решений
• Всё из «Улучшенного»
• Безлимитная совместимость по числу рождения (партнёр, друзья, коллеги)
• Понимание «как строится контакт и доверие»
💰 <i>{pay_premium["final_price"]} ₽ в месяц</i> (спишется баллов: {pay_premium["points_deduction"]})

🔄 Для активации выполните перевод на карту Сбербанк
<b>2202 2001 1221 6658</b>
Имя: <i>Елизавета Сергеевна К.</i>

📩 После оплаты пришлите сюда скриншот перевода.
После подтверждения подписка активируется автоматически.
"""

    await callback.message.edit_text(
        text,
        reply_markup=await IKB.User.back_to_main_menu_keyboard()
    )

    # Для админа — сохраним расчёты
    await state.set_state(BuySubscriptionStates.waiting)
    await state.update_data(
        price=[pay_improved["final_price"], pay_premium["final_price"]],
        points=[pay_improved["points_deduction"], pay_premium["points_deduction"]],
    )


# === Ветвь «Узнать преимущества подписки 💎» ===

@router.callback_query(F.data == "subscription_benefits")
async def open_subscription_benefits(callback: CallbackQuery):
    await callback.message.edit_text(
        "Выберите подписку, чтобы посмотреть преимущества:",
        reply_markup=await IKB.User.subscription_benefits_menu()
    )


@router.callback_query(F.data.startswith("benefits:"))
async def show_tier_benefits(callback: CallbackQuery, db: DataBase):
    try:
        _, tier_str = callback.data.split(":")
        tier = int(tier_str)
    except Exception:
        await callback.answer("Неверный выбор.", show_alert=True)
        return

    if tier not in (0, 1, 2):
        await callback.answer("Неверный выбор.", show_alert=True)
        return

    text = BENEFITS_TEXT[tier]
    if PRICES[tier] > 0:
        points = await _get_user_points(db, callback.from_user.id)
        pay = calculate_payment(PRICES[tier], points)
        text += (
            f"\n\n💳 <i>Стоимость с учётом баллов:</i> {pay['final_price']} ₽ "
            f"(спишется баллов: {pay['points_deduction']})"
        )

    await callback.message.edit_text(
        text,
        reply_markup=await IKB.User.subscription_actions_keyboard(tier)
    )


@router.callback_query(F.data == "benefits_reviews")
async def show_reviews(callback: CallbackQuery):
    # Заглушка. Можешь заменить на медиа/ссылку.
    await callback.message.answer("📝 Отзывы: скоро добавим подборку. Если нужна ссылка — напиши, вставлю сразу.")


@router.callback_query(F.data.startswith("activate_subscription:"))
async def activate_subscription(callback: CallbackQuery, db: DataBase, state: FSMContext):
    """
    Кнопка «Активировать подписку»: показываем инструкцию и ставим state ожидания скрина.
    """
    try:
        _, tier_str = callback.data.split(":")
        tier = int(tier_str)
    except Exception:
        await callback.answer("Неверный выбор.", show_alert=True)
        return

    if tier not in (1, 2):
        await callback.answer("«Стандарт» — бесплатный, активация не требуется.", show_alert=True)
        return

    sub = await _get_user_subscription(db, callback.from_user.id)
    if sub and getattr(sub, "type_subscription", None) == 2 and tier == 2:
        await callback.answer("У вас уже активна «Премиум»-подписка. Приходите после окончания.", show_alert=True)
        return

    points = await _get_user_points(db, callback.from_user.id)
    pay = calculate_payment(PRICES[tier], points)

    instruction_text = f"""Для активации тарифа {TIER_NAMES[tier]}:

💰 <b>К оплате:</b> {pay['final_price']} ₽ (спишется баллов: {pay['points_deduction']})

🔄 Выполните перевод на карту Сбербанк
<b>2202 2001 1221 6658</b>
Имя: <i>Елизавета Сергеевна К.</i>

📩 После оплаты отправьте сюда <b>скриншот перевода</b>.
После подтверждения подписка активируется автоматически."""

    await callback.message.edit_text(
        instruction_text,
        reply_markup=await IKB.User.back_to_benefits_menu_keyboard()
    )

    # Сохраняем то, что понадобится админам
    await state.set_state(BuySubscriptionStates.waiting)
    await state.update_data(
        chosen_tier=tier,
        price=[pay["final_price"]],
        points=[pay["points_deduction"]],
    )


# === Приём скриншота платежа ===

@router.message(F.photo, StateFilter(BuySubscriptionStates.waiting))
async def receive_payment_screenshot(message: Message, state: FSMContext, config: Config):
    data = await state.get_data()
    prices = data.get("price") or ["—"]
    points = data.get("points") or [0]
    chosen_tier = data.get("chosen_tier")

    await message.answer(
        "Спасибо! Скриншот получен и отправлен администратору на проверку ✅",
        reply_markup=await IKB.User.get_main_menu()
    )

    caption = (
        "Новый платеж\n"
        f"Тариф: {TIER_NAMES.get(chosen_tier, '—')}\n"
        f"Итоговая цена после списания баллов: {prices}\n"
        f"Списанные баллы: {points}"
    )

    await message.bot.send_photo(
        chat_id=config.tg_bot.order_channel,
        photo=message.photo[-1].file_id,
        caption=caption,
        reply_markup=await IKB.Admin.check_payment(message.from_user.id, points)
    )
    await state.clear()


@router.message(StateFilter(BuySubscriptionStates.waiting))
async def waiting_but_not_photo(message: Message):
    await message.answer("Пожалуйста, отправьте скриншот платежа как фото 📷.")
