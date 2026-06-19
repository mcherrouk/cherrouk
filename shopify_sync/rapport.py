from slack_sdk import WebClient
from config import SLACK_TOKEN
client = WebClient(
token=SLACK_TOKEN
)
def send_message(text):
    client.chat_postMessage( channel="#rapport", text=text )