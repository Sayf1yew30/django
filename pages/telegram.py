import os 
import requests
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def telegramga_yuborish(matn):
    host = "api.telegram.org"
    manzil = f"https://{host}/bot{BOT_TOKEN}/sendMessage"
    malumot = {
        "chat_id": CHAT_ID,
        "text": matn,
        "parse_mode": "HTML"
    }
    try:
        javob = requests.post(manzil, data=malumot, timeout=5)
        print("Telegram javobi:", javob.text)
    except Exception as xato:
        print("Telegram xatosi:", xato)