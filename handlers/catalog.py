from aiogram import Router, F, types
from api_client.backend import backend_api
from utils.helpers import get_user_lang, get_user_curr, get_converted_price_string
from core.messages import MESSAGES
from core.keyboards import (
    get_catalog_categories_keyboard,
    get_catalog_keyboard
)

router = Router()

@router.message(F.text.in_({"🔎 Catalog", "🔎 Каталог"}))
async def cmd_catalog(message: types.Message):
    user_id = message.from_user.id
    lang = await get_user_lang(user_id)
    
    await message.answer(
        MESSAGES[lang]["catalog_choose_cat"],
        reply_markup=get_catalog_categories_keyboard(lang)
    )

@router.callback_query(F.data.startswith("cat_view_"))
async def select_category_callback(callback: types.CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    category = callback.data.split("_")[2]
    category_filter = None if category == "all" else category
    
    services = await backend_api.get_services(category_filter)
    if not services:
        await callback.message.edit_text(
            MESSAGES[lang]["catalog_empty"],
            reply_markup=get_catalog_categories_keyboard(lang)
        )
        return

    await display_service_page(callback.message, services, 0, lang, user_id, category)

@router.callback_query(F.data.startswith("catalog_next_"))
@router.callback_query(F.data.startswith("catalog_prev_"))
async def scroll_catalog_callback(callback: types.CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    parts = callback.data.split("_")
    current_index = int(parts[2])
    
    text = callback.message.text or ""
    category_name = "all"
    if "Категория: " in text:
        cat_line = [line for line in text.split("\n") if "Категория: " in line]
        if cat_line:
            cat_val = cat_line[0].replace("Категория: ", "").strip()
            pretty_to_sys = {
                "🤖 Тг Боты": "Telegram Bots",
                "🎨 Дизайн": "Design",
                "💻 Программирование": "Programming",
                "📈 Продвижение": "Promotion",
                "🧠 ИИ Сервисы": "AI Services",
                "Все": "all"
            }
            category_name = pretty_to_sys.get(cat_val, "all")
    elif "Category: " in text:
        cat_line = [line for line in text.split("\n") if "Category: " in line]
        if cat_line:
            cat_val = cat_line[0].replace("Category: ", "").strip()
            category_name = cat_val if cat_val in ["Telegram Bots", "Design", "Programming", "Promotion", "AI Services"] else "all"

    category_filter = None if category_name == "all" else category_name
    services = await backend_api.get_services(category_filter)
    if not services:
        return

    if "next" in callback.data:
        target_index = (current_index + 1) % len(services)
    else:
        target_index = (current_index - 1) % len(services)

    await display_service_page(callback.message, services, target_index, lang, user_id, category_name)

@router.callback_query(F.data == "catalog_back_to_cats")
async def back_to_categories_callback(callback: types.CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    await callback.message.edit_text(
        MESSAGES[lang]["catalog_choose_cat"],
        reply_markup=get_catalog_categories_keyboard(lang)
    )

@router.callback_query(F.data.startswith("catalog_del_"))
async def delete_service_callback(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    lang = await get_user_lang(user_id)
    
    parts = callback.data.split("_")
    service_id = int(parts[2])
    
    service = await backend_api.get_service(service_id)
    if not service:
        await callback.answer(MESSAGES[lang]["service_not_found"])
        return

    title = service.get("title", "Unknown")
    await backend_api.delete_service(service_id)
    
    msg = MESSAGES[lang]["service_deleted"].format(title=title)
    await callback.answer(msg, show_alert=True)
    
    await callback.message.edit_text(
        MESSAGES[lang]["catalog_choose_cat"],
        reply_markup=get_catalog_categories_keyboard(lang)
    )

async def display_service_page(message: types.Message, services: list, index: int, lang: str, user_id: int, category: str):
    if index >= len(services):
        index = 0
    service = services[index]
    
    service_id = service["id"]
    author_id = int(service["userId"])
    title = service["title"]
    description = service.get("description", "")
    price = float(service["price"])
    author_currency = service.get("currency", "USDT")
    
    buyer_currency = await get_user_curr(user_id)
    display_price = await get_converted_price_string(price, author_currency, buyer_currency)
        
    pretty_categories = {
        "Telegram Bots": "🤖 Тг Боты",
        "Design": "🎨 Дизайн",
        "Programming": "💻 Программирование",
        "Promotion": "📈 Продвижение",
        "AI Services": "🧠 ИИ Сервисы"
    }
    
    display_category = pretty_categories.get(category, category) if lang == "ru" else category
    if category == "all":
        display_category = "Все" if lang == "ru" else "All"
        
    response = MESSAGES[lang]["service_view"].format(
        category=display_category,
        title=title,
        description=description,
        price=display_price
    )
        
    await message.edit_text(
        response,
        reply_markup=get_catalog_keyboard(index, len(services), lang, author_id, user_id, service_id),
        parse_mode="Markdown"
    )
