import requests

BOT_TOKEN = "9111317983:AAEV2-7LR2CrzYUqMn5lZdVRgWOAu3-Alys"
CHAT_ID = "7605621510"

def telegramga_yuborish(matn):
    manzil = "https:// + api.telegram.org + /bot + BOT_TOKEN + /sendMessage"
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