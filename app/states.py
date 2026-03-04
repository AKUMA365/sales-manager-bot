from aiogram.fsm.state import State, StatesGroup

class AddDeal(StatesGroup):
    client_name = State()
    amount = State()