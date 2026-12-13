import os
import cloudscraper
import requests

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
MOVIE_NAME = "doomsday"
TARGET_URL = "https://ticket.cineplexbd.com"

def send_alert(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=payload, timeout=10)

scraper = cloudscraper.create_scraper(browser={'browser': 'chrome', 'platform': 'windows', 'desktop': True})

try:
    response = scraper.get(TARGET_URL, timeout=15)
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
