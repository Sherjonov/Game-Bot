from aiogram.fsm.state import State, StatesGroup


class UserStates(StatesGroup):
    select_language = State()
    main_menu       = State()
    games_menu      = State()
