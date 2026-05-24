from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from config.config import load_config
from data.games import GAMES, get_game_by_id
from keyboards.inline import games_inline_keyboard, game_detail_keyboard
from keyboards.reply import back_keyboard, main_menu_keyboard
from states.user_states import UserStates
from utils.texts import t

router = Router()
config = load_config()

GAMES_BTN    = ["🎮 O'yinlar",          "🎮 Games",              "🎮 Игры"]
COLLECT_BTN  = ["📦 O'yinlar to'plami", "📦 Games Collection",   "📦 Коллекция игр"]
BACK_BTN     = ["🔙 Orqaga",            "🔙 Back",               "🔙 Назад"]


# ── "O'yinlar" tugmasi ────────────────────────────────────────────────────────
@router.message(F.text.in_(GAMES_BTN))
async def show_games(message: Message, state: FSMContext, lang: str) -> None:
    await state.set_state(UserStates.games_menu)

    lines = []
    for game in GAMES:
        price_str = f"{game['price']:,}".replace(",", " ")
        lines.append(f"{game['emoji']} <b>{game['name']}</b> — {price_str} so'm")

    text = (
        f"🎮 <b>Barcha o'yinlar ro'yxati:</b>\n\n"
        + "\n".join(lines)
        + "\n\n<i>Kerakli o'yinni quyidan tanlang 👇</i>"
    )

    await message.answer(text=text, reply_markup=back_keyboard(lang))
    await message.answer(text="👇 O'yinni tanlang:", reply_markup=games_inline_keyboard(lang))


# ── "O'yinlar to'plami" tugmasi ───────────────────────────────────────────────
@router.message(F.text.in_(COLLECT_BTN))
async def show_collection(message: Message, state: FSMContext, lang: str) -> None:
    await state.set_state(UserStates.games_menu)

    lines = []
    for i, game in enumerate(GAMES, 1):
        price_str = f"{game['price']:,}".replace(",", " ")
        lines.append(f"{i:>2}. {game['emoji']} <b>{game['name']}</b>  —  {price_str} so'm")

    text = (
        "📦 <b>O'YINLAR TO'PLAMI</b>\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        + "\n".join(lines)
        + "\n\n━━━━━━━━━━━━━━━━━━━━━━━━\n"
          "👇 Sotib olish uchun o'yinni tanlang:"
    )

    await message.answer(text=text, reply_markup=back_keyboard(lang))
    await message.answer(text="👇 O'yinni tanlang:", reply_markup=games_inline_keyboard(lang))


# ── Orqaga tugmasi ────────────────────────────────────────────────────────────
@router.message(F.text.in_(BACK_BTN))
async def go_back(message: Message, state: FSMContext, lang: str) -> None:
    await state.set_state(UserStates.main_menu)
    await message.answer(
        text=t(lang, "language_set"),
        reply_markup=main_menu_keyboard(lang),
    )


# ── O'yin bosilganda (inline callback) ───────────────────────────────────────
@router.callback_query(F.data.startswith("game:"))
async def game_selected(callback: CallbackQuery, lang: str) -> None:
    game_id = callback.data.split(":", 1)[1]

    if game_id == "other":
        text = (
            "🕹 <b>Boshqa o'yinlar</b>\n\n"
            "Ushbu ro'yxatda yo'q o'yinlar ham mavjud!\n"
            "Qo'shimcha o'yinlar uchun adminga murojaat qiling:\n\n"
            f"👤 Admin: <b>{config.admin_username}</b>"
        )
    else:
        game = get_game_by_id(game_id)
        if not game:
            await callback.answer("❌ O'yin topilmadi!", show_alert=True)
            return

        price_str = f"{game['price']:,}".replace(",", " ")
        text = (
            f"{game['emoji']} <b>{game['name']}</b>\n\n"
            f"💰 Narxi: <b>{price_str} so'm</b>\n\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n"
            "💳 <b>To'lov kartasi:</b>\n"
            f"<code>{config.card_number}</code>\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "📌 <b>Kartaga kiritilgan summani tashlang\n"
            "va chekni adminga tashlang!</b>\n\n"
            f"👤 Admin: <b>{config.admin_username}</b>"
        )

    await callback.message.edit_text(
        text=text,
        reply_markup=game_detail_keyboard(lang),
    )
    await callback.answer()


# ── Orqaga (inline "Orqaga" tugmasi) ─────────────────────────────────────────
@router.callback_query(F.data == "back_to_games")
async def back_to_games_inline(callback: CallbackQuery, lang: str) -> None:
    await callback.message.edit_text(
        text="👇 O'yinni tanlang:",
        reply_markup=games_inline_keyboard(lang),
    )
    await callback.answer()
