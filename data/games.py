from typing import TypedDict, Optional


class Game(TypedDict):
    id: str
    name: str
    price: int
    emoji: str


GAMES: list = [
    # ── FUTBOL ──────────────────────────────────────────────────
    {"id": "pes2013",       "name": "PES 2013",                   "price": 30_000, "emoji": "⚽"},
    {"id": "pes2014",       "name": "PES 2014",                   "price": 30_000, "emoji": "⚽"},
    {"id": "efootball2024", "name": "eFootball 2024",             "price": 40_000, "emoji": "⚽"},
    {"id": "fifa2005",      "name": "FIFA 2005",                  "price": 30_000, "emoji": "🏆"},
    {"id": "fifa2007",      "name": "FIFA 2007",                  "price": 30_000, "emoji": "🏆"},
    {"id": "fifa11",        "name": "FIFA 11",                    "price": 30_000, "emoji": "🏆"},
    {"id": "fifa12",        "name": "FIFA 12",                    "price": 30_000, "emoji": "🏆"},
    {"id": "fifa13",        "name": "FIFA 13",                    "price": 30_000, "emoji": "🏆"},
    # ── ACTION ──────────────────────────────────────────────────
    {"id": "gta4",          "name": "GTA 4",                      "price": 50_000, "emoji": "🚗"},
    {"id": "gta5",          "name": "GTA 5",                      "price": 50_000, "emoji": "🚗"},
    {"id": "mafia2",        "name": "Mafia 2",                    "price": 20_000, "emoji": "🕴"},
    # ── CALL OF DUTY ─────────────────────────────────────────────
    {"id": "cod4",          "name": "Call of Duty 4",             "price": 20_000, "emoji": "🎖"},
    {"id": "codwaw",        "name": "Call of Duty: World at War", "price": 20_000, "emoji": "🎖"},
    {"id": "codmw3",        "name": "Call of Duty MW3",           "price": 20_000, "emoji": "🎖"},
    {"id": "codmw4",        "name": "Call of Duty MW4",           "price": 20_000, "emoji": "🎖"},
    # ── BOSHQA ───────────────────────────────────────────────────
    {"id": "sniper2",       "name": "Sniper Ghost Warrior 2",     "price": 15_000, "emoji": "🎯"},
    {"id": "crysis3",       "name": "Crysis 3",                   "price": 15_000, "emoji": "💥"},
]


def get_game_by_id(game_id: str) -> Optional[dict]:
    for game in GAMES:
        if game["id"] == game_id:
            return game
    return None


def fmt_price(price: int) -> str:
    """30000 → '30 000'"""
    return f"{price:,}".replace(",", " ")
