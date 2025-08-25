


import requests
import time
import os
import json

# ----- تنظیمات -----
BOT_TOKEN = "8343499513:AAGJcDz-ZuTWopzM1KCe8DEUHElmvdE3GGE"
CHAT_ID = 120542583

# قیمت‌های هدف
TARGET_PRICES = [3360, 3365, 3370]

# کلید API از goldapi.io
API_KEY = "goldapi-5a0u74smer028eq-io"
API_URL = "https://www.goldapi.io/api/XAU/USD"

headers = {"x-access-token": API_KEY, "Content-Type": "application/json"}

# فایل برای ذخیره قیمت‌های هشدار داده شده
CHECKED_FILE = "checked_prices.json"

# بارگذاری قیمت‌های قبلی
if os.path.exists(CHECKED_FILE):
    with open(CHECKED_FILE, "r") as f:
        checked = set(json.load(f))
else:
    checked = set()

# ----- توابع -----
def get_gold_price():
    try:
        r = requests.get(API_URL, headers=headers).json()
        return r["price"]
    except Exception as e:
        print("خطا در گرفتن قیمت:", e)
        return None

def send_telegram_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    r = requests.post(url, data={"chat_id": CHAT_ID, "text": text})
    print("وضعیت ارسال:", r.status_code, r.text)

def save_checked():
    with open(CHECKED_FILE, "w") as f:
        json.dump(list(checked), f)

# ----- تست یکباره قیمت -----
price = get_gold_price()
if price:
    print("قیمت فعلی:", price)
    for target in TARGET_PRICES:
        if price >= target and str(target) not in checked:
            send_telegram_message(f"⚡ قیمت طلا به {target} رسید! (الان {price})")
            checked.add(str(target))
    save_checked()
else:
    print("خطا در گرفتن قیمت")
