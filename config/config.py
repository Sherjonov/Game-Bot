import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    bot_token: str
    admin_username: str
    card_number: str


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "")
    if not token:
        raise ValueError("BOT_TOKEN topilmadi! .env faylga BOT_TOKEN=... yozing.")
    return Config(
        bot_token=token,
        admin_username=os.getenv("ADMIN_USERNAME", "@Sherjanov_011"),
        card_number=os.getenv("CARD_NUMBER", "9860 1801 0164 7261"),
    )
