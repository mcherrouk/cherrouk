import os
from dotenv import load_dotenv
load_dotenv()
SHOP_URL = os.getenv("SHOP_URL")
CLIENT_ID = os.getenv("SHOPIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SHOPIFY_CLIENT_SECRET")
SHEET_ID = os.getenv("GOOGLE_SHEET_ID")
SERVICE_FILE = os.getenv("SERVICE_ACCOUNT_FILE")
SLACK_TOKEN = os.getenv("SLACK_TOKEN")
