from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from utils.texts import t


def language_keyboard() -> ReplyKeyboardMarkup:
    """Til tanlash klaviaturasi."""
    kb = ReplyKeyboardBuilder()
    kb.button(text="🇺🇿 O'zbek")
    kb.button(text="🇬🇧 English")
    kb.button(text="🇷🇺 Русский")
    kb.adjust(3)
    return kb.as_markup(resize_keyboard=True)


def main_menu_keyboard(lang: str) -> ReplyKeyboardMarkup:
    """Asosiy menyu: O'yinlar | O'yinlar to'plami."""
    kb = ReplyKeyboardBuilder()
    kb.button(text=t(lang, "btn_games"))
    kb.button(text=t(lang, "btn_collection"))
    kb.adjust(2)
    return kb.as_markup(resize_keyboard=True)


def back_keyboard(lang: str) -> ReplyKeyboardMarkup:
    """Faqat Orqaga tugmasi."""
    kb = ReplyKeyboardBuilder()
    kb.button(text=t(lang, "btn_back"))
    kb.adjust(1)
    return kb.as_markup(resize_keyboard=True)
