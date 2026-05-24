"""Foydalanuvchi tilini xotirada saqlaydi."""

_langs: dict = {}


def get_language(user_id: int) -> str:
    return _langs.get(user_id, "uz")


def set_language(user_id: int, lang: str) -> None:
    _langs[user_id] = lang


def has_language(user_id: int) -> bool:
    return user_id in _langs
