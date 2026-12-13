import os
import requests

BOT_TOKEN = os.environ["9100279161:AAHBn125PakH1RbJufKhZPQfENETvR0cevU"]
CHAT_ID = os.environ["8826200383"]
MOVIE_NAME = "doomsday"
TARGET_URL = "https://ticket.cineplexbd.com"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9"
}

def send_alert(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=payload, timeout=10)

try:
    response = requests.get(TARGET_URL, headers=HEADERS, timeout=15)
    if response.status_code == 200:
        if MOVIE_NAME.lower() in response.text.lower():
            send_alert(f"টিকেট চলে আসছে!\nমুভি: Avengers: Doomsday\nলিংক: {TARGET_URL}")
            print("Alert sent!")
        else:
            print("Ekhono asheni.")
    else:
        print(f"Status code: {response.status_code}")
except Exception as e:
    print(f"Error: {e}")
