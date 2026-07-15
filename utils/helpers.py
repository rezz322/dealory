from api_client.backend import backend_api

async def get_user_lang(user_id: int) -> str:
    user = await backend_api.get_user(user_id)
    if user and user.get("language"):
        return user["language"]
    return "en"

async def get_user_curr(user_id: int) -> str:
    user = await backend_api.get_user(user_id)
    if user and user.get("currency"):
        return user["currency"]
    return "USDT"

async def get_converted_price_string(price: float, author_currency: str, buyer_currency: str) -> str:
    if author_currency != buyer_currency:
        rate = await backend_api.get_rate(author_currency, buyer_currency)
        converted_price = price * rate
        return f"{converted_price:.2f} {buyer_currency} *(~ {price} {author_currency})*"
    return f"{price:.2f} {buyer_currency}"
