import requests

def send_telegram_message(message, priority="M"):
    # 1. إعداد البيانات الأساسية
    token = "8435524859:AAE6dzL8UHMe-jbulytO2UoxpLDjxeJRCiQ"
    chat_id = "688037981"
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    
    # 2. تنسيق الرسالة بناءً على الأولوية
    icons = {
        "H": "🔴 <b>عاجل جداً</b>",
        "M": "🟡 <b>مهمة متوسطة</b>",
        "L": "🟢 <b>مهمة عادية</b>"
    }
    prefix = icons.get(priority, "⚪")
    
    # بناء نص الرسالة النهائي
    formatted_msg = f"{prefix}\n\n{message}\n\n📌 <i>تم الإرسال من نظام TechFlow</i>"

    payload = {
        "chat_id": chat_id,
        "text": formatted_msg,
        "parse_mode": "HTML"
    }

    # 3. محاولة الإرسال
    try:
        response = requests.post(url, data=payload)
        # هذا السطر مهم جداً لمراقبة النتيجة في الـ Terminal أثناء المعرض
        print(f"Telegram Response: {response.json()}") 
    except Exception as e:
        print(f"Error sending Telegram message: {e}")