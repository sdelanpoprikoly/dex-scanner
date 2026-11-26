from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message
from sqlalchemy import func, select

from db import Database, RouteHistory
from keyboards import back_menu, main_menu
from networks import NETWORKS

router = Router()

MENU_TEXT = "<b>DEX Scanner V2</b>\nЛичный бот · 🟢 Online\n\nРежим: только сканирование и симуляция."

STUBS = {
    "scan": "Сканирование появится на Этапах 3-7.",
    "check": "Проверка токенов (GoPlus, RugCheck) появится на Этапе 4.",
    "arb": "Поиск арбитража и расчёт объёма появятся на Этапах 5-6.",
}


@router.message(Command("start", "menu"))
async def cmd_start(message: Message):
    await message.answer(MENU_TEXT, reply_markup=main_menu())


@router.callback_query(F.data == "menu")
async def cb_menu(call: CallbackQuery):
    await call.message.edit_text(MENU_TEXT, reply_markup=main_menu())
    await call.answer()


@router.callback_query(F.data.in_(STUBS.keys()))
async def cb_stub(call: CallbackQuery):
    await call.message.edit_text(STUBS[call.data], reply_markup=back_menu())
    await call.answer()


@router.callback_query(F.data == "networks")
async def cb_networks(call: CallbackQuery):
    lines = [f"<b>{n}</b>: {', '.join(d)}" for n, d in NETWORKS.items()]
    await call.message.edit_text(
        "<b>Сети и DEX</b>\n\n" + "\n".join(lines), reply_markup=back_menu()
    )
    await call.answer()


@router.callback_query(F.data == "history")
async def cb_history(call: CallbackQuery, db: Database):
    async with db.session() as s:
        total = await s.scalar(select(func.count()).select_from(RouteHistory))
    await call.message.edit_text(
        f"Сохранено маршрутов: {total}", reply_markup=back_menu()
    )
    await call.answer()


@router.callback_query(F.data == "settings")
async def cb_settings(call: CallbackQuery):
    await call.message.edit_text(
        "<b>Настройки</b>\n\nИсполнение сделок: ⛔ выключено\n"
        "Кошельки: не подключены",
        reply_markup=back_menu(),
    )
    await call.answer()
