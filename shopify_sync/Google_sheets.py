import gspread
from google.oauth2.service_account import Credentials
from config import SHEET_ID, SERVICE_FILE
def send_to_sheet(data):
    scopes=[
"https://www.googleapis.com/auth/spreadsheets"
]
    creds = Credentials.from_service_account_file(
    SERVICE_FILE,
    scopes=scopes
)
    client = gspread.authorize(creds)
    sheet = client.open_by_key(SHEET_ID)
    page = sheet.sheet1
    page.append_row(
[
data["CA"],
data["Commandes"],
data["Panier moyen"]
]
)
    