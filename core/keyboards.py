from aiogram import types

def get_main_menu(lang: str) -> types.ReplyKeyboardMarkup:
    if lang == "ru":
        keyboard = [
            [types.KeyboardButton(text="🔎 Каталог"), types.KeyboardButton(text="➕ Добавить")],
            [types.KeyboardButton(text="📦 Заказы"), types.KeyboardButton(text="💬 Чаты")],
            [types.KeyboardButton(text="👤 Профиль"), types.KeyboardButton(text="🌐 Язык")],
            [types.KeyboardButton(text="ℹ️ Помощь")]
        ]
    else:
        keyboard = [
            [types.KeyboardButton(text="🔎 Catalog"), types.KeyboardButton(text="➕ Add")],
            [types.KeyboardButton(text="📦 Orders"), types.KeyboardButton(text="💬 Chats")],
            [types.KeyboardButton(text="👤 Profile"), types.KeyboardButton(text="🌐 Language")],
            [types.KeyboardButton(text="ℹ️ Help")]
        ]
    return types.ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)

def get_catalog_categories_keyboard(lang: str) -> types.InlineKeyboardMarkup:
    if lang == "ru":
        buttons = [
            [types.InlineKeyboardButton(text="🤖 Тг Боты", callback_data="cat_view_Telegram Bots")],
            [types.InlineKeyboardButton(text="🎨 Дизайн", callback_data="cat_view_Design")],
            [types.InlineKeyboardButton(text="💻 Программирование", callback_data="cat_view_Programming")],
            [types.InlineKeyboardButton(text="📈 Продвижение", callback_data="cat_view_Promotion")],
            [types.InlineKeyboardButton(text="🧠 ИИ Сервисы", callback_data="cat_view_AI Services")],
            [types.InlineKeyboardButton(text="🌍 Показать все услуги", callback_data="cat_view_all")]
        ]
    else:
        buttons = [
            [types.InlineKeyboardButton(text="🤖 Telegram Bots", callback_data="cat_view_Telegram Bots")],
            [types.InlineKeyboardButton(text="🎨 Design", callback_data="cat_view_Design")],
            [types.InlineKeyboardButton(text="💻 Programming", callback_data="cat_view_Programming")],
            [types.InlineKeyboardButton(text="📈 Promotion", callback_data="cat_view_Promotion")],
            [types.InlineKeyboardButton(text="🧠 AI Services", callback_data="cat_view_AI Services")],
            [types.InlineKeyboardButton(text="🌍 Show All Services", callback_data="cat_view_all")]
        ]
    return types.InlineKeyboardMarkup(inline_keyboard=buttons)

def get_catalog_keyboard(index: int, total: int, lang: str, author_id: int, user_id: int, service_id: int) -> types.InlineKeyboardMarkup:
    btn_prev = types.InlineKeyboardButton(text="⬅️", callback_data=f"catalog_prev_{index}")
    btn_next = types.InlineKeyboardButton(text="➡️", callback_data=f"catalog_next_{index}")
    btn_page = types.InlineKeyboardButton(text=f"{index + 1}/{total}", callback_data="noop")
    
    navigation_row = []
    if total > 1:
        navigation_row = [btn_prev, btn_page, btn_next]
        
    action_row = []
    if author_id == user_id:
        del_text = "🗑️ Удалить услугу" if lang == "ru" else "🗑️ Delete Service"
        action_row = [types.InlineKeyboardButton(text=del_text, callback_data=f"catalog_del_{service_id}_{index}")]
    else:
        buy_text = "💳 Купить" if lang == "ru" else "💳 Buy"
        action_row = [types.InlineKeyboardButton(text=buy_text, callback_data=f"catalog_buy_{service_id}_{index}")]
        
    back_text = "⬅️ Назад в категории" if lang == "ru" else "⬅️ Back to Categories"
    back_row = [types.InlineKeyboardButton(text=back_text, callback_data="catalog_back_to_cats")]
    
    keyboard = []
    if navigation_row:
        keyboard.append(navigation_row)
    keyboard.append(action_row)
    keyboard.append(back_row)
    
    return types.InlineKeyboardMarkup(inline_keyboard=keyboard)

def get_create_categories_keyboard(lang: str) -> types.ReplyKeyboardMarkup:
    if lang == "ru":
        keyboard = [
            [types.KeyboardButton(text="🤖 Тг Боты"), types.KeyboardButton(text="🎨 Дизайн")],
            [types.KeyboardButton(text="💻 Программирование"), types.KeyboardButton(text="📈 Продвижение")],
            [types.KeyboardButton(text="🧠 ИИ Сервисы")],
            [types.KeyboardButton(text="❌ Отмена")]
        ]
    else:
        keyboard = [
            [types.KeyboardButton(text="Telegram Bots"), types.KeyboardButton(text="Design")],
            [types.KeyboardButton(text="Programming"), types.KeyboardButton(text="Promotion")],
            [types.KeyboardButton(text="AI Services")],
            [types.KeyboardButton(text="❌ Cancel")]
        ]
    return types.ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)

def get_type_keyboard(lang: str) -> types.ReplyKeyboardMarkup:
    if lang == "ru":
        keyboard = [
            [types.KeyboardButton(text="⚡ С автовыдачей (Логин:Пароль, Ключи, Ссылки)")],
            [types.KeyboardButton(text="🤝 Без автовыдачи (Личное выполнение / Услуга)")],
            [types.KeyboardButton(text="⬅️ Назад"), types.KeyboardButton(text="❌ Отмена")]
        ]
    else:
        keyboard = [
            [types.KeyboardButton(text="📦 One-time (Key/Account/1 pc)")],
            [types.KeyboardButton(text="♾ Reusable (Service/Unlimited)")],
            [types.KeyboardButton(text="⬅️ Back"), types.KeyboardButton(text="❌ Cancel")]
        ]
    return types.ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)

def get_back_cancel_keyboard(lang: str) -> types.ReplyKeyboardMarkup:
    if lang == "ru":
        return types.ReplyKeyboardMarkup(keyboard=[[types.KeyboardButton(text="⬅️ Назад"), types.KeyboardButton(text="❌ Отмена")]], resize_keyboard=True)
    return types.ReplyKeyboardMarkup(keyboard=[[types.KeyboardButton(text="⬅️ Back"), types.KeyboardButton(text="❌ Cancel")]], resize_keyboard=True)

def get_language_selection_keyboard() -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [
            types.InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
            types.InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en")
        ]
    ])

def get_profile_keyboard(lang: str) -> types.InlineKeyboardMarkup:
    if lang == "ru":
        return types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(text="💱 Изменить валюту", callback_data="currency_menu")],
            [
                types.InlineKeyboardButton(text="📥 Пополнить баланс", callback_data="wallet_deposit"),
                types.InlineKeyboardButton(text="📤 Вывести средства", callback_data="wallet_withdraw")
            ]
        ])
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="Change Currency", callback_data="currency_menu")],
        [
            types.InlineKeyboardButton(text="📥 Deposit", callback_data="wallet_deposit"),
            types.InlineKeyboardButton(text="📤 Withdraw", callback_data="wallet_withdraw")
        ]
    ])

def get_currency_menu_keyboard(lang: str) -> types.InlineKeyboardMarkup:
    back_label = "⬅️ Вернуться" if lang == "ru" else "⬅️ Back"
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [
            types.InlineKeyboardButton(text="🟢 USDT", callback_data="set_currency_USDT"),
            types.InlineKeyboardButton(text="💎 GRAM", callback_data="set_currency_GRAM"),
            types.InlineKeyboardButton(text="🥈 LTC", callback_data="set_currency_LTC")
        ],
        [types.InlineKeyboardButton(text=back_label, callback_data="currency_back_to_profile")]
    ])

def get_auto_purchase_confirmation_keyboard(service_id: int, lang: str) -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [
            types.InlineKeyboardButton(text="✅ Да, купить" if lang == "ru" else "✅ Yes, buy", callback_data=f"confirm_order_yes_{service_id}"),
            types.InlineKeyboardButton(text="❌ Отмена" if lang == "ru" else "❌ Cancel", callback_data="confirm_order_no")
        ]
    ])

def get_manual_purchase_confirmation_keyboard(service_id: int, lang: str) -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [
            types.InlineKeyboardButton(text="✅ Подтверждаю" if lang == "ru" else "✅ Confirm", callback_data=f"confirm_manual_yes_{service_id}"),
            types.InlineKeyboardButton(text="❌ Отмена" if lang == "ru" else "❌ Cancel", callback_data="confirm_order_no")
        ]
    ])

def get_orders_main_menu_keyboard(lang: str) -> types.InlineKeyboardMarkup:
    if lang == "ru":
        return types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(text="🛒 Мои Покупки", callback_data="orders_history_buyer_0")],
            [types.InlineKeyboardButton(text="💰 Мои Продажи", callback_data="orders_history_seller_0")]
        ])
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="🛒 My Purchases", callback_data="orders_history_buyer_0")],
        [types.InlineKeyboardButton(text="💰 My Sales", callback_data="orders_history_seller_0")]
    ])

def get_orders_history_keyboard(page_orders: list, current_page: int, total_pages: int, role: str, lang: str) -> types.InlineKeyboardMarkup:
    keyboard_buttons = []
    for o in page_orders:
        o_id = o["id"]
        o_title = o["title"]
        o_status = o["status"]
        st_icon = "⏳" if o_status == "new" else "🟢"
        btn_text = f"{st_icon} Заказ #{o_id} | {o_title[:20]}..."
        keyboard_buttons.append([types.InlineKeyboardButton(text=btn_text, callback_data=f"order_view_{o_id}_{current_page}_{role}")])
        
    nav_buttons = []
    if current_page > 0:
        nav_buttons.append(types.InlineKeyboardButton(text="⬅️ Предыдущая" if lang == "ru" else "⬅️ Prev", callback_data=f"orders_history_{role}_{current_page - 1}"))
    if total_pages > 1:
        nav_buttons.append(types.InlineKeyboardButton(text=f"{current_page + 1}/{total_pages}", callback_data="noop"))
    if current_page < total_pages - 1:
        nav_buttons.append(types.InlineKeyboardButton(text="Следующая ➡️" if lang == "ru" else "Next ➡️", callback_data=f"orders_history_{role}_{current_page + 1}"))
        
    if nav_buttons:
        keyboard_buttons.append(nav_buttons)
        
    back_label = "⬅️ Вернуться в меню" if lang == "ru" else "⬅️ Back to Menu"
    keyboard_buttons.append([types.InlineKeyboardButton(text=back_label, callback_data="orders_main_menu")])
    
    return types.InlineKeyboardMarkup(inline_keyboard=keyboard_buttons)

def get_order_details_keyboard(order_id: int, buyer_id: int, user_id: int, status: str, page: int, role: str, lang: str) -> types.InlineKeyboardMarkup:
    buttons = []
    if status == "new" and user_id == buyer_id:
        confirm_label = "🟢 Подтвердить выполнение" if lang == "ru" else "🟢 Confirm execution"
        buttons.append([types.InlineKeyboardButton(text=confirm_label, callback_data=f"order_confirm_buyer_{order_id}_{page}_{role}")])
        
    chat_label = "💬 Чат заказа" if lang == "ru" else "💬 Order Chat"
    buttons.append([types.InlineKeyboardButton(text=chat_label, callback_data=f"order_chat_{order_id}")])
    
    back_label = "⬅️ Назад в историю" if lang == "ru" else "⬅️ Back to History"
    buttons.append([types.InlineKeyboardButton(text=back_label, callback_data=f"orders_history_{role}_{page}")])
    
    return types.InlineKeyboardMarkup(inline_keyboard=buttons)

def get_active_chats_keyboard(my_orders: list, lang: str) -> types.InlineKeyboardMarkup:
    keyboard_buttons = []
    for o in my_orders:
        o_id = o["id"]
        o_title = o["title"]
        btn_text = f"💬 Чат по заказу #{o_id} ({o_title[:15]})" if lang == "ru" else f"💬 Chat for Order #{o_id} ({o_title[:15]})"
        keyboard_buttons.append([types.InlineKeyboardButton(text=btn_text, callback_data=f"order_chat_{o_id}")])
    return types.InlineKeyboardMarkup(inline_keyboard=keyboard_buttons)

def get_exit_chat_keyboard(lang: str) -> types.InlineKeyboardMarkup:
    return types.InlineKeyboardMarkup(inline_keyboard=[
        [types.InlineKeyboardButton(text="🚪 Выйти из чата" if lang == "ru" else "🚪 Exit Chat", callback_data="close_current_chat")]
    ])
