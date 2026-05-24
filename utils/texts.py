from typing import Any

TEXTS: dict[str, dict[str, Any]] = {
    # ──────────────────────────────── O'ZBEK ────────────────────────────────
    "uz": {
        "welcome": (
            "🎮 <b>Salom!</b>\n\n"
            "Kompyuter o'yinlari do'koniga xush kelibsiz!\n"
            "Iltimos, tilni tanlang 👇"
        ),
        "language_set": (
            "✅ <b>O'zbek tili tanlandi!</b>\n\n"
            "🎮 Siz hozir <b>O'yinlar Do'koni</b>dasiz!\n"
            "Quyidagi tugmalardan foydalaning 👇"
        ),
        # Main menu buttons
        "btn_games":      "🎮 O'yinlar",
        "btn_collection": "📦 O'yinlar to'plami",
        "btn_back":       "🔙 Orqaga",
        # Games section
        "games_header": (
            "🎮 <b>Mavjud o'yinlar:</b>\n\n"
            "Kerakli o'yinni bosing 👇"
        ),
        "collection_header": (
            "📦 <b>O'yinlar to'plami</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "{games_list}\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Kerakli o'yinni bosing 👇"
        ),
        # Game detail
        "game_detail": (
            "{emoji} <b>{name}</b>\n\n"
            "💰 Narxi: <b>{price:,} so'm</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "💳 <b>To'lov kartasi:</b>\n"
            "<code>{card}</code>\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            "📌 <i>Kartaga kiritilgan summani tashlang va "
            "chekni adminga tashlang!</i>\n\n"
            "👤 Admin: <b>{admin}</b>"
        ),
        # Other games
        "btn_other": "🕹 Boshqa o'yinlar",
        "other_games": (
            "🕹 <b>Boshqa o'yinlar</b>\n\n"
            "Ushbu bo'limda qo'shimcha o'yinlar mavjud.\n"
            "Kerakli o'yin haqida so'rash uchun adminga murojaat qiling!\n\n"
            "👤 Admin: <b>{admin}</b>"
        ),
    },

    # ──────────────────────────────── ENGLISH ───────────────────────────────
    "en": {
        "welcome": (
            "🎮 <b>Hello!</b>\n\n"
            "Welcome to the PC Games Store!\n"
            "Please select your language 👇"
        ),
        "language_set": (
            "✅ <b>English language selected!</b>\n\n"
            "🎮 Welcome to the <b>Games Store</b>!\n"
            "Use the buttons below 👇"
        ),
        "btn_games":      "🎮 Games",
        "btn_collection": "📦 Games Collection",
        "btn_back":       "🔙 Back",
        "games_header": (
            "🎮 <b>Available Games:</b>\n\n"
            "Tap a game to see details 👇"
        ),
        "collection_header": (
            "📦 <b>Games Collection</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "{games_list}\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Tap a game to order 👇"
        ),
        "game_detail": (
            "{emoji} <b>{name}</b>\n\n"
            "💰 Price: <b>{price:,} UZS</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "💳 <b>Payment Card:</b>\n"
            "<code>{card}</code>\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            "📌 <i>Transfer the amount to the card and "
            "send the receipt to admin!</i>\n\n"
            "👤 Admin: <b>{admin}</b>"
        ),
        "btn_other": "🕹 Other Games",
        "other_games": (
            "🕹 <b>Other Games</b>\n\n"
            "We have many more games available.\n"
            "Contact admin for more info!\n\n"
            "👤 Admin: <b>{admin}</b>"
        ),
    },

    # ──────────────────────────────── РУССКИЙ ───────────────────────────────
    "ru": {
        "welcome": (
            "🎮 <b>Привет!</b>\n\n"
            "Добро пожаловать в магазин компьютерных игр!\n"
            "Выберите язык 👇"
        ),
        "language_set": (
            "✅ <b>Русский язык выбран!</b>\n\n"
            "🎮 Добро пожаловать в <b>Магазин Игр</b>!\n"
            "Используйте кнопки ниже 👇"
        ),
        "btn_games":      "🎮 Игры",
        "btn_collection": "📦 Коллекция игр",
        "btn_back":       "🔙 Назад",
        "games_header": (
            "🎮 <b>Доступные игры:</b>\n\n"
            "Нажмите на игру для деталей 👇"
        ),
        "collection_header": (
            "📦 <b>Коллекция игр</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "{games_list}\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "Нажмите на игру для заказа 👇"
        ),
        "game_detail": (
            "{emoji} <b>{name}</b>\n\n"
            "💰 Цена: <b>{price:,} сум</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            "💳 <b>Карта для оплаты:</b>\n"
            "<code>{card}</code>\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            "📌 <i>Переведите сумму на карту и "
            "отправьте чек администратору!</i>\n\n"
            "👤 Администратор: <b>{admin}</b>"
        ),
        "btn_other": "🕹 Другие игры",
        "other_games": (
            "🕹 <b>Другие игры</b>\n\n"
            "У нас есть много других игр.\n"
            "Обратитесь к администратору для информации!\n\n"
            "👤 Администратор: <b>{admin}</b>"
        ),
    },
}


def t(lang: str, key: str, **kwargs) -> str:
    """Get translated text for given language and key."""
    text = TEXTS.get(lang, TEXTS["uz"]).get(key, TEXTS["uz"].get(key, key))
    if kwargs:
        return text.format(**kwargs)
    return text
