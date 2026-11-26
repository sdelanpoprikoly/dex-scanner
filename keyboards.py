from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def main_menu() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="🔍 Сканировать", callback_data="scan")
    kb.button(text="🛡 Проверка токена", callback_data="check")
    kb.button(text="⚖️ Арбитраж", callback_data="arb")
    kb.button(text="🕘 История", callback_data="history")
    kb.button(text="🌐 Сети и DEX", callback_data="networks")
    kb.button(text="⚙️ Настройки", callback_data="settings")
    kb.adjust(2)
    return kb.as_markup()


def back_menu() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="⬅️ Меню", callback_data="menu")
    return kb.as_markup()
