# Django Personal Pages

## تشغيل المشروع

1. أنشئ بيئة افتراضية:
   ```bash
   python -m venv .venv
   ```
2. فعّل البيئة الافتراضية، ثم ثبّت المتطلبات:
   ```bash
   pip install -r requirements.txt
   ```
3. نفّذ:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
4. افتح `http://127.0.0.1:8000/`.

## بيانات الطالبة

البيانات الحالية في `pages/views.py` مبنية على البيانات التي سبق استخدامها:
- الاسم: أسيل أشرف الأشقر
- الرقم الجامعي: 220230610
- العنوان: الصفطاوي، غزة، فلسطين

تم إدخال البريد الإلكتروني ورقم الجوال وتاريخ الميلاد في قاموس `context` داخل `pages/views.py`. يمكنك تعديلها إذا لزم الأمر.

## GitHub

أنشئ مستودعاً جديداً على GitHub، ثم نفّذ من مجلد المشروع:
```bash
git init
git add .
git commit -m "Create Django personal pages project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/project.git
git push -u origin main
```
استبدل `YOUR-USERNAME` باسم حسابك، ثم أرسل رابط المستودع الفعلي.
