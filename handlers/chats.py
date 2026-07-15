from aiogram import Router, F, types
from api_client.backend import backend_api
from utils.helpers import get_user_lang
from core.messages import MESSAGES
from core.keyboards import (
    get_active_chats_keyboard,
    get_exit_chat_keyboard,
    get_main_menu
)

router = Router()

@router.message(F.text.in_({"💬 Chats", "💬 Чаты"}))
async def cmd_chats_list(message: types.Message):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    
    purchases = await backend_api.get_orders_by_buyer(user_id)
    sales = await backend_api.get_orders_by_seller(user_id)
    
    my_orders = []
    seen_ids = set()
    for o in (purchases + sales):
        if o["id"] not in seen_ids:
            my_orders.append(o)
            seen_ids.add(o["id"])
            
    my_orders = sorted(my_orders, key=lambda x: x["id"], reverse=True)[:10]
    
    if not my_orders:
        await message.answer(MESSAGES[lang]["chats_empty"])
        return
        
    await message.answer(
        MESSAGES[lang]["chats_select"],
        reply_markup=get_active_chats_keyboard(my_orders, lang),
        parse_mode="Markdown"
    )

@router.callback_query(F.data.startswith("order_chat_"))
async def open_order_chat_callback(callback: types.CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    order_id = int(callback.data.split("_")[2])
    order = await backend_api.get_order(order_id)
    
    if not order:
        await callback.message.reply_text(MESSAGES[lang]["service_not_found"])
        return
        
    await backend_api.set_active_chat(user_id, order_id)
    
    msg = MESSAGES[lang]["chat_entered"].format(order_id=order_id)
    await callback.message.reply_text(
        msg,
        reply_markup=get_exit_chat_keyboard(lang),
        parse_mode="Markdown"
    )
    
    buyer_id = int(order["buyerId"])
    seller_id = int(order["sellerId"])
    recipient_id = seller_id if user_id == buyer_id else buyer_id
    
    try:
        recipient_lang = await get_user_lang(recipient_id)
        role = MESSAGES[recipient_lang]["chat_role_buyer"] if user_id == buyer_id else MESSAGES[recipient_lang]["chat_role_seller"]
        
        notif = MESSAGES[recipient_lang]["chat_notif_entered"].format(
            role=role,
            order_id=order_id
        )
        await callback.bot.send_message(chat_id=recipient_id, text=notif)
    except Exception as e:
        print(f"Error alerting recipient {recipient_id}: {e}")

@router.callback_query(F.data == "close_current_chat")
async def close_chat_callback(callback: types.CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    await backend_api.close_active_chat(user_id)
    await callback.message.reply_text(MESSAGES[lang]["chat_exited"], reply_markup=get_main_menu(lang))

@router.message(F.text.in_({"🚪 Выйти из чата", "🚪 Exit Chat"}))
async def cmd_close_chat(message: types.Message):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    
    await backend_api.close_active_chat(user_id)
    await message.answer(MESSAGES[lang]["chat_exited"], reply_markup=get_main_menu(lang))

SYSTEM_BUTTONS = {
    "🔎 Catalog", "🔎 Каталог", 
    "➕ Добавить", "➕ Add", "➕ Добавить услугу",
    "📦 Orders", "📦 Заказы", 
    "💬 Chats", "💬 Чаты", 
    "💎 Активы", "💎 Assets", 
    "👤 Profile", "👤 Профиль", 
    "🌐 Язык", "🌐 Language", 
    "ℹ️ Помощь", "ℹ️ Help",
    "🚪 Выйти из чата", "🚪 Exit Chat"
}

@router.message(F.text & ~F.text.in_(SYSTEM_BUTTONS) & ~F.text.startswith("/"))
async def forward_chat_messages(message: types.Message):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    
    active_chat = await backend_api.get_active_chat(user_id)
    if not active_chat:
        return
        
    order_id = int(active_chat["activeOrderId"])
    order = await backend_api.get_order(order_id)
    if not order:
        await backend_api.close_active_chat(user_id)
        return
        
    buyer_id = int(order["buyerId"])
    seller_id = int(order["sellerId"])
    
    recipient_id = seller_id if user_id == buyer_id else buyer_id
    
    try:
        recipient_lang = await get_user_lang(recipient_id)
        label = "🔴 [Покупатель]" if user_id == buyer_id else "🔵 [Продавец]"
        if recipient_lang == "en":
            label = "🔴 [Buyer]" if user_id == buyer_id else "🔵 [Seller]"
            
        forwarded_msg = f"💬 *Чат заказа #{order_id}*\n{label}: {message.text}"
        await message.bot.send_message(chat_id=recipient_id, text=forwarded_msg, parse_mode="Markdown")
    except Exception as e:
        await message.reply_text(MESSAGES[lang]["chat_deliver_error"])
