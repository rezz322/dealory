from aiogram import Router, F, types
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from api_client.backend import backend_api
from utils.helpers import get_user_lang, get_user_curr
from core.messages import MESSAGES
from core.keyboards import (
    get_main_menu,
    get_create_categories_keyboard,
    get_type_keyboard,
    get_back_cancel_keyboard
)

router = Router()

class CreateServiceStates(StatesGroup):
    category = State()
    product_type = State()
    stock = State()
    min_order = State()
    title = State()
    description = State()
    price = State()

@router.message(F.text.in_({"➕ Добавить", "➕ Add", "➕ Добавить услугу"}))
async def cmd_create_service(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    
    await state.set_state(CreateServiceStates.category)
    await message.answer(
        MESSAGES[lang]["add_choose_cat"],
        reply_markup=get_create_categories_keyboard(lang)
    )

@router.message(CreateServiceStates.category)
async def service_category(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    text = message.text
    
    if text in ["❌ Отмена", "❌ Cancel"]:
        await state.clear()
        await message.answer(MESSAGES[lang]["add_cancelled"], reply_markup=get_main_menu(lang))
        return
        
    category_mapping = {
        "Telegram Bots": "Telegram Bots", "🤖 Тг Боты": "Telegram Bots",
        "Design": "Design", "🎨 Дизайн": "Design",
        "Programming": "Programming", "💻 Программирование": "Programming",
        "Promotion": "Promotion", "📈 Продвижение": "Promotion",
        "AI Services": "AI Services", "🧠 ИИ Сервисы": "AI Services"
    }
    
    if text not in category_mapping:
        await message.answer(MESSAGES[lang]["add_invalid_cat"])
        return
        
    await state.update_data(category=category_mapping[text])
    await state.set_state(CreateServiceStates.product_type)
    
    await message.answer(
        MESSAGES[lang]["add_choose_type"],
        reply_markup=get_type_keyboard(lang)
    )

@router.message(CreateServiceStates.product_type)
async def service_type(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    text = message.text
    
    if text in ["❌ Отмена", "❌ Cancel"]:
        await state.clear()
        await message.answer(MESSAGES[lang]["add_cancelled"], reply_markup=get_main_menu(lang))
        return
        
    if text in ["⬅️ Назад", "⬅️ Back"]:
        await state.set_state(CreateServiceStates.category)
        await message.answer(
            MESSAGES[lang]["add_choose_cat"],
            reply_markup=get_create_categories_keyboard(lang)
        )
        return

    # Одноразовый товар с автовыдачей
    if text in [
        "⚡ С автовыдачей (Логин:Пароль, Ключи, Ссылки)",
        "📦 Одноразовый (Ключ/Аккаунт/1 шт)", 
        "📦 One-time (Key/Account/1 pc)", 
        "📦 Одноразовый (С автовыдачей)"
    ]:
        await state.update_data(is_multi=0, type="digital")
        await state.set_state(CreateServiceStates.stock)
        
        await message.answer(
            MESSAGES[lang]["add_stock_digital"],
            reply_markup=get_back_cancel_keyboard(lang),
            parse_mode="Markdown"
        )
        
    # Многоразовый/Услуга
    elif text in [
        "🤝 Без автовыдачи (Личное выполнение / Услуга)",
        "♾ Многоразовый (Услуга/Безлимит)", 
        "♾ Reusable (Service/Unlimited)"
    ]:
        await state.update_data(is_multi=1, type="service")
        await state.set_state(CreateServiceStates.stock)
        
        await message.answer(
            MESSAGES[lang]["add_stock_service"],
            reply_markup=get_back_cancel_keyboard(lang),
            parse_mode="Markdown"
        )
        
    else:
        await message.answer(MESSAGES[lang]["add_invalid_type"])

@router.message(CreateServiceStates.stock)
async def service_stock(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    text = message.text
    
    if text in ["❌ Отмена", "❌ Cancel"]:
        await state.clear()
        await message.answer(MESSAGES[lang]["add_cancelled"], reply_markup=get_main_menu(lang))
        return
        
    if text in ["⬅️ Назад", "⬅️ Back"]:
        await state.set_state(CreateServiceStates.product_type)
        await message.answer(
            MESSAGES[lang]["add_choose_type"],
            reply_markup=get_type_keyboard(lang)
        )
        return
        
    data = await state.get_data()
    product_type = data.get("type", "")
    
    if product_type == "digital":
        items = [line.strip() for line in text.split('\n') if line.strip()]
        if not items:
            await message.answer(MESSAGES[lang]["add_invalid_stock_digital"])
            return
            
        await state.update_data(uploaded_items=items, stock=len(items))
        await state.set_state(CreateServiceStates.min_order)
        
        await message.answer(
            MESSAGES[lang]["add_min_order"],
            reply_markup=get_back_cancel_keyboard(lang)
        )
        
    else:
        if not text.isdigit():
            await message.answer(MESSAGES[lang]["add_invalid_stock_service"])
            return
            
        await state.update_data(stock=int(text))
        await state.set_state(CreateServiceStates.min_order)
        
        await message.answer(
            MESSAGES[lang]["add_min_order"],
            reply_markup=get_back_cancel_keyboard(lang)
        )

@router.message(CreateServiceStates.min_order)
async def service_min_order(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    text = message.text
    
    if text in ["❌ Отмена", "❌ Cancel"]:
        await state.clear()
        await message.answer(MESSAGES[lang]["add_cancelled"], reply_markup=get_main_menu(lang))
        return
        
    if text in ["⬅️ Назад", "⬅️ Back"]:
        await state.set_state(CreateServiceStates.stock)
        data = await state.get_data()
        product_type = data.get("type", "")
        
        if product_type == "digital":
            stock_msg = MESSAGES[lang]["add_stock_digital"]
        else:
            stock_msg = MESSAGES[lang]["add_stock_service"]
        await message.answer(stock_msg, reply_markup=get_back_cancel_keyboard(lang), parse_mode="Markdown")
        return
        
    if not text.isdigit():
        await message.answer(MESSAGES[lang]["add_invalid_min_order"])
        return
        
    val = int(text)
    data = await state.get_data()
    stock = data.get("stock", 99999)
    
    if val < 1:
        await message.answer(MESSAGES[lang]["add_min_order_range"].format(min_order=1, stock=stock))
        return
        
    if val > stock:
        await message.answer(MESSAGES[lang]["add_min_order_exceed"].format(stock=stock))
        return
        
    await state.update_data(min_order=val)
    await state.set_state(CreateServiceStates.title)
    
    await message.answer(
        MESSAGES[lang]["add_title"],
        reply_markup=get_back_cancel_keyboard(lang)
    )

@router.message(CreateServiceStates.title)
async def service_title(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    text = message.text
    
    if text in ["❌ Отмена", "❌ Cancel"]:
        await state.clear()
        await message.answer(MESSAGES[lang]["add_cancelled"], reply_markup=get_main_menu(lang))
        return
        
    if text in ["⬅️ Назад", "⬅️ Back"]:
        await state.set_state(CreateServiceStates.min_order)
        await message.answer(
            MESSAGES[lang]["add_min_order"],
            reply_markup=get_back_cancel_keyboard(lang)
        )
        return
        
    if len(text) < 2 or len(text) > 60:
        await message.answer(MESSAGES[lang]["add_invalid_title"].format(length=len(text)))
        return
        
    await state.update_data(title=text)
    await state.set_state(CreateServiceStates.description)
    
    await message.answer(
        MESSAGES[lang]["add_description"],
        reply_markup=get_back_cancel_keyboard(lang)
    )

@router.message(CreateServiceStates.description)
async def service_description(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    text = message.text
    
    if text in ["❌ Отмена", "❌ Cancel"]:
        await state.clear()
        await message.answer(MESSAGES[lang]["add_cancelled"], reply_markup=get_main_menu(lang))
        return
        
    if text in ["⬅️ Назад", "⬅️ Back"]:
        await state.set_state(CreateServiceStates.title)
        await message.answer(
            MESSAGES[lang]["add_title"],
            reply_markup=get_back_cancel_keyboard(lang)
        )
        return
        
    if len(text) < 10 or len(text) > 1500:
        await message.answer(MESSAGES[lang]["add_invalid_description"].format(length=len(text)))
        return
        
    await state.update_data(description=text)
    await state.set_state(CreateServiceStates.price)
    
    currency = await get_user_curr(user_id)
    await message.answer(
        MESSAGES[lang]["add_price"].format(currency=currency),
        reply_markup=get_back_cancel_keyboard(lang),
        parse_mode="Markdown"
    )

@router.message(CreateServiceStates.price)
async def service_price(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    text = message.text.replace(",", ".").strip()
    
    if text in ["❌ Отмена", "❌ Cancel"]:
        await state.clear()
        await message.answer(MESSAGES[lang]["add_cancelled"], reply_markup=get_main_menu(lang))
        return
        
    if text in ["⬅️ Назад", "⬅️ Back"]:
        await state.set_state(CreateServiceStates.description)
        await message.answer(
            MESSAGES[lang]["add_description"],
            reply_markup=get_back_cancel_keyboard(lang)
        )
        return
        
    try:
        price_value = float(text)
    except ValueError:
        await message.answer(MESSAGES[lang]["add_invalid_price"])
        return
        
    if price_value < 0.01 or price_value > 1000000:
        await message.answer(MESSAGES[lang]["add_price_range"])
        return
        
    currency = await get_user_curr(user_id)
    data = await state.get_data()
    
    payload = {
        "userId": user_id,
        "category": data["category"],
        "isMulti": data["is_multi"],
        "stock": data["stock"],
        "minOrder": data["min_order"],
        "title": data["title"],
        "description": data["description"],
        "price": str(price_value),
        "currency": currency
    }
    if "uploaded_items" in data:
        payload["uploadedItems"] = data["uploaded_items"]
        
    await backend_api.create_service(payload)
    await state.clear()
    
    await message.answer(MESSAGES[lang]["add_success"], reply_markup=get_main_menu(lang))
