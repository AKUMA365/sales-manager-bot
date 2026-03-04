from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

def main_menu_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💼 Мои сделки", callback_data="menu_deals")],
        [InlineKeyboardButton(text="➕ Новая сделка", callback_data="menu_add_deal")],
        [InlineKeyboardButton(text="📊 Статистика", callback_data="menu_stats")]
    ])

def deals_list_kb(deals_list):
    builder = InlineKeyboardBuilder()
    for deal in deals_list:
        builder.button(text=f"{deal.client_name} | {deal.status}", callback_data=f"deal_{deal.id}")
    builder.button(text="⬅️ В меню", callback_data="menu_main")
    builder.adjust(1)
    return builder.as_markup()

def deal_action_kb(deal_id):
    builder = InlineKeyboardBuilder()
    builder.button(text="✅ В работу", callback_data=f"status_work_{deal_id}")
    builder.button(text="🚀 Закрыть (Успех)", callback_data=f"status_success_{deal_id}")
    builder.button(text="❌ Отказ", callback_data=f"status_cancel_{deal_id}")
    builder.button(text="🔙 К списку", callback_data="menu_deals")
    builder.adjust(1, 2, 1)
    return builder.as_markup()