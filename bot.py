import requests
import time
import schedule

TOKEN = "8776652563:AAGPbplShumqMMRY4JquBq6xWgQ1Juelz-c"
CHAT_ID = "5831518456"

signals = [
    {"pair": "BTC/USDT", "signal": "BUY", "entry": "61,240", "sl": "59,800", "tp": "64,500", "conf": 92},
    {"pair": "EUR/USD", "signal": "SELL", "entry": "1.0821", "sl": "1.0860", "tp": "1.0750", "conf": 85},
    {"pair": "ETH/USDT", "signal": "BUY", "entry": "2,890", "sl": "2,750", "tp": "3,100", "conf": 78},
    {"pair": "GBP/USD", "signal": "SELL", "entry": "1.2645", "sl": "1.2700", "tp": "1.2540", "conf": 71},
    {"pair": "SOL/USDT", "signal": "BUY", "entry": "148.20", "sl": "138.00", "tp": "165.00", "conf": 88},
]

def send_signal(s):
    emoji = "🟢" if s["signal"] == "BUY" else "🔴"
    msg = f"""
{emoji} *{s['pair']} - {s['signal']}*

Entry: {s['entry']}
Stop Loss: {s['sl']}
Take Profit: {s['tp']}
Itgel: {s['conf']}%

{time.strftime('%H:%M:%S')}
    """
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, json={
        "chat_id": CHAT_ID,
        "text": msg
    })

def job():
    for s in signals:
        send_signal(s)
        time.sleep(3)

schedule.every(30).minutes.do(job)
job()

while True:
    schedule.run_pending()
    time.sleep(1)
