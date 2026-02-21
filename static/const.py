from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

metaphorical_cards = ['AgACAgIAAxkBAAPGaG_TVCkL4NZMWmeM04lJ9L190H0AAl8GMhuY2HhLepLi3IPObMYBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPHaG_TWiIn4e2jClcYigABd7f-aY60AAJgBjIbmNh4S_mYjFlfaHFRAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAPIaG_TYE8Wlorwph23hdm_UTogdZkAAmEGMhuY2HhLnfsBin5-Q1gBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPJaG_TY3N1BF-_jaczsk-0iwNAQBYAAmIGMhuY2HhLdM-gI5nhpFsBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPKaG_TZhmZhxBMlRqgd5GTDI1XB8EAAmMGMhuY2HhLYyOmoPMJeEYBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPLaG_TfUb6zojKNAABC6WnZxueVLfpAAJmBjIbmNh4S8XEGJ8lV30-AQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAPMaG_TfWNrRbfA7ljYny4N1D_FxGgAAqn1MRtiVIBLvuM-KTJIvlABAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPNaG_TfrtAshPx9PA2QssyzYaOl4YAAmcGMhuY2HhLYPb5q8K9cP0BAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPOaG_TjdAJkOU_xTS-cplnNRcQ2u0AAmgGMhuY2HhLsONnE4mhxuABAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPPaG_TjZhTOPmTuUK0N_hVIHZ2TYoAAmkGMhuY2HhLA55EY3y4MngBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPQaG_TjSIV0sAdF7BR8_jOwDjN19EAAmoGMhuY2HhLd5dPhz9bUNIBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPRaG_TjXRytLYvMH16MIcVcKnMNe4AAmsGMhuY2HhL98brgzzSha8BAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPSaG_TjZ0Ef0iaLQcbHefSQtrTmhEAAmwGMhuY2HhLefmEBuuAo6IBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPTaG_TjoUGIo0JNzwMySWyawd_2DsAAm0GMhuY2HhLnDOTzycMTAoBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPUaG_TjlZVFKIKoYrVr1yw7WNpF48AAm4GMhuY2HhLwmBmYD647ogBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPVaG_TlYReZDV-monXHbCgKNMvVE0AAm8GMhuY2HhLtb_ZCDHuI4gBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPWaG_Tl0JevrEpxc28wRwaLfhIOA0AAnAGMhuY2HhL-YuTyazBGTUBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPXaG_TmXr9MS9nmOM2D5zsmZTcw5cAAnEGMhuY2HhLkwsFnzf-nLQBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPYaG_Tn-GGVMVsz-LfpRRh7duvVBQAAnIGMhuY2HhLR7_9WxigZVgBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPZaG_TrG3bBEtCaax5Du0N_zBrH_EAAnMGMhuY2HhLp3URU0_W35kBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPaaG_TsJIRloNvIeffAhKgwPl6wuUAAnQGMhuY2HhLoounsuuG9I0BAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPbaG_TsrfcFpGC3TbcaLFCwU9Xp1IAAnUGMhuY2HhLCBarMe9xBnYBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPcaG_Ts1SF-EI1A33lSfcXLeZbdj8AAnYGMhuY2HhLnHxNmwF2rUsBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPdaG_TtyOjp57Eub8jTJ5RCn0gBK4AAncGMhuY2HhL-XztwtCfHPUBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPeaG_TuPzpIYseZmB9qGJrQU1jpyIAAngGMhuY2HhLWRV405mJn7ABAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPfaG_TubtaP6-eR3vaiCU074ItRmMAAnkGMhuY2HhL-XpXw79es7sBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPgaG_TunRYu74FitpYX_yWvT6HdYQAAnoGMhuY2HhLU5XemAheVWQBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPhaG_TuzGUB2oOeI_dzJjx8n3jzI8AAnsGMhuY2HhLv_PsBTv_V7IBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPiaG_TvjYytLlQH0DYjFDXgnzGZHkAAnwGMhuY2HhLVNwf6v7wvOgBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPjaG_TwOWXb6UJUoSP5EFaRwNA8I0AAivzMRux84FLfSlo8MHm80UBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPkaG_TwrfSmrBULu6QfhY4QxN9WqwAAqr1MRtiVIBLHk2Sd1Laro8BAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPlaG_TxFY_VJUIrf8fSLI2jaNMezQAAn0GMhuY2HhLjs0ft5IYoGgBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPmaG_Tx1fF2-rb_RX3qdY63Dr9frMAAn4GMhuY2HhLtV0pOqMyqDcBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPnaG_Tyi12QRxxxwd_5M27hFNHpCsAAn8GMhuY2HhLNrYG27b719IBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPoaG_Ty5ozvHyXZ2_tJO2Gf_xm32oAAoAGMhuY2HhL368F5RIF6mIBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPpaG_TzPVVZagzyhh5zsRVnj2oNr4AAoEGMhuY2HhLgfjmFQWkh-IBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPqaG_Tz5bwceEYAn6p4qV-HnoGCwUAAoIGMhuY2HhLGZuiD65KpfYBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPraG_T0hMhNVDvrnYDBYBWTVBJcFgAAqv1MRtiVIBL0753mThi5CQBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPsaG_T0zi_aP2f22t4RpnjfRazk9wAAoMGMhuY2HhLnMxXLjFUykwBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPtaG_T1Ly1XVcnEKDrDekW02YPG50AAoQGMhuY2HhLQaif-IlGsZABAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPuaG_T2d9akaEqb4l0kOgmfRLd2_YAAoUGMhuY2HhLYXxKQ-eY3XUBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPvaG_T3QH2ljsqr0_b1MPhCLuSSxAAAoYGMhuY2HhLVVkLpHnWT5cBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPwaG_T4ReUFMG8uV9ugM0lZ-ogS2UAAogGMhuY2HhLvssYtakQiFkBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPxaG_T5TT0aV5TmMkXn4JSaccwDZsAAqz1MRtiVIBLmgM38f5ytOcBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPyaG_T6Fjvo7F0dtAMTaUwpyDOvVwAAokGMhuY2HhLI7q842KuB9EBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAPzaG_T7h3nNMuk-1aGCLFcG3TBeL4AAooGMhuY2HhLOrnsHYvk8EcBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAP0aG_T8DTufec_rqDC2-5M6CjI6xwAAosGMhuY2HhL12qpsyUyPrsBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAP1aG_T8gQxmHcXDyyIPruAI2xv7UYAAowGMhuY2HhLQAHjypnCeuoBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAP2aG_T9IphzJZEMzES9dY_ith1RkYAAo0GMhuY2HhLzW-Ma0SDxPUBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAP3aG_T-CKmkfSPzxgwcMXGTifPk-gAAo4GMhuY2HhLMmMrT9mGNxsBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAP4aG_T-wZ_nOX7NmXoPhhtDzDb6RcAAo8GMhuY2HhLW_-BWcx1W8QBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAP5aG_T_LszFBHSqN-mzsNg0urCsmwAApAGMhuY2HhLhd5xkCCAIkIBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAP6aG_T_X4qLuDA3Yx40O77kWc8j_AAAi3zMRux84FLNbv1cLkeywUBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAP7aG_T_qvyeq0f6tX2iYZE7VC9TGQAApEGMhuY2HhLeSTWL7hu9HgBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAP8aG_T_3iD0F971zDPK0U0qslZhaAAApIGMhuY2HhLrnrZYCWLwHsBAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAP9aG_UAAEWEZW3qCg-hDthaFAo-15yAAKUBjIbmNh4S2NRcirGa9OJAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAP-aG_UAdPl7-r0SXM85PXLmAXO4noAApUGMhuY2HhLYALRU-JL6CABAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAP_aG_UAVhId4-9pz5kwOhetrTXIu0AApYGMhuY2HhLvLLszyuVQi8BAAMCAAN5AAM2BA',
                      'AgACAgIAAxkBAAIBAAFob9QDOEuSYsqY-uYJSz4VrJMkHAAClwYyG5jYeEucpdSXkmvjUwEAAwIAA3kAAzYE',
                      'AgACAgIAAxkBAAIBAWhv1ASbhZA8Yl7Juj-HYTSW8nwgAAKYBjIbmNh4S9rXdZj_SBl_AQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBAmhv1AWsE1YE6o8s0bwbu-7KKnxtAAKaBjIbmNh4S0bQMHJJg9bpAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBA2hv1Ah84JZ9_KJVeMM5hakJRHiEAAKbBjIbmNh4S_lRB5pwyr5OAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBBGhv1AlhgpfdsaA1cFdWoEiv-XRDAAKcBjIbmNh4S2eibN43G58OAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBBWhv1A1_0oUQbeRnDvVjQdEAAX_2yQACngYyG5jYeEs6zYhZrdSI_wEAAwIAA3kAAzYE',
                      'AgACAgIAAxkBAAIBBmhv1A_7rbvxJSJhHxCodliGwKAvAAKfBjIbmNh4S_nckw9hFAL6AQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBB2hv1BPhoNoco-3DQsQPPKzRkqOeAAKgBjIbmNh4S_7mlyqHnyhpAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBCGhv1BSG3NCSUOPENt12pGgFbdLWAAKiBjIbmNh4SyyyCyTNo8ZXAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBCWhv1BYxXrB6r_5DGeiLfdqTSKeQAAKjBjIbmNh4SwNgLihWz_WIAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBCmhv1BiGgl-N3CqJCck4az9jipkrAAKkBjIbmNh4S_4vGImA5lTvAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBC2hv1BlQqYzT1oQj4mj1m7qDWMayAAKlBjIbmNh4S3EBNXaeJ4dXAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBDGhv1BxuXlXwlEsgWdHzr4y0FRdKAAIw8zEbsfOBS05eWrFRG9GUAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBDWhv1B5lzZwEsiY-mv3uHaUSqgABMgACpgYyG5jYeEvcGluXBSGkswEAAwIAA3kAAzYE',
                      'AgACAgIAAxkBAAIBDmhv1CCiRGvt_V8Cp4lE6YJ0gyufAAKnBjIbmNh4SybqRq7lXYNfAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBD2hv1CFef0c_BMSA65XQge3B-F1_AAKoBjIbmNh4Sx2KIvNeURlLAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBEGhv1CKf0QmhfAHWKPqP3WPUah2vAAKpBjIbmNh4S2w3L8LOyMP2AQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBEWhv1CMRF0baxaDrq4XaPyF8HwPyAAKqBjIbmNh4S_pb2PPCzClZAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBEmhv1CUxqzaTuIXUpTj0AknqPY3CAAKvBjIbmNh4S4QKbb4i4ilYAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBE2hv1CeP2QR05eVLlZGLyhzlydbvAAKwBjIbmNh4S3p34YzkWxkhAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBFGhv1CgsZ1xVlT6CtyZTx4bpM0rNAAKxBjIbmNh4S7EnIT7fl0qVAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBFWhv1CoReiIZ9wsKJhjLQsKeIqtyAAKyBjIbmNh4S1fT3FKLHHpQAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBFmhv1Cre8OdVPhKh9OozZmZP-VPXAAKzBjIbmNh4S4EtyY92KtQlAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBF2hv1CyQ2Y1JAWIpDdezp6ibrYeMAAK0BjIbmNh4SwxuiBnR3-c1AQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBGGhv1DAhTB1XGC4lInhn8eAEYsM9AAK6BjIbmNh4S1RrZayOZiLyAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBGWhv1DZUzT6AonJGzxmkM37CbyNuAAK7BjIbmNh4SxqJAk0Xl324AQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBGmhv1Dmfc9FiDVutcTRp5wV5lMmdAAK9BjIbmNh4SyEFYViD29qfAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBG2hv1DoYZASXmAnKPc8v-cmUYQwJAAK-BjIbmNh4S6DMTXfgqi1SAQADAgADeQADNgQ',
                      'AgACAgIAAxkBAAIBHGhv1DzowLIqUcuX9jnXKTEWSgABOQACwAYyG5jYeEt_-ujlBvaLrwEAAwIAA3kAAzYE']

stress_test_advice = {
    (0, 10): """
<b>0–10 баллов:</b> Ваш уровень стресса низкий. 
Вы сейчас как вода в утреннем озере — прозрачная, спокойная, отражаете небо.
Внутри вас — ресурс. Это редкое и ценное состояние, когда вы можете не тушить пожары, а выбирать направление.

<b>📌 Совет от меня:</b>
Используйте этот момент для мягкой перестройки жизни. Загляни в метафорические карты — они могут подсветить вам путь, который вы даже не думали рассматривать. 
ЖМИ <b>«Совет в ситуации 🔎»</b>

<b>✨ Если вам хочется исследовать свою жизнь</b> — я приглашаю вас на консультацию со сказка-терапией. Там мы мягко откроем новые горизонты с учет ваших сильных сторон. И заложенных в вас потенциалов.
""",
    (11, 20): """
<b>11–20 баллов:</b> На качелях между «нормально» и «всё сложно»
Вы справляетесь. Но внутри уже есть напряжение, как будто всё держится на тонкой ниточке. Знакомо?
Вы — сильные, но сила не в том, чтобы тянуть всё в одиночку. А в том, чтобы вовремя остановиться и услышать: «А что мне сейчас нужно?»

<b>📌 Что можно сделать уже сейчас:</b>
ЖМИ <b>«Подсказка на месяц 📆»</b> — это даст вам ясность и опору.
А если хочется подробнее — ЖМИ <b>«Вызвать психолога 🛎️»</b>
Мы разложим всё по полочкам, уберём напряжение и вы почувствуете, что снова держите руль в своих руках.
""",
    (21, 28): """
<b>21–28 баллов:</b> Красный сигнал светофора 🚦
Ваш стресс сейчас — как машина, где вы одновременно жмете на газ и тормоз.
Много тревоги, бессилия и злости. В этом нет ничего плохого. Это просто сигнал: «Помоги мне. Не тяни один».
Время разгрести завалы.

<b>📌 Что важно сейчас:</b>
Не откладывайте на потом. Приходите на консультацию. Где можно выразить слёзы, страхи, избавиться от злости.
Я помогу вам снова почувствовать свою силу, которая вдохновляет двигаться вперед!

<b>Сейчас самое время, воспользоваться «советом в ситуации 🔎» и записаться на консультацию!</b>
"""

}

stress_test_advice_keyboard= {
            (0, 10):InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                    text="Совет в ситуации 🔎",
                    callback_data="advice_day"
                )],
            [InlineKeyboardButton(
                    text="Вызвать психолога 🛎️",
                    callback_data="psychologist"
                )],
            [InlineKeyboardButton(
                    text="🏠 Вернуться в меню",
                    callback_data="back_to_main_menu"
                )]
        ]
    ),
            (11, 20): InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                    text="Подсказка на месяц 📆",
                    callback_data="hint_month"
                )],
            [InlineKeyboardButton(
                text="Вызвать психолога 🛎️",
                callback_data="psychologist"
            )],
            [InlineKeyboardButton(
                text="🏠 Вернуться в меню",
                callback_data="back_to_main_menu"
            )]
        ]
    ),
            (21, 28):InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(
                    text="Совет в ситуации 🔎",
                    callback_data="advice_day"
                )],
            [InlineKeyboardButton(
                    text="Вызвать психолога 🛎️",
                    callback_data="psychologist"
                )],
            [InlineKeyboardButton(
                    text="🏠 Вернуться в меню",
                    callback_data="back_to_main_menu"
                )]
        ]
    )
        }

month_cards = {
    1: ["AgACAgIAAxkBAAIBhGhxO29Mu3dC5BpqF3_iAc_qcDI-AAJW-zEbyB-JS2cFEbvkoaplAQADAgADeQADNgQ",
        """<b>🌑 Месяц под энергией 1</b>
Это начало нового цикла. 
Период, когда судьба словно даёт вам «чистый лист».
Пришло время задать вектор на ближайшие 9 месяцев.

<b>🔹 Что делать:</b>
— Сформулируйте новые цели
— Пропишите конкретные шаги
— Слушайте свои желания, а не чужие ожидания

Ваша задача — взять инициативу в свои руки. Сейчас именно вы проектируете свою реальность.
Важно учитывать как задачи текущего года, так и энергию месяца: это придаст вектор и ускорение.""",
        """<b>Сочетайте энергию месяца с задачами вашего личного года — так вы поймёте, через что именно можно реализовать задуманное.</b>
Если хотите увидеть, как именно в вашей ситуации раскрыть потенциал этого периода — запишитесь на индивидуальный разбор. Он даст ясность, направление и конкретные шаги."""],
    2: ["AgACAgIAAxkBAAIBhWhxO2_uY3BbzcB0IMxiLxF77O5RAAJX-zEbyB-JSzGmnvWLnI5GAQADAgADeQADNgQ",
        """<b>🌒 Месяц под энергией 2</b>
Время налаживать связи, искать партнёрства, объединять усилия.
После активного старта может появиться неуверенность — это нормально. Важно  учиться выстраивать опоры через партнёрства и доверие.

<b>🔹 Что делать:</b>
— Учитесь слышать других
— Научиться просить помощь
— Искать союзников и партнёров для реализации своих целей

Могут проявиться сомнения, откат, желание всё переосмыслить — это нормально. Важно не поддаваться этим сомнениям. И двигаться к поставленным целям.

Помните, что желание близости и поддержки — не слабость, а ресурс.""", """<b>Сочетайте энергию месяца с задачами вашего личного года — так вы поймёте, через что именно можно реализовать задуманное.</b>
Если хотите увидеть, как именно в вашей ситуации раскрыть потенциал этого периода — запишитесь на индивидуальный разбор. Он даст ясность, направление и конкретные шаги."""],
    3: ["AgACAgIAAxkBAAIBhmhxO2_WPeAVIx-oSBNm7NIl4YLuAAJY-zEbyB-JSwIDmw8B0cMrAQADAgADeQADNgQ", """
<b>🌓 Месяц под энергией 3</b>
Месяц движения, вдохновения и новых знаний.
Часто в этом месяце происходят путешествия, поездки или приобретение новых знаний.

<b>🔹 Что делать:</b>
— Поезжайте туда, где откликается душа
— Начните учиться тому, что давно звало
— Используйте анализ для упрощения сложного

Так же этот месяц поможет всё структурировать благодаря анализу, который дается вам сейчас легче, чем обычно.

Остерегайтесь рассеянности и пустого веселья. Сейчас — время чтобы проанализировать происходящее, но не растерять фокус.""", """<b>Сочетайте энергию месяца с задачами вашего личного года — так вы поймёте, через что именно можно реализовать задуманное.</b>
Если хотите увидеть, как именно в вашей ситуации раскрыть потенциал этого периода — запишитесь на индивидуальный разбор. Он даст ясность, направление и конкретные шаги.    """],
    4: ["AgACAgIAAxkBAAIBh2hxO2-ooZ_V-ztmwcgbNjbY9XtyAAJZ-zEbyB-JSwLq6z5MDg8dAQADAgADeQADNgQ", """🌔
🌔 <b>Месяц под энергией 4</b>
Месяц, когда иллюзии уходят. Всё становится яснее, чётче, реальнее.

<b>🔹 Что делать:</b>
— Увидеть слабые места — в себе, в окружении, в целях
— Не подавлять негатив, а трансформировать его в действия
— Строить систему, а не рушить импульсивно

Физическая активность помогает переработать избыток энергии и эмоций.
Ваша задача — создать фундамент, а не разрушать то, что строилось с усилием.""", """<b>Сочетайте энергию месяца с задачами вашего личного года — так вы поймёте, через что именно можно реализовать задуманное.</b>
Если хотите увидеть, как именно в вашей ситуации раскрыть потенциал этого периода — запишитесь на индивидуальный разбор. Он даст ясность, направление и конкретные шаги.    """],
    5: ["AgACAgIAAxkBAAIBiGhxO29ckBPPVLo9745A0j522yolAAJa-zEbyB-JS36LhkW1xDH4AQADAgADeQADNgQ", """
🌕 <b>Месяц под энергией 5</b>
Месяц общения, расширения. Всё ускоряется — важно не потерять фокус.

<b>🔹 Что делать:</b>
— Расширяйте контакты
— Будьте открыты новому
— Не разбрасывайтесь — одно важное дело сильнее десяти случайных

Следите за вспышками раздражения и обид — они могут тормозить рост.
Месяц работает на вас, если вы работаете с собой.
Необходимо заняться детальным изучением наиболее важных задач. Для улучшения финансового состояния.""", """<b>Сочетайте энергию месяца с задачами вашего личного года — так вы поймёте, через что именно можно реализовать задуманное.</b>
Если хотите увидеть, как именно в вашей ситуации раскрыть потенциал этого периода — запишитесь на индивидуальный разбор. Он даст ясность, направление и конкретные шаги.    """],
    6: ["AgACAgIAAxkBAAIBiWhxO293OI9VYWDL4RwcXk_cKs_bAAJb-zEbyB-JS42FJxDKlPpjAQADAgADeQADNgQ", """
<b>🌖 Месяц под энергией 6</b>
Период гармонии, красоты, наслаждения и романтики. 

Возможность выдохнуть и восстановиться.
Месяц когда вы можете получить максимальное удовольствие от общения с противоположным полом. 

<b>🔹 Что делать:</b>
— Побалуйте себя тем, что наполняет
— Слушайте тело и душу, не только логику

Опасность месяца — утонуть в удовольствиях и потерять фокус.
Отдыхайте осознанно, помня, зачем вы начали свой путь.
""", """<b>Сочетайте энергию месяца с задачами вашего личного года — так вы поймёте, через что именно можно реализовать задуманное.</b>
Если хотите увидеть, как именно в вашей ситуации раскрыть потенциал этого периода — запишитесь на индивидуальный разбор. Он даст ясность, направление и конкретные шаги."""],
    7: ["AgACAgIAAxkBAAIBimhxO2_CcQTTLp8KhED1tU7CLmbXAAJc-zEbyB-JSxQrPIW3CDmhAQADAgADeQADNgQ", """
<b>🌗 Месяц под энергией 7</b>
Месяц глубокой трансформации. 
Жизнь будет подталкивать вас к переосмыслению и быстрым переменам.

<b>🔹 Что делать:</b>
— Создайте себе «искусственные кризисы»: спорт, дисциплина
— Или углубитесь в духовные и ментальные практики
— Посмотреть на привычные вещи под другим углом

Если в жизни появляется хаос — это сигнал, что другие способы трансформации не были услышаны.
Но вы можете управлять этим процессом: создавая «искусственные кризисы» — через спорт, ранние подъёмы, практики, вы добровольно входите в точку роста.""", """<b>Сочетайте его энергию с задачами вашего личного года — так вы поймёте, через что именно возможно безопасно и эффективно перестроить свою жизнь.</b>
Если хотите разобраться, как использовать энергию 7 именно в вашей ситуации — запишитесь на индивидуальный разбор. Он даст ясность, направление и конкретные шаги. """],
    8: ["AgACAgIAAxkBAAIBi2hxO28GTV2NxD4703A9aLGe9P91AAJd-zEbyB-JS1XpMFROJyOsAQADAgADeQADNgQ", """
<b>🌘 Месяц под энергией 8</b>
Месяц реализации и прорыва. 

Всё, что вы закладывали и выстраивали в предыдущие месяцы, начинает материализоваться.

<b>🔹 Что делать:</b>
— Действовать решительно и точно
— Сфокусироваться на финансовых и карьерных целях
— Признавать свою силу и брать ответственность за результат
— Проработайте страхи, связанные с деньгами и самооценкой

Месяц 8 усиливает как свет, так и тень.
Поэтому он активирует как внешние достижения, так и внутренние конфликты.
Избегайте самокритики, желания обвинить других или искать изъяны — это только замедлит движение.
Вместо этого — направьте силу на действие и реализацию задуманного.

🗝️ Используйте этот месяц, чтобы сделать рывок: вы уже накопили достаточно ресурса.""", """<b>Сочетайте его энергию с задачами вашего личного года — так вы поймёте, через что именно приходит рост и результат.</b>
Если хотите увидеть, как именно в вашей ситуации раскрыть потенциал этого периода — запишитесь на индивидуальный разбор. Он даст ясность, направление и конкретные шаги."""],
    9: ["AgACAgIAAxkBAAIBjGhxO28N4wtD1kYMrLRfzaZRXczEAALq8jEbsfOJS49jzUlV4s_QAQADAgADeQADNgQ", """
<b>🌑 Месяц под энергией 9</b>
Завершение цикла. 

Энергия служения, отпускания, расставания с прошлым.

<b>🔹 Что делать:</b>
— Завершите все начатые дела
— Отпустите людей, идеи, привязки, которые больше не актуальны
— Направьте силы на пользу другим: это даст очищение

Если вы не отпустите — вас заставят отпустить. Лучше сделать это осознанно.
Этот месяц готовит почву для нового старта — уже в следующем цикле.

Это эмоционально насыщенное время, в котором важно не раствориться в переживаниях, а трансформировать их в прояснение и подготовку к новому этапу.
Если эмоции переполняют — задайте себе вопрос: «Какую пользу я могу принести сейчас другим?» Ответ часто становится точкой освобождения. """, """<b>Сочетайте энергию месяца с задачами вашего личного года — так вы поймёте, через что именно можно реализовать задуманное.</b>
Если хотите увидеть, как именно в вашей ситуации раскрыть потенциал этого периода — запишитесь на индивидуальный разбор. Он даст ясность, направление и конкретные шаги.   """],
}

compatibility_card = {
    1: ["""AgACAgIAAxkBAAIBkmhxPeIQW0tvJiqhrK6EjdaQ9KInAAJ4-zEbyB-JS5xcnH7Z-W_IAQADAgADeQADNgQ""", """<b>✨ Совместимость 1 — «Два лидера — одна цель»</b>
Здесь каждый стремится к лидерству — важно не соревноваться, а объединять потенциалы.

<b>Ключ к гармонии:</b>
— признавать лидерство друг друга
— чётко распределить зоны ответственности
— не ожидать одинаковости — важна синергия разных стилей

❗️ В минусе — упрямство, борьба за контроль, неспособность слышать.
Только общая цель объединяет и позволяет выстраивать союз на зрелом уровне.

Иногда в этом союзе может казаться, что вас будто «тянет в разные стороны» — на самом деле это про необходимость договориться о маршруте, а не менять направление.
"""],

    2: ["""AgACAgIAAxkBAAIBk2hxPeLuMktGlQlQzdBEF59qXaN5AAJ5-zEbyB-JS6DwR44k85OPAQADAgADeQADNgQ""", """<b>💞 Совместимость 2 — «Контакт душ и тел»</b>
Сильное притяжение, быстрое сближение, высокая интуитивная чувствительность.
Именно здесь может зародиться глубокая привязанность — или скрытая манипуляция.

<b>Ключ к гармонии:</b>
— учиться проговаривать обиды сразу
— строить доверие через честность и бережность
— не манипулировать молчанием

❗️ В минусе — невыраженные эмоции накапливаются и разрушают близость.
Тепло и близость возможны, если не бояться быть уязвимыми.

С этой совместимостью вы легко чувствуете друг друга… но не всегда говорите об этом. 
Иногда кажется, что вы слишком близки… но при этом всё дальше. Это сигнал: пора говорить, а не догадываться.
"""],

    3: ["""AgACAgIAAxkBAAIBlGhxPeJ5m4RuKu_SjcYBP7-YOycqAAJ6-zEbyB-JS29jFI388vBEAQADAgADeQADNgQ""", """<b>🤝 Совместимость 3 — «Рациональный союз и забота»</b>
Союз, в котором важна стабильность, логика и спокойствие. Часто перерастает в надёжную дружбу.

<b>Ключ к гармонии:</b>
— избегать интеллектуальных споров «кто умнее»
— делать ставку на совместное развитие, обучение, путешествия
— поддерживать друг друга в действиях

❗️ В минусе — скука, критика, отсутствие страсти.
Но в плюсе — зрелость, уважение и обоюдная забота.

Вы можете стать друг для друга надёжной системой координат. Особенно, если позволите себе быть разными и не спорить о способах мышления.
Не ищите страсти там, где вам дана стабильность. Учитесь ценить то, что остаётся с вами в любой буре."""],

    4: ["""AgACAgIAAxkBAAIBlWhxPeJ0A9-1kuCmnJfUZblgjGwHAAJ7-zEbyB-JSx_PQ9WongWYAQADAgADeQADNgQ""", """<b>🌱 Совместимость 4 — «Союз идеи»</b>
Отношения держатся только на смысле и совместной цели. Без неё — союз распадается и так по кругу.

<b>Ключ к гармонии:</b>
— найти общее дело, проект, смысл
— постоянно ставить цели
— уважать циклы роста и спада

❗️ В минусе — ощущение, что «что-то постоянно мешает быть вместе».
В плюсе — союз создателей и стремление к реализации целей.

Ваш союз — как огонь: греет, пока есть топливо. Без общей цели начинает угасать или разрушаться."""],

    5: ["""AgACAgIAAxkBAAIBlmhxPeIVS8GdtYnxZPKuFHxqaqmsAAJ8-zEbyB-JSwcMG4Ga6z-lAQADAgADeQADNgQ""", """<b>📣 Совместимость 5 — «Коммуникация и адекватность»</b>
Сильная ментальная связь, хорошее взаимопонимание, постоянные разговоры.
Отлично подходит для бизнеса, проектной деятельности, партнёрства.

<b>Ключ к гармонии:</b>
— регулярно очищать поле от недосказанностей
— обсуждать эмоции и обиды без накопления
— не терять фокус, не уходить в пустое многословие

❗️ В минусе — критичность, манипуляция словом, ментальное давление.
В плюсе — яркая энергия роста и масштабирования.

Ваша энергия — это разговор. Без него возникает тишина, в которой копятся претензии.
Даже конфликт здесь может стать точкой роста, если говорить, а не закрываться."""],

    6: ["""AgACAgIAAxkBAAIBl2hxPeLNpLYfTbyZRVBy3ZCxbFpEAAJ9-zEbyB-JS638kXsRA_fOAQADAgADeQADNgQ""", """<b>💫 Совместимость 6 — «Энергия любви и наслаждения»</b>
Союз, наполненный чувственностью, эстетикой и взаимным удовольствием.
Может приносить успех, если оба партнёра находятся в плюсе.

<b>Ключ к гармонии:</b>
— не уходить в соблазны и зависимости
— развивать отношения через творчество, красоту, ритуалы
— быть внимательными к границам друг друга

❗️ В минусе — лень, незрелые желания, деструктивные зависимости.
Но при осознанной работе — это один из самых тёплых, лёгких и вдохновляющих союзов.

Всё красиво, пока оба идут в рост. Если один уходит в пассивность — вторая половина быстро теряет мотивацию.
Важно не растратить энергию на быстрые удовольствия — а вложить в долгую гармонию."""],
    7: ["""AgACAgIAAxkBAAIBmGhxPeJStAfzbredCvJB-YHXicb-AAJ_-zEbyB-JS4--rqxAl-w6AQADAgADeQADNgQ""", """<b>🔥 Совместимость 7 — «Кризис как путь к новому»</b>
Мощная трансформационная связь. Это не про лёгкость — это про рост и внутреннюю работу через контакт с другим.

<b>Ключ к гармонии:</b>
— не избегать трудных разговоров
— направлять эмоциональную энергию в конструктив: спорт, движение, творчество
— поддерживать друг друга в процессе перемен

❗️ В минусе — постоянные драмы, эмоциональное выгорание.
В плюсе — союз, который меняет жизни.

Этот союз — не про гладкость. Он про рост. В любовных отношениях проиграется часто как страсть или хаос.
Каждая ссора — это шанс и путь к новым вершинам. Но только если вы умеете оставаться в уважении даже в турбулентности."""],
    8: ["""AgACAgIAAxkBAAIBmWhxPeJYmNTrP_9CZRFbnTjLZfddAAJ--zEbyB-JS5LVb-wTvYn7AQADAgADeQADNgQ""", """<b>💼 Совместимость 8 — «Материальный рост»</b>
Партнёрство, в котором можно многое создать: бизнес, дом, систему.
Сильный вектор на материальную реализацию.

<b>Ключ к гармонии:</b>
— строить через совместный труд
— не поддаваться ревности и контролю
— опираться на ценности и зрелость

❗️ В минусе — властность, недоверие, борьба, тотальный контроль.
В плюсе — союз с большим потенциалом достижения.

Деньги, реализация, успех — возможны. Но только если перестать меряться силой и начать направлять её в общее дело.
Вы можете быть мощной командой. Или двумя генералами без армии. Всё зависит от зрелости."""],
    9: ["""AgACAgIAAxkBAAIBmmhxPjJ07bz1fhrUDzpSBOliTRvrAAKA-zEbyB-JS3jnqnAJ-MJlAQADAgADeQADNgQ""", """<b>🌊 Совместимость 9 — «Служение или разрушение»</b>
Союз крайностей. Здесь либо безусловная поддержка, либо резкие и эмоциональные конфликты.

<b>Ключ к гармонии:</b>
— осознанное служение и помощь друг другу
— умение контролировать эмоциональные порывы 
— духовная работа над собой

❗️ В минусе — токсичность, обиды, война.
В плюсе — союз, в котором можно исцелиться и поддержать. 

В этом союзе помощь друг другу — это не жертва. Это форма роста, если вы оба действуете из зрелости.
Если вспышки, обиды, агрессия стали частыми — остановитесь. Это не конец. Это момент выбора: разрушать или переосмыслить."""],
}
