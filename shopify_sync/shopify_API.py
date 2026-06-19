import requests
from config import SHOP_URL, CLIENT_ID, CLIENT_SECRET
def get_orders():
    url = f"https://{SHOP_URL}/admin/api/2025-01/orders.json"
    headers = {
        "X-Shopify-Access-Token": CLIENT_SECRET
        }
    response = requests.get(
        url,
        headers=headers)
    data = response.json()
    return data["orders"]

    