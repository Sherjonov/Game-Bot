"""Simple in-memory user language storage."""

_user_languages: dict[int, str] = {}


def get_language(user_id: int) -> str:
    return _user_languages.get(user_id, "uz")


def set_language(user_id: int, lang: str) -> None:
    _user_languages[user_id] = lang


def has_language(user_id: int) -> bool:
    return user_id in _user_languages
