from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from data.games import GAMES, fmt_price
from utils.texts import t


def games_inline_keyboard(lang: str) -> InlineKeyboardMarkup:
    """Barcha o'yinlar inline tugmalar shaklida."""
    kb = InlineKeyboardBuilder()

    # Futbol o'yinlari
    kb.button(text="━━━ ⚽ FUTBOL ━━━",        callback_data="noop")
    for game in GAMES:
        if game["emoji"] in ("⚽", "🏆"):
            kb.button(
                text=f"{game['emoji']} {game['name']}  —  {fmt_price(game['price'])} so'm",
                callback_data=f"game:{game['id']}",
            )

    # Action o'yinlari
    kb.button(text="━━━ 🚗 ACTION ━━━",        callback_data="noop")
    for game in GAMES:
        if game["emoji"] == "🚗":
            kb.button(
                text=f"{game['emoji']} {game['name']}  —  {fmt_price(game['price'])} so'm",
                callback_data=f"game:{game['id']}",
            )

    # Mafia
    for game in GAMES:
        if game["emoji"] == "🕴":
            kb.button(
                text=f"{game['emoji']} {game['name']}  —  {fmt_price(game['price'])} so'm",
                callback_data=f"game:{game['id']}",
            )

    # Call of Duty
    kb.button(text="━━━ 🎖 CALL OF DUTY ━━━",  callback_data="noop")
    for game in GAMES:
        if game["emoji"] == "🎖":
            kb.button(
                text=f"{game['emoji']} {game['name']}  —  {fmt_price(game['price'])} so'm",
                callback_data=f"game:{game['id']}",
            )

    # Boshqa
    kb.button(text="━━━ 🎯 BOSHQA ━━━",        callback_data="noop")
    for game in GAMES:
        if game["emoji"] in ("🎯", "💥"):
            kb.button(
                text=f"{game['emoji']} {game['name']}  —  {fmt_price(game['price'])} so'm",
                callback_data=f"game:{game['id']}",
            )

    # Boshqa o'yinlar
    kb.button(
        text=t(lang, "btn_other"),
        callback_data="game:other",
    )

    kb.adjust(1)
    return kb.as_markup()


def game_back_keyboard(lang: str) -> InlineKeyboardMarkup:
    """O'yin detail sahifasidagi orqaga tugma."""
    kb = InlineKeyboardBuilder()
    kb.button(text=t(lang, "btn_back"), callback_data="back_to_games")
    kb.adjust(1)
    return kb.as_markup()
