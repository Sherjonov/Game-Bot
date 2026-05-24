from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from data.games import GAMES
from utils.texts import t


def games_inline_keyboard(lang: str) -> InlineKeyboardMarkup:
    """Barcha o'yinlar inline klaviaturasi."""
    builder = InlineKeyboardBuilder()

    for game in GAMES:
        price_str = f"{game['price']:,}".replace(",", " ")
        builder.button(
            text=f"{game['emoji']} {game['name']}  —  {price_str} so'm",
            callback_data=f"game:{game['id']}",
        )

    # Boshqa o'yinlar
    builder.button(
        text=t(lang, "btn_other"),
        callback_data="game:other",
    )

    builder.adjust(1)
    return builder.as_markup()


def game_detail_keyboard(lang: str) -> InlineKeyboardMarkup:
    """O'yin detail sahifasidagi orqaga tugma."""
    builder = InlineKeyboardBuilder()
    builder.button(
        text=t(lang, "btn_back"),
        callback_data="back_to_games",
    )
    builder.adjust(1)
    return builder.as_markup()
