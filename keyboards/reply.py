from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from utils.texts import t


def language_keyboard() -> ReplyKeyboardMarkup:
    """3 ta til tanlash klaviaturasi."""
    builder = ReplyKeyboardBuilder()
    builder.button(text="🇺🇿 O'zbek")
    builder.button(text="🇬🇧 English")
    builder.button(text="🇷🇺 Русский")
    builder.adjust(3)
    return builder.as_markup(resize_keyboard=True)


def main_menu_keyboard(lang: str) -> ReplyKeyboardMarkup:
    """Asosiy menyu klaviaturasi."""
    builder = ReplyKeyboardBuilder()
    builder.button(text=t(lang, "btn_games"))
    builder.button(text=t(lang, "btn_collection"))
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)


def back_keyboard(lang: str) -> ReplyKeyboardMarkup:
    """Orqaga tugmasi."""
    builder = ReplyKeyboardBuilder()
    builder.button(text=t(lang, "btn_back"))
    builder.adjust(1)
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)
