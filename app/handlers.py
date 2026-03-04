from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from sqlalchemy import select, update, func

from app.models import async_session, Manager, Deal
from app.states import AddDeal
import app.keyboards as kb

router = Router()

@router.message(CommandStart())
async def start(message: Message, state: FSMContext):
    await state.clear()

    async with async_session() as session:
        result = await session.execute(select(Manager).where(Manager.tg_id == message.from_user.id))
        manager = result.scalar_one_or_none()

        if not manager:
            manager = Manager(tg_id=message.from_user.id, name=message.from_user.first_name)
            session.add(manager)
            await session.commit()

    await message.answer("Добро пожаловать в АРМ Менеджера!", reply_markup=kb.main_menu_kb())


@router.callback_query(F.data == "menu_main")
async def back_to_main(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.edit_text("Главное меню:", reply_markup=kb.main_menu_kb())

@router.callback_query(F.data == "menu_add_deal")
async def add_deal_start(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text("Введите имя клиента (или название компании):")
    await state.set_state(AddDeal.client_name)


@router.message(AddDeal.client_name)
async def add_deal_name(message: Message, state: FSMContext):
    await state.update_data(client_name=message.text)
    await message.answer("Введите сумму сделки (только цифры):")
    await state.set_state(AddDeal.amount)


@router.message(AddDeal.amount)
async def add_deal_amount(message: Message, state: FSMContext):
    data = await state.get_data()
    client_name = data.get('client_name')

    try:
        amount = int(message.text)
    except ValueError:
        return await message.answer("Пожалуйста, введите корректное число.")

    async with async_session() as session:
        res = await session.execute(select(Manager).where(Manager.tg_id == message.from_user.id))
        manager = res.scalar_one_or_none()

        new_deal = Deal(client_name=client_name, amount=amount, manager_id=manager.id)
        session.add(new_deal)
        await session.commit()

    await message.answer(f"✅ Сделка с {client_name} на сумму {amount} успешно добавлена!",
                         reply_markup=kb.main_menu_kb())
    await state.clear()

@router.callback_query(F.data == "menu_deals")
async def show_deals(callback: CallbackQuery):
    async with async_session() as session:
        res_manager = await session.execute(select(Manager).where(Manager.tg_id == callback.from_user.id))
        manager = res_manager.scalar_one_or_none()

        res_deals = await session.execute(select(Deal).where(Deal.manager_id == manager.id))
        deals = res_deals.scalars().all()

    if not deals:
        await callback.message.edit_text("У вас пока нет сделок.", reply_markup=kb.main_menu_kb())
        return

    await callback.message.edit_text("Ваши текущие сделки:", reply_markup=kb.deals_list_kb(deals))

@router.callback_query(F.data.startswith("deal_"))
async def show_deal_card(callback: CallbackQuery):
    deal_id = int(callback.data.split("_")[1])

    async with async_session() as session:
        res = await session.execute(select(Deal).where(Deal.id == deal_id))
        deal = res.scalar_one_or_none()

    text = f"🏢 <b>Клиент:</b> {deal.client_name}\n💰 <b>Сумма:</b> {deal.amount}  $.\n📌 <b>Статус:</b> {deal.status}"
    await callback.message.edit_text(text, reply_markup=kb.deal_action_kb(deal.id), parse_mode="HTML")

@router.callback_query(F.data.startswith("status_"))
async def change_status(callback: CallbackQuery):
    parts = callback.data.split("_")
    action = parts[1]
    deal_id = int(parts[2])

    status_map = {
        "work": "В работе",
        "success": "Успех",
        "cancel": "Отказ"
    }
    new_status = status_map.get(action)

    async with async_session() as session:
        stmt = update(Deal).where(Deal.id == deal_id).values(status=new_status)
        await session.execute(stmt)
        await session.commit()

    await callback.answer(f"Статус изменен на: {new_status}")

    await show_deals(callback)


@router.callback_query(F.data == "menu_stats")
async def show_stats(callback: CallbackQuery):
    async with async_session() as session:
        res_manager = await session.execute(select(Manager).where(Manager.tg_id == callback.from_user.id))
        manager = res_manager.scalar_one_or_none()

        res_sum = await session.execute(
            select(func.sum(Deal.amount)).where((Deal.manager_id == manager.id) & (Deal.status == "Успех"))
        )
        total_sum = res_sum.scalar() or 0

        res_count = await session.execute(
            select(func.count(Deal.id)).where(Deal.manager_id == manager.id)
        )
        total_deals = res_count.scalar() or 0

    text = f"📊 <b>Ваша статистика:</b>\n\nВсего сделок: {total_deals}\nЗаработано: {total_sum} руб."

    builder = kb.InlineKeyboardBuilder()
    builder.button(text="⬅️ В меню", callback_data="menu_main")
    await callback.message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="HTML")