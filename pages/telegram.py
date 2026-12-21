import os 
import requests
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = "9111317983:AAEV2-7LR2CrzYUqMn5lZdVRgWOAu3-Alys"
CHAT_ID = "7605621510"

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