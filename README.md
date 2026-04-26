# TechFlow | Task Automation & Notification System 🚀

نظام متكامل لإدارة المهام التقنية وأتمتة الإشعارات باستخدام **Django** و **Telegram API**. تم تصميم هذا النظام لربط سير العمل البرمجي بالتنبيهات الفورية لضمان سرعة الاستجابة.

## ✨ المميزات (Features)
- **Dashboard عصرية:** واجهة مستخدم مظلمة (Dark Mode) متجاوبة بالكامل باستخدام Bootstrap 5.
- **إشعارات فورية (Real-time Notifications):** إرسال رسالة آلية لتليجرام بمجرد إضافة مهمة جديدة عبر Django Signals.
- **بوت تفاعلي (Interactive Bot):** أزرار مدمجة داخل رسالة تليجرام تسمح بـ (إكمال/حذف) المهمة مباشرة من الهاتف.
- **تقارير ذكية (Smart Reporting):** إمكانية طلب تقرير شامل بجميع المهام المعلقة بضغطة زر واحدة.
- **نظام أولويات (Priority System):** تصنيف المهام (عالية، متوسطة، منخفضة) مع تمييز بصري بالألوان (🔴, 🟡, 🟢).

## 🛠 التكنولوجيا المستخدمة (Tech Stack)
- **Back-end:** Python 3.14, Django
- **Front-end:** HTML5, CSS3, Bootstrap 5 (RTL Support)
- **Automation:** Telegram Bot API, Django Signals
- **Networking:** Requests library, ngrok (for public tunneling during exhibition)

## 📂 هيكلية المشروع (Project Structure)
```text
tech-automator/
├── core/              # إعدادات المشروع الأساسية
├── tasks/             # تطبيق إدارة المهام (Views, Models, Signals)
│   ├── templates/     # واجهات المستخدم HTML
│   ├── utils.py       # منطق الربط مع Telegram API
│   └── signals.py     # أتمتة الإشعارات
├── manage.py
└── requirements.txt