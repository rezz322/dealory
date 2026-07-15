# Localization texts for Dealory Telegram Bot

MESSAGES = {
    "ru": {
        "welcome_choose_lang": "👋 Welcome to Dealory!\nChoose your language / Выберите язык:",
        "welcome": (
            "🚀 *Добро пожаловать в Dealory!*\n\n"
            "Маркетплейс цифровых услуг внутри Telegram.\n\n"
            "Находите проверенных исполнителей, покупайте услуги "
            "и управляйте заказами в одном месте.\n\n"
            "🔐 *Безопасные сделки. Надёжные услуги.*"
        ),
        "choose_lang": "Выберите язык:",
        "help": (
            "🌐 Оставайтесь на связи с Dealory\n\n"
            "📢 Новости и объявления\n"
            "{news_channel}\n\n"
            "🇷🇺 Русскоязычное сообщество\n"
            "{community_chat}\n\n"
            "🔔 Обновления и релизы\n"
            "{updates_channel}"
        ),
        "profile_text": (
            "👤 *Ваш профиль Dealory*\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "🆔 *ID:* `{user_id}`\n"
            "👤 *Юзернейм:* {username}\n"
            "📅 *Регистрация:* {reg_date}\n"
            "💱 *Валюта цен:* {currency}\n\n"
            "💰 *Ваш баланс:*\n"
            "├ *{gram_bal:.2f} GRAM*\n"
            "├ *{usdt_bal:.2f} USDT*\n"
            "└ *{ltc_bal:.4f} LTC*\n\n"
            "💸 _Все выплаты за завершенные сделки автоматически поступают сюда._\n\n"
            "📊 *Статистика:*\n"
            "├ 🛠 *Создано услуг:* {services_count}\n"
            "├ 🛒 *Куплено товаров:* {purchases_count} шт.\n"
            "├ 📦 *Выполнено заказов (Продаж):* {sales_count} шт.\n"
            "└ ⭐ *Ваш рейтинг:* Новый пользователь\n\n"
            "ℹ️ _Оплата всех услуг на маркетплейсе защищена Гарантом и производится в криптовалюте (USDT/GRAM/LTC)._"
        ),
        "currency_menu": "💱 Выберите основную валюту для отображения цен:",
        "currency_changed": "✅ Валюта успешно изменена на {currency}!",
        "wallet_deposit": (
            "📥 *Пополнение баланса*\n\n"
            "Для пополнения баланса, пожалуйста, отправьте криптовалюту на адрес администратора.\n"
            "Данная функция в настоящее время тестируется."
        ),
        "wallet_withdraw": (
            "📤 *Вывод средств*\n\n"
            "Для вывода средств свяжитесь с поддержкой.\n"
            "Выводы обрабатываются в течение 24 часов."
        ),
        "assets_text": (
            "💰 *Ваши активы Dealory*\n\n"
            "├ *{gram_bal:.2f} GRAM*\n"
            "├ *{usdt_bal:.2f} USDT*\n"
            "└ *{ltc_bal:.4f} LTC*\n\n"
            "💸 Все выплаты за завершенные сделки автоматически поступают сюда."
        ),
        # Catalog
        "catalog_choose_cat": "🔎 Выберите категорию услуг, которую вы хотите посмотреть:",
        "catalog_empty": "📭 В этой категории пока нет услуг.",
        "service_deleted": "✅ Услуга {title} успешно удалена!",
        "service_not_found": "⚠️ Товар не найден.",
        "service_view": (
            "🔎 Категория: {category}\n\n"
            "🔹 Название: {title}\n"
            "📄 Описание: {description}\n"
            "💰 Цена: {price}"
        ),
        # Add Service
        "add_choose_cat": "🗂 Выберите категорию для вашей услуги:",
        "add_cancelled": "❌ Создание услуги отменено.",
        "add_invalid_cat": "⚠️ Пожалуйста, выберите категорию, используя кнопки на клавиатуре.",
        "add_choose_type": "🔄 Выберите тип товара:",
        "add_stock_digital": "📝 *Отлично! Отправьте данные для автовыдачи.*\nКаждый товар (например, `Логин:Пароль` или `Ключ`) присылайте **с новой строки**:",
        "add_stock_service": "🔢 *Сколько штук товара/услуг у вас в наличии?* (Введите число, максимум: 99999):",
        "add_invalid_type": "⚠️ Пожалуйста, выберите вариант, используя кнопки на клавиатуре.",
        "add_invalid_stock_digital": "⚠️ Вы не ввели ни одного ключа. Отправьте список ключей (каждый с новой строки):",
        "add_invalid_stock_service": "⚠️ Введите целое число штук (остаток):",
        "add_min_order": "📦 Укажите минимальное количество штук для покупки одним заказом (например, 1):",
        "add_invalid_min_order": "⚠️ Введите целое число:",
        "add_min_order_range": "⚠️ Количество должно быть от {min_order} до {stock} шт.!",
        "add_min_order_exceed": "⚠️ Минимальный заказ не может быть больше вашего склада ({stock} шт)! Введите заново:",
        "add_title": "📝 Введите название услуги:",
        "add_invalid_title": "⚠️ Название должно быть от 2 до 60 символов (сейчас: {length}).\nПожалуйста, введите название заново:",
        "add_description": "📄 Введите описание услуги:",
        "add_invalid_description": "⚠️ Описание должно быть от 10 до 1500 символов (сейчас: {length}).\nВведите описание заново:",
        "add_price": "💰 Введите цену услуги в валюте *{currency}* (число):",
        "add_invalid_price": "⚠️ Пожалуйста, введите корректное число для цены (например: 500 или 10.50):",
        "add_price_range": "⚠️ Цена должна быть в диапазоне от 0.01 до 1 000 000.\nВведите цену заново:",
        "add_success": "✅ Услуга/товар успешно создана и добавлена в каталог!",
        # Orders
        "order_confirm_buy_title": (
            "🛒 *Подтверждение покупки:*\n\n"
            "📦 *Товар:* {title}\n"
            "💰 *Стоимость:* {price} {currency}\n\n"
            "Вы подтверждаете покупку?"
        ),
        "order_enter_quantity": (
            "🔢 *Введите количество штук для покупки*\n"
            "Минимум: {min_order} шт., в наличии: {stock} шт.:"
        ),
        "order_confirm_qty_title": (
            "🛒 *Подтверждение заказа:*\n\n"
            "📦 *Товар:* {title}\n"
            "🔢 *Количество:* {quantity} шт.\n"
            "💰 *Итого к оплате:* {price} {currency}\n\n"
            "Вы подтверждаете заказ?"
        ),
        "order_cancelled": "❌ Покупка отменена.",
        "order_error_funds": "❌ Ошибка оплаты: недостаточно средств или товара нет в наличии.",
        "order_error_stock": "❌ Ошибка создания заказа: недостаточно товара на складе.",
        "order_success_auto": (
            "🎉 *Заказ #{order_id} успешно оплачен!*\n\n"
            "📦 *Товар:* {title}\n"
            "💰 *Списано:* {price} {currency}\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "⚡ *ДАННЫЕ АВТОВЫДАЧИ:* ⚡\n"
            f"`{{delivered_data}}`\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "ℹ️ _Данные скопируются автоматически при нажатии на них. Товар также доступен в разделе «📦 Заказы»._"
        ),
        "order_success_manual": (
            "🎉 *Заказ #{order_id} успешно создан!*\n\n"
            "📦 *Товар:* {title}\n"
            "🔢 *Количество:* {quantity} шт.\n"
            "💰 *Итого к оплате:* {price} {currency}\n\n"
            "🔔 Продавец мгновенно получил уведомление. Откройте раздел *«📦 Заказы»* или *«💬 Чаты»*, чтобы начать общение с продавцом!"
        ),
        "seller_notif_auto": (
            "💸 *Мгновенная продажа товара!*\n\n"
            "Покупатель приобрел ваш автовыдаваемый товар *\"{title}\"* (Заказ #{order_id}).\n"
            "💰 Сумма *{price} {currency}* успешно зачислена на ваш баланс."
        ),
        "seller_notif_manual": (
            "🔔 *У вас новый заказ #{order_id}!*\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "👤 *Покупатель:* {buyer_username}\n"
            "📦 *Товар:* {title}\n"
            "🔢 *Количество:* {quantity} шт.\n"
            "💰 *Сумма сделки:* {price} {currency}\n\n"
            "💬 Откройте раздел *«💬 Чаты»*, чтобы передать товар или обсудить детали с покупателем!"
        ),
        "orders_menu_title": "📦 *Управление заказами*\n\nВыбери, какую историю ты хочешь посмотреть:",
        "orders_buyer_title": "🛒 *Ваши покупки:*\n",
        "orders_seller_title": "💰 *Ваши продажи:*\n",
        "orders_buyer_empty": "📭 У вас пока нет купленных товаров.",
        "orders_seller_empty": "📭 У вас пока нет проданных товаров.",
        "orders_history_instruction": "Выберите заказ ниже для управления и перехода в чат:",
        "order_details_title": (
            "📦 *Информация о заказе #{order_id}*\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "🔹 *Услуга:* {title}\n"
            "🔢 *Количество:* {quantity} шт.\n"
            "💰 *Сумма:* {price} {currency}\n"
            "🚦 *Статус:* {status_label}\n"
            "📅 *Дата заказа:* {created_at}\n"
        ),
        "order_details_delivered": "⚡ *Данные автовыдачи:* `{delivered_data}`\n",
        "order_status_new": "⏳ В процессе / Escrow",
        "order_status_completed": "🟢 Завершен / Completed",
        "order_already_confirmed": "⚠️ Заказ уже подтвержден или не существует.",
        "order_confirmed_alert": "✅ Заказ подтвержден!",
        "order_confirmed_success_msg": "✅ Вы подтвердили выполнение заказа. Средства зачислены продавцу!",
        "seller_notif_confirmed": (
            "🟢 *Покупатель подтвердил выполнение заказа #{order_id}!* 🟢\n\n"
            "Сумма *{price} {currency}* успешно зачислена на ваш баланс."
        ),
        # Chats
        "chats_empty": "📭 У вас пока нет активных чатов по заказам.",
        "chats_select": "📂 *Выберите чат по заказу для общения:* ",
        "chat_entered": (
            "💬 *Вход в чат заказа #{order_id}*\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "Все ваши текстовые сообщения теперь будут пересылаться собеседнику.\n"
            "Для выхода нажмите кнопку ниже или воспользуйтесь главным меню."
        ),
        "chat_notif_entered": "🔔 Собеседник ({role}) вошел в чат заказа #{order_id}.",
        "chat_role_buyer": "Покупатель",
        "chat_role_seller": "Продавец",
        "chat_exited": "🚪 Вы вышли из чата.",
        "chat_deliver_error": "⚠️ Не удалось доставить сообщение. Возможно, собеседник заблокировал бота."
    },
    "en": {
        "welcome_choose_lang": "👋 Welcome to Dealory!\nChoose your language / Выберите язык:",
        "welcome": (
            "🚀 *Welcome to Dealory!*\n\n"
            "A digital service marketplace inside Telegram.\n\n"
            "Find verified sellers, purchase services, "
            "and manage your orders in one place.\n\n"
            "🔐 *Secure deals. Reliable services.*"
        ),
        "choose_lang": "Choose language:",
        "help": (
            "🌐 Stay connected with Dealory\n\n"
            "📢 News & Announcements\n"
            "{news_channel}\n\n"
            "🇷🇺 Russian-speaking Community\n"
            "{community_chat}\n\n"
            "🔔 Updates & Releases\n"
            "{updates_channel}"
        ),
        "profile_text": (
            "👤 *Your Dealory Profile*\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "🆔 *ID:* `{user_id}`\n"
            "👤 *Username:* {username}\n"
            "📅 *Registered:* {reg_date}\n"
            "💱 *Currency:* {currency}\n\n"
            "💰 *Your Balance:*\n"
            "├ *{gram_bal:.2f} GRAM*\n"
            "├ *{usdt_bal:.2f} USDT*\n"
            "└ *{ltc_bal:.4f} LTC*\n\n"
            "💸 _All payouts for completed deals are automatically credited here._\n\n"
            "📊 *Statistics:*\n"
            "├ 🛠 *Active Services:* {services_count}\n"
            "├ 🛒 *Items Purchased:* {purchases_count} pcs.\n"
            "├ 📦 *Orders Completed (Sales):* {sales_count} pcs.\n"
            "└ ⭐ *Your Rating:* New User\n\n"
            "ℹ️ _All payments are escrow-protected and processed via cryptocurrency (USDT/GRAM/LTC)._"
        ),
        "currency_menu": "💱 Choose your primary display currency:",
        "currency_changed": "✅ Currency successfully changed to {currency}!",
        "wallet_deposit": (
            "📥 *Wallet Deposit*\n\n"
            "To deposit funds, please send cryptocurrency to the admin address.\n"
            "This function is currently in testing mode."
        ),
        "wallet_withdraw": (
            "📤 *Wallet Withdrawal*\n\n"
            "To withdraw funds, please contact support.\n"
            "Withdrawals are processed within 24 hours."
        ),
        "assets_text": (
            "💰 *Your Dealory Assets*\n\n"
            "├ *{gram_bal:.2f} GRAM*\n"
            "├ *{usdt_bal:.2f} USDT*\n"
            "└ *{ltc_bal:.4f} LTC*\n\n"
            "💸 All payouts from completed deals are credited here."
        ),
        # Catalog
        "catalog_choose_cat": "🔎 Choose a service category you want to browse:",
        "catalog_empty": "📭 There are no services in this category yet.",
        "service_deleted": "✅ Service {title} successfully deleted!",
        "service_not_found": "⚠️ Service not found.",
        "service_view": (
            "🔎 Category: {category}\n\n"
            "🔹 Title: {title}\n"
            "📄 Description: {description}\n"
            "💰 Price: {price}"
        ),
        # Add Service
        "add_choose_cat": "🗂 Choose a category for your service:",
        "add_cancelled": "❌ Service creation cancelled.",
        "add_invalid_cat": "⚠️ Please choose a category using the keyboard buttons.",
        "add_choose_type": "🔄 Choose product type:",
        "add_stock_digital": "📝 *Great! Send data for auto-delivery.*\nEach item (e.g., `Login:Pass` or `Key`) must be on a **new line**:",
        "add_stock_service": "🔢 *How many items do you have in stock?* (Enter number, maximum: 99999):",
        "add_invalid_type": "⚠️ Please select an option using the keyboard buttons.",
        "add_invalid_stock_digital": "⚠️ No keys entered. Send a list of keys (each on a new line):",
        "add_invalid_stock_service": "⚠️ Enter an integer number of items (stock):",
        "add_min_order": "📦 Specify the minimum quantity for purchase per order (e.g., 1):",
        "add_invalid_min_order": "⚠️ Enter a whole number:",
        "add_min_order_range": "⚠️ Quantity must be between {min_order} and {stock} pcs.!",
        "add_min_order_exceed": "⚠️ Minimum order can't exceed stock ({stock} pcs)! Enter again:",
        "add_title": "📝 Enter service title:",
        "add_invalid_title": "⚠️ Title must be between 2 and 60 characters (currently: {length}).\nPlease enter the title again:",
        "add_description": "📄 Enter service description:",
        "add_invalid_description": "⚠️ Description must be between 10 and 1500 characters (currently: {length}).\nEnter description again:",
        "add_price": "💰 Enter the service price in *{currency}* (number):",
        "add_invalid_price": "⚠️ Please enter a valid number for the price (e.g., 500 or 10.50):",
        "add_price_range": "⚠️ Price must be between 0.01 and 1,000,000.\nEnter the price again:",
        "add_success": "✅ Service/product successfully created and added to catalog!",
        # Orders
        "order_confirm_buy_title": (
            "🛒 *Purchase Confirmation:*\n\n"
            "📦 *Item:* {title}\n"
            "💰 *Cost:* {price} {currency}\n\n"
            "Do you confirm the purchase?"
        ),
        "order_enter_quantity": (
            "🔢 *Enter quantity to purchase*\n"
            "Minimum: {min_order} pcs., stock: {stock} pcs.:"
        ),
        "order_confirm_qty_title": (
            "🛒 *Order Confirmation:*\n\n"
            "📦 *Item:* {title}\n"
            "🔢 *Quantity:* {quantity} pcs.\n"
            "💰 *Total:* {price} {currency}\n\n"
            "Do you confirm the order?"
        ),
        "order_cancelled": "❌ Purchase canceled.",
        "order_error_funds": "❌ Payment error: insufficient funds or product out of stock.",
        "order_error_stock": "❌ Error creating order: not enough stock.",
        "order_success_auto": (
            "🎉 *Order #{order_id} successfully paid!*\n\n"
            "📦 *Item:* {title}\n"
            "💰 *Charged:* {price} {currency}\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "⚡ *AUTO-DELIVERY DATA:* ⚡\n"
            f"`{{delivered_data}}`\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "ℹ️ _Click on the data to copy it. The item is also saved in «📦 Orders» menu._"
        ),
        "order_success_manual": (
            "🎉 *Order #{order_id} created successfully!*\n\n"
            "📦 *Item:* {title}\n"
            "🔢 *Quantity:* {quantity} pcs.\n"
            "💰 *Total:* {price} {currency}\n\n"
            "🔔 The seller has been notified. Open the *«📦 Orders»* or *«💬 Chats»* section to message the seller!"
        ),
        "seller_notif_auto": (
            "💸 *Instant sale notification!*\n\n"
            "A buyer purchased your auto-delivery item *\"{title}\"* (Order #{order_id}).\n"
            "💰 The amount of *{price} {currency}* has been credited to your balance."
        ),
        "seller_notif_manual": (
            "🔔 *You have a new order #{order_id}!*\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "👤 *Buyer:* {buyer_username}\n"
            "📦 *Item:* {title}\n"
            "🔢 *Quantity:* {quantity} pcs.\n"
            "💰 *Total Amount:* {price} {currency}\n\n"
            "💬 Open the *«💬 Chats»* section to complete the order and chat with the buyer!"
        ),
        "orders_menu_title": "📦 *Order Management*\n\nSelect which history you want to view:",
        "orders_buyer_title": "🛒 *Your Purchases:*\n",
        "orders_seller_title": "💰 *Your Sales:*\n",
        "orders_buyer_empty": "📭 You haven't purchased any items yet.",
        "orders_seller_empty": "📭 You haven't sold any items yet.",
        "orders_history_instruction": "Select an order below to manage or open chat:",
        "order_details_title": (
            "📦 *Order #{order_id} Details*\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "🔹 *Service:* {title}\n"
            "🔢 *Quantity:* {quantity} pcs.\n"
            "💰 *Amount:* {price} {currency}\n"
            "🚦 *Status:* {status_label}\n"
            "📅 *Order Date:* {created_at}\n"
        ),
        "order_details_delivered": "⚡ *Auto-delivery Data:* `{delivered_data}`\n",
        "order_status_new": "⏳ In Escrow / Pending",
        "order_status_completed": "🟢 Completed",
        "order_already_confirmed": "⚠️ Order already completed or doesn't exist.",
        "order_confirmed_alert": "✅ Order confirmed!",
        "order_confirmed_success_msg": "✅ You confirmed execution. Funds have been released to the seller!",
        "seller_notif_confirmed": (
            "🟢 *The buyer confirmed execution of order #{order_id}!* 🟢\n\n"
            "The amount of *{price} {currency}* has been successfully credited to your balance."
        ),
        # Chats
        "chats_empty": "📭 You don't have any active order chats yet.",
        "chats_select": "📂 *Select an order chat to communicate:* ",
        "chat_entered": (
            "💬 *Entered chat for Order #{order_id}*\n"
            "￣￣￣￣￣￣￣￣￣￣￣￣￣￣\n"
            "All your messages will be forwarded to the other party.\n"
            "To exit, click the button below or choose a menu option."
        ),
        "chat_notif_entered": "🔔 The other party ({role}) entered the chat for order #{order_id}.",
        "chat_role_buyer": "Buyer",
        "chat_role_seller": "Seller",
        "chat_exited": "🚪 You exited the chat.",
        "chat_deliver_error": "⚠️ Failed to deliver message. The user might have blocked the bot."
    }
}
