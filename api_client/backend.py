import aiohttp
from core.config import config

class BackendAPI:
    def __init__(self):
        self.base_url = config.backend_api_url

    async def _request(self, method: str, path: str, **kwargs):
        async with aiohttp.ClientSession() as session:
            async with session.request(method, f"{self.base_url}{path}", **kwargs) as response:
                if response.status in [200, 201]:
                    try:
                        return await response.json()
                    except Exception:
                        return None
                return None

    async def get_user(self, user_id: int):
        return await self._request("GET", f"/users/{user_id}")

    async def save_user(self, user_id: int, username: str, language: str):
        payload = {"id": user_id, "username": username, "language": language}
        return await self._request("POST", "/users", json=payload)

    async def update_currency(self, user_id: int, currency: str):
        payload = {"currency": currency}
        return await self._request("POST", f"/users/{user_id}/currency", json=payload)

    async def update_language(self, user_id: int, language: str):
        payload = {"language": language}
        return await self._request("POST", f"/users/{user_id}/language", json=payload)

    async def get_balance(self, user_id: int):
        return await self._request("GET", f"/balances/{user_id}")

    async def update_balance(self, user_id: int, usdt: float, gram: float, ltc: float):
        payload = {"usdt": usdt, "gram": gram, "ltc": ltc}
        return await self._request("POST", f"/balances/{user_id}/update", json=payload)

    async def get_services(self, category: str = None):
        params = {}
        if category:
            params["category"] = category
        res = await self._request("GET", "/services", params=params)
        return res if res is not None else []

    async def get_service(self, service_id: int):
        return await self._request("GET", f"/services/{service_id}")

    async def create_service(self, data: dict):
        return await self._request("POST", "/services", json=data)

    async def delete_service(self, service_id: int):
        return await self._request("DELETE", f"/services/{service_id}")

    async def get_orders_by_buyer(self, buyer_id: int):
        res = await self._request("GET", f"/orders/buyer/{buyer_id}")
        return res if res is not None else []

    async def get_orders_by_seller(self, seller_id: int):
        res = await self._request("GET", f"/orders/seller/{seller_id}")
        return res if res is not None else []

    async def get_order(self, order_id: int):
        return await self._request("GET", f"/orders/{order_id}")

    async def create_manual_order(self, buyer_id: int, service_id: int, quantity: int):
        payload = {"buyerId": buyer_id, "serviceId": service_id, "quantity": quantity}
        return await self._request("POST", "/orders/manual", json=payload)

    async def buy_auto_delivery(self, buyer_id: int, service_id: int, buyer_currency: str, rate: float):
        payload = {
            "buyerId": buyer_id,
            "serviceId": service_id,
            "buyerCurrency": buyer_currency,
            "rate": rate
        }
        return await self._request("POST", "/orders/auto", json=payload)

    async def confirm_order(self, order_id: int):
        return await self._request("POST", f"/orders/{order_id}/confirm")

    async def get_active_chat(self, user_id: int):
        return await self._request("GET", f"/chats/active/{user_id}")

    async def set_active_chat(self, user_id: int, active_order_id: int):
        payload = {"userId": user_id, "activeOrderId": active_order_id}
        return await self._request("POST", "/chats/active", json=payload)

    async def close_active_chat(self, user_id: int):
        return await self._request("DELETE", f"/chats/active/{user_id}")

    async def get_rates(self):
        res = await self._request("GET", "/crypto/rates")
        return res if res is not None else {}

    async def get_rate(self, from_cur: str, to_cur: str):
        res = await self._request("GET", "/crypto/rate", params={"from": from_cur, "to": to_cur})
        if res and isinstance(res, dict):
            return res.get("rate", 1.0)
        return 1.0

backend_api = BackendAPI()
