from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from config.config import load_config
from data.games import GAMES, get_game_by_id, fmt_price
from keyboards.inline import games_inline_keyboard, game_back_keyboard
from keyboards.reply import back_keyboard, main_menu_keyboard
from states.user_states import UserStates
from utils.texts import t

router = Router()
config = load_config()

# Barcha tillarda tugma matnlari
_GAMES_BTN      = ["🎮 O'yinlar",          "🎮 Games",            "🎮 Игры"]
_COLLECTION_BTN = ["📦 O'yinlar to'plami", "📦 Games Collection", "📦 Коллекция игр"]
_BACK_BTN       = ["🔙 Orqaga",            "🔙 Back",             "🔙 Назад"]


# ── 🎮 O'YINLAR TUGMASI ───────────────────────────────────────────────────────
@router.message(F.text.in_(_GAMES_BTN))
async def show_games(message: Message, state: FSMContext, lang: str) -> None:
    await state.set_state(UserStates.games_menu)

    # O'yinlar ro'yxatini matn shaklida ko'rsatamiz
    lines = ["🎮 <b>BARCHA O'YINLAR RO'YXATI:</b>\n"]

    lines.append("⚽ <b>Futbol:</b>")
    for g in GAMES:
        if g["emoji"] in ("⚽", "🏆"):
            lines.append(f"  • {g['name']}  —  <b>{fmt_price(g['price'])} so'm</b>")

    lines.append("\n🚗 <b>Action:</b>")
    for g in GAMES:
        if g["emoji"] in ("🚗", "🕴"):
            lines.append(f"  • {g['name']}  —  <b>{fmt_price(g['price'])} so'm</b>")

    lines.append("\n🎖 <b>Call of Duty:</b>")
    for g in GAMES:
        if g["emoji"] == "🎖":
            lines.append(f"  • {g['name']}  —  <b>{fmt_price(g['price'])} so'm</b>")

    lines.append("\n🎯 <b>Boshqa:</b>")
    for g in GAMES:
        if g["emoji"] in ("🎯", "💥"):
            lines.append(f"  • {g['name']}  —  <b>{fmt_price(g['price'])} so'm</b>")

    lines.append(f"\n<i>Sotib olish uchun quyidan tanlang 👇</i>")

    await message.answer(
        text="\n".join(lines),
        reply_markup=back_keyboard(lang),
    )
    await message.answer(
        text=t(lang, "choose_game"),
        reply_markup=games_inline_keyboard(lang),
    )


# ── 📦 O'YINLAR TO'PLAMI TUGMASI ──────────────────────────────────────────────
@router.message(F.text.in_(_COLLECTION_BTN))
async def show_collection(message: Message, state: FSMContext, lang: str) -> None:
    await state.set_state(UserStates.games_menu)

    lines = ["📦 <b>O'YINLAR TO'PLAMI</b>\n━━━━━━━━━━━━━━━━━━━━━━━━━━\n"]

    # Guruhlash
    groups = [
        ("⚽ Futbol o'yinlari",   lambda g: g["emoji"] in ("⚽", "🏆")),
        ("🚗 Action o'yinlari",   lambda g: g["emoji"] in ("🚗", "🕴")),
        ("🎖 Call of Duty seriyasi", lambda g: g["emoji"] == "🎖"),
        ("🎯 Boshqa o'yinlar",   lambda g: g["emoji"] in ("🎯", "💥")),
    ]

    n = 1
    for title, predicate in groups:
        group_games = [g for g in GAMES if predicate(g)]
        if group_games:
            lines.append(f"<b>{title}:</b>")
            for g in group_games:
                lines.append(
                    f"  {n:>2}. {g['emoji']} {g['name']}  "
                    f"—  <b>{fmt_price(g['price'])} so'm</b>"
                )
                n += 1
            lines.append("")

    lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━━")
    lines.append("<i>Sotib olish uchun quyidan tanlang 👇</i>")

    await message.answer(
        text="\n".join(lines),
        reply_markup=back_keyboard(lang),
    )
    await message.answer(
        text=t(lang, "choose_game"),
        reply_markup=games_inline_keyboard(lang),
    )


# ── 🔙 ORQAGA TUGMASI ─────────────────────────────────────────────────────────
@router.message(F.text.in_(_BACK_BTN))
async def go_back(message: Message, state: FSMContext, lang: str) -> None:
    await state.set_state(UserStates.main_menu)
    await message.answer(
        text=t(lang, "language_set"),
        reply_markup=main_menu_keyboard(lang),
    )


# ── O'YIN TANLANDI (inline callback) ─────────────────────────────────────────
@router.callback_query(F.data.startswith("game:"))
async def game_selected(callback: CallbackQuery, lang: str) -> None:
    game_id = callback.data.split(":", 1)[1]

    if game_id == "other":
        text = t(lang, "other_games", admin=config.admin_username)
    else:
        game = get_game_by_id(game_id)
        if not game:
            await callback.answer("❌ O'yin topilmadi!", show_alert=True)
            return
        text = t(
            lang, "payment",
            emoji=game["emoji"],
            name=game["name"],
            price=fmt_price(game["price"]),
            card=config.card_number,
            admin=config.admin_username,
        )

    await callback.message.edit_text(
        text=text,
        reply_markup=game_back_keyboard(lang),
    )
    await callback.answer()


# ── ORQAGA (inline tugma) ─────────────────────────────────────────────────────
@router.callback_query(F.data == "back_to_games")
async def back_to_games(callback: CallbackQuery, lang: str) -> None:
    await callback.message.edit_text(
        text=t(lang, "choose_game"),
        reply_markup=games_inline_keyboard(lang),
    )
    await callback.answer()


# ── NOOP (ajratuvchi tugmalar bosilsa hech narsa bo'lmaydi) ──────────────────
@router.callback_query(F.data == "noop")
async def noop(callback: CallbackQuery) -> None:
    await callback.answer()
