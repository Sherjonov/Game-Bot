TEXTS = {
    # ══════════════════════════════ O'ZBEK ══════════════════════════════════
    "uz": {
        "welcome": (
            "🎮 <b>Assalomu alaykum!</b>\n\n"
            "Kompyuter o'yinlari do'koniga xush kelibsiz!\n\n"
            "🌐 Iltimos, tilni tanlang:"
        ),
        "language_set": (
            "✅ <b>O'zbek tili tanlandi!</b>\n\n"
            "🎮 <b>GameShop</b> ga xush kelibsiz!\n"
            "Quyidagi tugmalardan foydalaning 👇"
        ),
        "btn_games":      "🎮 O'yinlar",
        "btn_collection": "📦 O'yinlar to'plami",
        "btn_back":       "🔙 Orqaga",
        "btn_other":      "🕹 Boshqa o'yinlar",
        "choose_game":    "👇 Kerakli o'yinni tanlang:",
        "payment": (
            "{emoji} <b>{name}</b>\n\n"
            "💰 Narxi: <b>{price} so'm</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "💳 <b>To'lov kartasi:</b>\n"
            "<code>{card}</code>\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "📌 Kartaga kiritilgan summani tashlang\n"
            "va chekni adminga tashlang!\n\n"
            "👤 Admin: <b>{admin}</b>"
        ),
        "other_games": (
            "🕹 <b>Boshqa o'yinlar</b>\n\n"
            "Ro'yxatda yo'q o'yinlar ham bor!\n"
            "To'liq ma'lumot uchun adminga murojaat qiling:\n\n"
            "👤 Admin: <b>{admin}</b>"
        ),
    },

    # ══════════════════════════════ ENGLISH ═════════════════════════════════
    "en": {
        "welcome": (
            "🎮 <b>Hello!</b>\n\n"
            "Welcome to the PC Games Store!\n\n"
            "🌐 Please select your language:"
        ),
        "language_set": (
            "✅ <b>English selected!</b>\n\n"
            "🎮 Welcome to <b>GameShop</b>!\n"
            "Use the buttons below 👇"
        ),
        "btn_games":      "🎮 Games",
        "btn_collection": "📦 Games Collection",
        "btn_back":       "🔙 Back",
        "btn_other":      "🕹 Other Games",
        "choose_game":    "👇 Select a game:",
        "payment": (
            "{emoji} <b>{name}</b>\n\n"
            "💰 Price: <b>{price} UZS</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "💳 <b>Payment card:</b>\n"
            "<code>{card}</code>\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "📌 Transfer the amount to the card\n"
            "and send the receipt to admin!\n\n"
            "👤 Admin: <b>{admin}</b>"
        ),
        "other_games": (
            "🕹 <b>Other Games</b>\n\n"
            "We have many more games available!\n"
            "Contact admin for more info:\n\n"
            "👤 Admin: <b>{admin}</b>"
        ),
    },

    # ══════════════════════════════ РУССКИЙ ═════════════════════════════════
    "ru": {
        "welcome": (
            "🎮 <b>Привет!</b>\n\n"
            "Добро пожаловать в магазин игр!\n\n"
            "🌐 Выберите язык:"
        ),
        "language_set": (
            "✅ <b>Русский язык выбран!</b>\n\n"
            "🎮 Добро пожаловать в <b>GameShop</b>!\n"
            "Используйте кнопки ниже 👇"
        ),
        "btn_games":      "🎮 Игры",
        "btn_collection": "📦 Коллекция игр",
        "btn_back":       "🔙 Назад",
        "btn_other":      "🕹 Другие игры",
        "choose_game":    "👇 Выберите игру:",
        "payment": (
            "{emoji} <b>{name}</b>\n\n"
            "💰 Цена: <b>{price} сум</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "💳 <b>Карта для оплаты:</b>\n"
            "<code>{card}</code>\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "📌 Переведите сумму на карту\n"
            "и отправьте чек администратору!\n\n"
            "👤 Администратор: <b>{admin}</b>"
        ),
        "other_games": (
            "🕹 <b>Другие игры</b>\n\n"
            "У нас есть ещё много игр!\n"
            "Обратитесь к администратору:\n\n"
            "👤 Администратор: <b>{admin}</b>"
        ),
    },
}


def t(lang: str, key: str, **kwargs) -> str:
    text = TEXTS.get(lang, TEXTS["uz"]).get(key, key)
    if kwargs:
        return text.format(**kwargs)
    return text
