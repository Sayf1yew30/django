import os 
import requests
from dotenv import load_dotenv
import mimetypes

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def telegramga_yuborish(matn, rasm=None):
    host = "api.telegram.org"
    malumot = {
        "chat_id": CHAT_ID,
        "parse_mode": "HTML"
    }

    try:
        if rasm:
            rasm.open("rb")
            malumot["caption"] = matn
            manzil = f"https://{host}/bot{BOT_TOKEN}/sendPhoto"
            fayl_nomi = os.path.basename(rasm.name)
            mime_turi = mimetypes.guess_type(fayl_nomi)[0] or "application/octet-stream"
            javob = requests.post(
                manzil,
                data=malumot,
                files={"photo": (fayl_nomi, rasm, mime_turi)},
                timeout=10,
            )
            rasm.close()
        else:
            malumot["text"] = matn
            manzil = f"https://{host}/bot{BOT_TOKEN}/sendMessage"
            javob = requests.post(manzil, data=malumot, timeout=5)

        print("Telegram javobi:", javob.text)
        return javob.ok
    except Exception as xato:
        print("Telegram xatosi:", xato)
        if rasm:
            rasm.close()
        return False