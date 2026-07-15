from aiogram import Router, F, types
from aiogram.filters import CommandStart, Command
from api_client.backend import backend_api
from utils.helpers import get_user_lang, get_user_curr
from core.messages import MESSAGES
from core.config import config
from core.keyboards import (
    get_main_menu,
    get_language_selection_keyboard,
    get_profile_keyboard,
    get_currency_menu_keyboard
)

router = Router()

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    user_id = message.from_user.id
    username = message.from_user.username or ""
    # Пытаемся сохранить пользователя на бэкенде
    await backend_api.save_user(user_id, username, "en")
    
    await message.answer(
        MESSAGES["en"]["welcome_choose_lang"],
        reply_markup=get_language_selection_keyboard()
    )

@router.callback_query(F.data.startswith("lang_"))
async def select_lang_callback(callback: types.CallbackQuery):
    await callback.answer()
    lang = callback.data.split("_")[1]
    user_id = callback.from_user.id
    
    await backend_api.update_language(user_id, lang)
    
    text = MESSAGES[lang]["welcome"]
    await callback.message.answer(text, parse_mode="Markdown", reply_markup=get_main_menu(lang))
    await callback.message.delete()

@router.message(Command("language"))
@router.message(F.text.in_({"🌐 Language", "🌐 Язык"}))
async def cmd_language(message: types.Message):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    await message.answer(
        MESSAGES[lang]["choose_lang"],
        reply_markup=get_language_selection_keyboard()
    )

@router.message(Command("help"))
@router.message(F.text.in_({"ℹ️ Help", "ℹ️ Помощь"}))
async def cmd_help(message: types.Message):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    help_text = MESSAGES[lang]["help"].format(
        news_channel=config.news_channel,
        community_chat=config.community_chat,
        updates_channel=config.updates_channel
    )
    await message.answer(help_text)

@router.message(Command("profile"))
@router.message(F.text.in_({"👤 Profile", "👤 Профиль"}))
async def cmd_profile(message: types.Message):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    
    user = await backend_api.get_user(user_id)
    if not user:
        user = await backend_api.save_user(user_id, message.from_user.username or "", lang)
        
    balance = await backend_api.get_balance(user_id)
    if not balance:
        balance = {"usdtBalance": 0.0, "gramBalance": 0.0, "ltcBalance": 0.0}
        
    usdt_bal = balance.get("usdtBalance", 0.0)
    gram_bal = balance.get("gramBalance", 0.0)
    ltc_bal = balance.get("ltcBalance", 0.0)

    purchases = await backend_api.get_orders_by_buyer(user_id)
    sales = await backend_api.get_orders_by_seller(user_id)
    all_services = await backend_api.get_services()
    user_services = [s for s in all_services if int(s.get("userId", 0)) == user_id]

    purchases_count = len(purchases)
    sales_count = len(sales)
    services_count = len(user_services)
    
    reg_date = user.get("createdAt", "—")
    if "T" in reg_date:
        reg_date = reg_date.split("T")[0]

    username = f"@{user.get('username')}" if user.get('username') else ("не указан" if lang == "ru" else "not set")
    currency = user.get("currency", "USDT")

    profile_text = MESSAGES[lang]["profile_text"].format(
        user_id=user_id,
        username=username,
        reg_date=reg_date,
        currency=currency,
        gram_bal=gram_bal,
        usdt_bal=usdt_bal,
        ltc_bal=ltc_bal,
        services_count=services_count,
        purchases_count=purchases_count,
        sales_count=sales_count
    )

    await message.answer(profile_text, reply_markup=get_profile_keyboard(lang), parse_mode="Markdown")

@router.callback_query(F.data == "currency_menu")
async def currency_menu_callback(callback: types.CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    await callback.message.edit_text(
        MESSAGES[lang]["currency_menu"],
        reply_markup=get_currency_menu_keyboard(lang)
    )

@router.callback_query(F.data.startswith("set_currency_"))
async def set_currency_callback(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    selected_currency = callback.data.split("_")[2]
    
    await backend_api.update_currency(user_id, selected_currency)
    success_msg = MESSAGES[lang]["currency_changed"].format(currency=selected_currency)
    await callback.answer(success_msg, show_alert=True)
    
    await update_profile_message(callback.message, user_id, lang)

@router.callback_query(F.data == "currency_back_to_profile")
async def currency_back_to_profile_callback(callback: types.CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    await update_profile_message(callback.message, user_id, lang)

async def update_profile_message(message: types.Message, user_id: int, lang: str):
    user = await backend_api.get_user(user_id)
    balance = await backend_api.get_balance(user_id)
    if not balance:
        balance = {"usdtBalance": 0.0, "gramBalance": 0.0, "ltcBalance": 0.0}
        
    usdt_bal = balance.get("usdtBalance", 0.0)
    gram_bal = balance.get("gramBalance", 0.0)
    ltc_bal = balance.get("ltcBalance", 0.0)

    purchases = await backend_api.get_orders_by_buyer(user_id)
    sales = await backend_api.get_orders_by_seller(user_id)
    all_services = await backend_api.get_services()
    user_services = [s for s in all_services if int(s.get("userId", 0)) == user_id]

    purchases_count = len(purchases)
    sales_count = len(sales)
    services_count = len(user_services)
    
    reg_date = user.get("createdAt", "—")
    if "T" in reg_date:
        reg_date = reg_date.split("T")[0]

    username = f"@{user.get('username')}" if user.get('username') else ("не указан" if lang == "ru" else "not set")
    currency = user.get("currency", "USDT")

    profile_text = MESSAGES[lang]["profile_text"].format(
        user_id=user_id,
        username=username,
        reg_date=reg_date,
        currency=currency,
        gram_bal=gram_bal,
        usdt_bal=usdt_bal,
        ltc_bal=ltc_bal,
        services_count=services_count,
        purchases_count=purchases_count,
        sales_count=sales_count
    )

    await message.edit_text(profile_text, reply_markup=get_profile_keyboard(lang), parse_mode="Markdown")

@router.callback_query(F.data.in_({"wallet_deposit", "wallet_withdraw"}))
async def wallet_stubs_callback(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    if callback.data == "wallet_deposit":
        msg = MESSAGES[lang]["wallet_deposit"]
    else:
        msg = MESSAGES[lang]["wallet_withdraw"]
        
    await callback.answer(msg, show_alert=True)

@router.message(F.text.in_({"💎 Assets", "💎 Активы"}))
async def cmd_assets(message: types.Message):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    balance = await backend_api.get_balance(user_id)
    if not balance:
        balance = {"usdtBalance": 0.0, "gramBalance": 0.0, "ltcBalance": 0.0}
    
    usdt_bal = balance.get("usdtBalance", 0.0)
    gram_bal = balance.get("gramBalance", 0.0)
    ltc_bal = balance.get("ltcBalance", 0.0)

    assets_msg = MESSAGES[lang]["assets_text"].format(
        gram_bal=gram_bal,
        usdt_bal=usdt_bal,
        ltc_bal=ltc_bal
    )
    await message.answer(assets_msg, parse_mode="Markdown")
