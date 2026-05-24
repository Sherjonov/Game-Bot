from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from keyboards.reply import language_keyboard, main_menu_keyboard
from services.user_service import set_language
from states.user_states import UserStates
from utils.texts import t, TEXTS

router = Router()

LANG_MAP = {
    "🇺🇿 O'zbek":  "uz",
    "🇬🇧 English": "en",
    "🇷🇺 Русский": "ru",
}


# ── /start ────────────────────────────────────────────────────────────────────
@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.set_state(UserStates.select_language)
    await message.answer(
        text=TEXTS["uz"]["welcome"],
        reply_markup=language_keyboard(),
    )


# ── Til tanlash ───────────────────────────────────────────────────────────────
@router.message(F.text.in_(LANG_MAP.keys()))
async def select_language(message: Message, state: FSMContext) -> None:
    lang = LANG_MAP[message.text]
    set_language(message.from_user.id, lang)
    await state.set_state(UserStates.main_menu)
    await message.answer(
        text=t(lang, "language_set"),
        reply_markup=main_menu_keyboard(lang),
    )
