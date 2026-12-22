from datetime import date
from django.shortcuts import render

def index(request):
    # عدّل تاريخ الميلاد والبريد الإلكتروني إذا رغبت.
    context = {
        "first_name": "أسيل أشرف",
        "last_name": "الأشقر",
        "student_id": 220230610,
        "address": "الصفطاوي، غزة، فلسطين",
        "email": "aseelalashqar173@gmail.com",
        "phone": "0593278558",
        "birth_date": date(2006, 2, 15),  # 15/02/2006
    }
    return render(request, "pages/index.html", context)
