import requests
import time

# Binance API
url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"

# Telegram Bot Details
BOT_TOKEN = "8873261142:AAFO39EHzsnLEqMn5dwwB1IOdhZPX3brTSo"
CHAT_ID = "8683394728"

last_price = 0

# Telegram Message Function
def send_telegram(msg):

    telegram_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    data = {
        "chat_id": CHAT_ID,
        "text": msg
    }

    requests.post(telegram_url, data=data)

# Main Loop
while True:

    response = requests.get(url)

    data = response.json()

    price = float(data['price'])

    print("BTC Price:", price)

    # BUY SIGNAL
    if price > 70000 and last_price <= 70000:

        message = f"🚀 BUY SIGNAL\nBTC crossed 70000\nCurrent Price: {price}"

        send_telegram(message)

    # SELL SIGNAL
    elif price < 68000 and last_price >= 68000:

        message = f"🔻 SELL SIGNAL\nBTC dropped below 68000\nCurrent Price: {price}"

        send_telegram(message)

    last_price = price

    time.sleep(10)