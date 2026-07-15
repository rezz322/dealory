from aiogram import Router, F, types
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from api_client.backend import backend_api
from utils.helpers import get_user_lang, get_user_curr
from core.messages import MESSAGES
from core.keyboards import (
    get_auto_purchase_confirmation_keyboard,
    get_manual_purchase_confirmation_keyboard,
    get_orders_main_menu_keyboard,
    get_orders_history_keyboard,
    get_order_details_keyboard
)

router = Router()

class OrderStates(StatesGroup):
    awaiting_quantity = State()

@router.callback_query(F.data.startswith("catalog_buy_"))
async def init_purchase_callback(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    parts = callback.data.split("_")
    service_id = int(parts[2])
    index = int(parts[3])
    
    service = await backend_api.get_service(service_id)
    if not service:
        await callback.message.reply_text(MESSAGES[lang]["service_not_found"])
        return
        
    is_multi = service.get("isMulti", 1)
    
    if is_multi == 0:
        buyer_currency = await get_user_curr(user_id)
        price = float(service["price"])
        author_currency = service.get("currency", "USDT")
        
        if author_currency != buyer_currency:
            rate = await backend_api.get_rate(author_currency, buyer_currency)
            total_cost = price * rate
        else:
            total_cost = price
            
        msg = MESSAGES[lang]["order_confirm_buy_title"].format(
            title=service['title'],
            price=f"{total_cost:.2f}",
            currency=buyer_currency
        )
        await callback.message.reply_text(
            msg,
            reply_markup=get_auto_purchase_confirmation_keyboard(service_id, lang),
            parse_mode="Markdown"
        )
        
    else:
        await state.set_state(OrderStates.awaiting_quantity)
        await state.update_data(service_id=service_id, index=index)
        
        msg = MESSAGES[lang]["order_enter_quantity"].format(
            min_order=service.get('minOrder', 1),
            stock=service.get('stock', 99999)
        )
        await callback.message.reply_text(msg, parse_mode="Markdown")

@router.message(OrderStates.awaiting_quantity)
async def process_quantity(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    text = message.text.strip()
    
    data = await state.get_data()
    service_id = data["service_id"]
    
    service = await backend_api.get_service(service_id)
    if not service:
        await message.answer(MESSAGES[lang]["service_not_found"])
        await state.clear()
        return
        
    if not text.isdigit():
        await message.answer(MESSAGES[lang]["add_invalid_min_order"])
        return
        
    qty = int(text)
    min_order = service.get("minOrder", 1)
    stock = service.get("stock", 99999)
    
    if qty < min_order or qty > stock:
        await message.answer(MESSAGES[lang]["add_min_order_range"].format(min_order=min_order, stock=stock))
        return
        
    buyer_currency = await get_user_curr(user_id)
    price = float(service["price"])
    author_currency = service.get("currency", "USDT")
    
    if author_currency != buyer_currency:
        rate = await backend_api.get_rate(author_currency, buyer_currency)
        total_cost = price * rate * qty
    else:
        total_cost = price * qty
        
    await state.update_data(quantity=qty, total_cost=total_cost)
    
    msg = MESSAGES[lang]["order_confirm_qty_title"].format(
        title=service['title'],
        quantity=qty,
        price=f"{total_cost:.2f}",
        currency=buyer_currency
    )
    await message.answer(
        msg,
        reply_markup=get_manual_purchase_confirmation_keyboard(service_id, lang),
        parse_mode="Markdown"
    )

@router.callback_query(F.data == "confirm_order_no")
async def cancel_purchase_callback(callback: types.CallbackQuery, state: FSMContext):
    await callback.answer()
    await state.clear()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    await callback.message.edit_text(MESSAGES[lang]["order_cancelled"])

@router.callback_query(F.data.startswith("confirm_order_yes_"))
async def confirm_auto_purchase_callback(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    service_id = int(callback.data.split("_")[3])
    service = await backend_api.get_service(service_id)
    if not service:
        await callback.answer(MESSAGES[lang]["service_not_found"], show_alert=True)
        return
        
    buyer_currency = await get_user_curr(user_id)
    author_currency = service.get("currency", "USDT")
    rate = await backend_api.get_rate(author_currency, buyer_currency)
    
    order = await backend_api.buy_auto_delivery(user_id, service_id, buyer_currency, rate)
    if not order:
        await callback.message.edit_text(MESSAGES[lang]["order_error_funds"])
        return

    delivered_data = order.get("deliveredData", "")
    order_id = order.get("id")
    total_cost = float(order.get("price", 0))
    
    msg = MESSAGES[lang]["order_success_auto"].format(
        order_id=order_id,
        title=service['title'],
        price=f"{total_cost:.2f}",
        currency=buyer_currency,
        delivered_data=delivered_data
    )
    await callback.message.edit_text(msg, parse_mode="Markdown")

    seller_id = int(service["userId"])
    try:
        seller_lang = await get_user_lang(seller_id)
        seller_msg = MESSAGES[seller_lang]["seller_notif_auto"].format(
            title=service['title'],
            order_id=order_id,
            price=f"{total_cost:.2f}",
            currency=buyer_currency
        )
        await callback.bot.send_message(chat_id=seller_id, text=seller_msg, parse_mode="Markdown")
    except Exception as e:
        print(f"Error notifying seller {seller_id}: {e}")

@router.callback_query(F.data.startswith("confirm_manual_yes_"))
async def confirm_manual_purchase_callback(callback: types.CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    data = await state.get_data()
    quantity = data.get("quantity", 1)
    service_id = int(callback.data.split("_")[3])
    
    service = await backend_api.get_service(service_id)
    if not service:
        await callback.answer(MESSAGES[lang]["service_not_found"], show_alert=True)
        await state.clear()
        return

    order = await backend_api.create_manual_order(user_id, service_id, quantity)
    await state.clear()
    
    if not order:
        await callback.message.edit_text(MESSAGES[lang]["order_error_stock"])
        return
        
    order_id = order.get("id")
    total_price = float(order.get("price", 0))
    service_currency = order.get("currency", "USDT")
    
    buyer_success = MESSAGES[lang]["order_success_manual"].format(
        order_id=order_id,
        title=service['title'],
        quantity=quantity,
        price=f"{total_price:.2f}",
        currency=service_currency
    )
    await callback.message.edit_text(buyer_success, parse_mode="Markdown")

    seller_id = int(service["userId"])
    buyer_username = f"@{callback.from_user.username}" if callback.from_user.username else f"ID: {user_id}"
    
    try:
        seller_lang = await get_user_lang(seller_id)
        seller_notification = MESSAGES[seller_lang]["seller_notif_manual"].format(
            order_id=order_id,
            buyer_username=buyer_username,
            title=service['title'],
            quantity=quantity,
            price=f"{total_price:.2f}",
            currency=service_currency
        )
        await callback.bot.send_message(chat_id=seller_id, text=seller_notification, parse_mode="Markdown")
    except Exception as e:
        print(f"Error sending push notification to seller {seller_id}: {e}")

@router.message(F.text.in_({"📦 Orders", "📦 Заказы"}))
async def cmd_orders(message: types.Message):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    
    await message.answer(
        MESSAGES[lang]["orders_menu_title"],
        reply_markup=get_orders_main_menu_keyboard(lang),
        parse_mode="Markdown"
    )

@router.callback_query(F.data == "orders_main_menu")
async def orders_main_menu_callback(callback: types.CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    await callback.message.edit_text(
        MESSAGES[lang]["orders_menu_title"],
        reply_markup=get_orders_main_menu_keyboard(lang),
        parse_mode="Markdown"
    )

@router.callback_query(F.data.startswith("orders_history_"))
async def orders_history_callback(callback: types.CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    parts = callback.data.split("_")
    role = parts[2]
    current_page = int(parts[3])
    
    if role == "buyer":
        orders = await backend_api.get_orders_by_buyer(user_id)
        title_text = MESSAGES[lang]["orders_buyer_title"]
        empty_msg = MESSAGES[lang]["orders_buyer_empty"]
    else:
        orders = await backend_api.get_orders_by_seller(user_id)
        title_text = MESSAGES[lang]["orders_seller_title"]
        empty_msg = MESSAGES[lang]["orders_seller_empty"]

    if not orders:
        back_btn = [[types.InlineKeyboardButton(text="⬅️ Назад" if lang == "ru" else "⬅️ Back", callback_data="orders_main_menu")]]
        await callback.message.edit_text(empty_msg, reply_markup=types.InlineKeyboardMarkup(inline_keyboard=back_btn))
        return

    per_page = 5
    total_pages = (len(orders) + per_page - 1) // per_page
    
    start_idx = current_page * per_page
    end_idx = start_idx + per_page
    page_orders = orders[start_idx:end_idx]
    
    msg = title_text + MESSAGES[lang]["orders_history_instruction"]
    await callback.message.edit_text(
        msg,
        reply_markup=get_orders_history_keyboard(page_orders, current_page, total_pages, role, lang),
        parse_mode="Markdown"
    )

@router.callback_query(F.data.startswith("order_view_"))
async def order_view_callback(callback: types.CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    parts = callback.data.split("_")
    order_id = int(parts[2])
    page = int(parts[3])
    role = parts[4]
    
    order = await backend_api.get_order(order_id)
    if not order:
        await callback.message.reply_text(MESSAGES[lang]["service_not_found"])
        return
        
    buyer_id = int(order["buyerId"])
    seller_id = int(order["sellerId"])
    title = order["title"]
    price = float(order["price"])
    currency = order["currency"]
    status = order["status"]
    qty = order.get("quantity", 1)
    delivered_data = order.get("deliveredData", "")
    created_at = order.get("createdAt", "—")
    if "T" in created_at:
        created_at = created_at.split("T")[0]
        
    status_label = MESSAGES[lang]["order_status_new"] if status == "new" else MESSAGES[lang]["order_status_completed"]
    
    details = MESSAGES[lang]["order_details_title"].format(
        order_id=order_id,
        title=title,
        quantity=qty,
        price=f"{price:.2f}",
        currency=currency,
        status_label=status_label,
        created_at=created_at
    )
    if delivered_data:
        details += MESSAGES[lang]["order_details_delivered"].format(delivered_data=delivered_data)
            
    await callback.message.edit_text(
        details,
        reply_markup=get_order_details_keyboard(order_id, buyer_id, user_id, status, page, role, lang),
        parse_mode="Markdown"
    )

@router.callback_query(F.data.startswith("order_confirm_buyer_"))
async def confirm_buyer_order_callback(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    parts = callback.data.split("_")
    order_id = int(parts[3])
    page = int(parts[4])
    role = parts[5]
    
    order = await backend_api.get_order(order_id)
    if not order or order["status"] == "completed":
        await callback.answer(MESSAGES[lang]["order_already_confirmed"])
        return
        
    updated = await backend_api.confirm_order(order_id)
    if not updated:
        await callback.answer("❌ Error.")
        return
        
    await callback.answer(MESSAGES[lang]["order_confirmed_alert"], show_alert=True)
    
    price = float(order["price"])
    currency = order["currency"]
    seller_id = int(order["sellerId"])
    
    seller_balance = await backend_api.get_balance(seller_id)
    if seller_balance:
        usdt = seller_balance.get("usdtBalance", 0.0)
        gram = seller_balance.get("gramBalance", 0.0)
        ltc = seller_balance.get("ltcBalance", 0.0)
        
        if currency == "GRAM":
            gram += price
        elif currency == "LTC":
            ltc += price
        else:
            usdt += price
            
        await backend_api.update_balance(seller_id, usdt, gram, ltc)
        
    try:
        seller_lang = await get_user_lang(seller_id)
        seller_msg = MESSAGES[seller_lang]["seller_notif_confirmed"].format(
            order_id=order_id,
            price=f"{price:.2f}",
            currency=currency
        )
        await callback.bot.send_message(chat_id=seller_id, text=seller_msg, parse_mode="Markdown")
    except Exception as e:
        print(f"Error notifying seller {seller_id}: {e}")
        
    await callback.message.edit_text(
        MESSAGES[lang]["order_confirmed_success_msg"],
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(text="⬅️ Назад" if lang == "ru" else "⬅️ Back", callback_data=f"orders_history_{role}_{page}")]
        ])
    )
