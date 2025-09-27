import requests
import json

# =======================================================
# تنظیمات اصلی API (باید توسط کاربر پر شوند)
# =======================================================

API_BASE_URL = "https://linkpey.com/api/public" # مسیر پایه API
YOUR_API_TOKEN = "ENTER_YOUR_API_TOKEN" # توکن اختصاصی پلن طلایی شما
headers = {"API-Token": YOUR_API_TOKEN}

# متغیری برای نگهداری شناسه آخرین پیام دریافتی برای جلوگیری از تکرار
last_update_id = 0 

def get_updates():
    """دریافت لیست به‌روزرسانی‌های جدید (پیام‌های دریافتی)"""
    global last_update_id
    url = f"{API_BASE_URL}/get_updates"
    # پارامترهای درخواست

    params = {
        'platform': 'all', # میتونید همه پلتفرم ها رو بگیرید و میتونید پلتفرم خاص تون رو مشخص کنید
        'offset': last_update_id, # دریافت پیام‌های جدیدتر از آخرین پیام
        'limit': 5 # فقط 5 پیام آخر را دریافت کن
    }

    try:
        
        print(url, params, headers)
        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status() # بررسی خطاها (مانند 4xx یا 5xx)
        data = response.json()
        print(data)
        if data.get('results'):
            updates = data['results']
            print("--- پیام‌های جدید دریافتی ---")
            # نمایش پیام‌ها
            for update in updates:
                print(f"Update ID: {update['id']}")
                print(f"پلتفرم: {update['platform']}")
                print(f"شناسه چت مشتری: {update['chat_id']}")
                print(f"نام مشتری: {update.get('peer_name', 'ناشناس')}")
                print(f"نام کاربری مشتری: {update.get('peer_username', 'ناشناس')}")
                print(f"متن پیام: {update['message']}")
                print("-" * 20)
            return updates
        elif not data.get('count'):
            print("پیام جدیدی وجود ندارد.")
            return []
        else:
            print(f"خطا در دریافت پیام‌ها: {data.get('error_message', 'خطای نامشخص')}")
            return []
    except requests.exceptions.RequestException as e:
        print(f"خطای ارتباط با API: {e}")
        return []


def send_message(chat_id, platform, message_text):
    """ارسال پاسخ به یک مشتری خاص"""
    url = f"{API_BASE_URL}/send_message"
    
    # داده‌های POST
    payload = { 
        'chat_id': chat_id,
        'platform': platform,
        'message': message_text
    }
    
    try:
        # متد send_message معمولاً از POST استفاده می‌کند
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        
        if data.get('success'):
            print(f"✅ پاسخ با موفقیت از طریق {platform} به مشتری ارسال شد.")
            return True
        else:
            print(f"❌ خطا در ارسال پیام: {data.get('error_message', 'خطای نامشخص')}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"خطای ارتباط با API: {e}")
        return False


# =======================================================
# سناریوی عملیاتی: دریافت پیام و پاسخ خودکار به اولین پیام
# =======================================================

if __name__ == "__main__":
    
    print("شروع مدیریت پیام‌ها...")
    
    # ۱. مرحله دریافت پیام‌ها
    recent_updates = get_updates()
    
    if recent_updates:
        # ۲. مرحله پاسخ به اولین پیام دریافتی
        first_message = recent_updates[0]
        
        reply_chat_id = first_message['chat_id']
        reply_platform = first_message['platform']
        
        # تعیین متن پاسخ
        reply_text = "سلام! پیام شما در سیستم یکپارچه لینک‌پی دریافت شد. در اسرع وقت پاسخ شما را ارسال خواهیم کرد. متشکریم!"
        
        print("\n--- مرحله پاسخگویی ---")
        send_message(
            chat_id=reply_chat_id, 
            platform=reply_platform, 
            message_text=reply_text
        )
    
    print("\nعملیات مدیریت پیام‌ها پایان یافت.")
