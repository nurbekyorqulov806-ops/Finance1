FINANCE — shaxsiy kirim-chiqim daftari
========================================

Bu loyiha Python (Django) tilida yozilgan. Frontend Django shablonlari,
CSS va oddiy HTML orqali ishlaydi — alohida o'rnatiladigan narsa yo'q.

1-QADAM: Python borligini tekshiring
-------------------------------------
Kompyuteringizda Python 3.10 yoki undan yuqori versiya o'rnatilgan bo'lishi kerak.
Tekshirish uchun terminal/cmd oching va yozing:

    python --version

(agar ishlamasa, "python3 --version" deb ham urinib ko'ring)

Agar Python umuman o'rnatilmagan bo'lsa, python.org saytidan yuklab oling.


2-QADAM: Papkani oching
-------------------------
Terminalda shu "financeproject" papkasi ichiga kiring:

    cd financeproject


3-QADAM: Virtual muhit yaratish (tavsiya etiladi)
----------------------------------------------------
    python -m venv venv

Keyin uni yoqing:
  Windows:   venv\Scripts\activate
  Mac/Linux: source venv/bin/activate


4-QADAM: Kerakli kutubxonalarni o'rnatish
--------------------------------------------
    pip install -r requirements.txt


5-QADAM: Ma'lumotlar bazasini tayyorlash
-------------------------------------------
    python manage.py migrate

Bu buyruq sayt ishlashi uchun kerakli jadvallarni (foydalanuvchilar,
daromadlar, xarajatlar) yaratadi. Ma'lumotlar oddiy "db.sqlite3" faylida
saqlanadi — bu faylni yo'qotmang, chunki barcha kiritgan ma'lumotlaringiz
o'sha yerda turadi.


6-QADAM: Saytni ishga tushirish
----------------------------------
    python manage.py runserver

Terminalda shunga o'xshash yozuv chiqadi:

    Starting development server at http://127.0.0.1:8000/

Brauzeringizda (Chrome, Edge va h.k.) shu manzilni oching:

    http://127.0.0.1:8000/kirish/

Endi ismingiz, parolingiz va oyni kiritib saytdan foydalanishingiz mumkin.
Birinchi marta kirganingizda tizim sizni avtomatik ro'yxatdan o'tkazadi —
alohida "ro'yxatdan o'tish" sahifasi kerak emas. Keyingi safar xuddi shu
ism va parolni kiritsangiz, avvalgi ma'lumotlaringiz saqlanib qolgan holda
tizimga kirasiz.

Saytni to'xtatish uchun terminalda CTRL+C bosing.
Keyingi safar ishlatish uchun faqat 6-qadamni (runserver) qayta bajarsangiz kifoya.


QOSHIMCHA: Admin panel (ixtiyoriy)
-------------------------------------
Agar barcha foydalanuvchilar va ma'lumotlarni jadval ko'rinishida ko'rmoqchi
bo'lsangiz, quyidagini bajaring:

    python manage.py createsuperuser

so'rangan ma'lumotlarni kiriting, so'ng http://127.0.0.1:8000/admin/ manzilini oching.


SAYT QANDAY ISHLAYDI
-----------------------
- Kirish sahifasida ism, parol va oy tanlanadi.
- Bosh sahifada "Daromadlar" (yashil) va "Xarajatlar" (qizil) bo'limlariga
  o'tish mumkin.
- Har bir bo'limda "+" belgisi orqali yangi yozuv qo'shiladi.
- Kamida bitta daromad va xarajat kiritilgach, bosh sahifada "Qoldiq" bo'limi
  paydo bo'ladi — u daromad va xarajat orasidagi farqni avtomatik hisoblaydi.
- Har bir oy uchun ma'lumotlar alohida saqlanadi. Boshqa oyga o'tish uchun
  Daromadlar/Xarajatlar/Qoldiq sahifalarining yuqori o'ng burchagidagi
  "☰" belgisini bosing.


SERVERGA BEPUL QO'YISH — RENDER.COM ORQALI
=============================================

1-QADAM: Loyihani GitHub'ga yuklash
--------------------------------------
GitHub akkauntingiz bo'lishi kerak (github.com'da bepul ochiladi).

  1) github.com'da "New repository" tugmasini bosing, nomini masalan
     "finance" deb qo'ying, "Create repository" bosing.
  2) financeproject papkasi ichida terminal oching va yozing:

     git init
     git add .
     git commit -m "birinchi yuklash"
     git branch -M main
     git remote add origin https://github.com/SIZNING-USERNAME/finance.git
     git push -u origin main

     (Git o'rnatilmagan bo'lsa, git-scm.com dan yuklab oling)


2-QADAM: Render'da akkaunt oching
-------------------------------------
render.com saytiga kiring, "Get Started" tugmasi orqali GitHub akkauntingiz
bilan ro'yxatdan o'ting.


3-QADAM: Yangi Web Service yarating
---------------------------------------
  1) Dashboard'da "New +" → "Web Service" tugmasini bosing.
  2) GitHub repozitoriyangizni ("finance") tanlang va "Connect" bosing.
  3) Quyidagilarni kiriting:
        Name:              finance (yoki xohlagan nom)
        Region:             eng yaqin joyni tanlang
        Branch:             main
        Runtime:            Python 3
        Build Command:      pip install -r requirements.txt
        Start Command:      python manage.py migrate --noinput && gunicorn financeproject.wsgi --bind 0.0.0.0:$PORT
        Instance Type:      Free
  4) "Advanced" bo'limini oching, "Add Environment Variable" orqali
     quyidagilarni qo'shing:
        DEBUG          = False
        SECRET_KEY     = (o'zingiz xohlagan uzun tasodifiy matn)
        ALLOWED_HOSTS  = .onrender.com
  5) "Create Web Service" tugmasini bosing.

Render avtomatik ravishda kodni oladi, kutubxonalarni o'rnatadi va saytni
ishga tushiradi. Bir necha daqiqadan so'ng yuqorida sizga tayinlangan manzil
chiqadi, masalan: https://finance-xxxx.onrender.com — o'sha manzilga
/kirish/ qo'shib oching: https://finance-xxxx.onrender.com/kirish/


MUHIM ESLATMA
----------------
Render'ning bepul rejasida ma'lumotlar bazasi fayli (db.sqlite3) doimiy
saqlanmasligi mumkin — sayt qayta ishga tushganda (masalan yangi kod
yuklanganda yoki uzoq vaqt foydalanilmay qolganda) ma'lumotlar o'chib
ketishi mumkin. Agar ma'lumotlar doimiy saqlanishi juda muhim bo'lsa,
keyinroq Render'ning bepul PostgreSQL bazasini ulash kerak bo'ladi —
kerak bo'lsa, shuni ham sozlab beraman.

Keyingi safar kodni yangilamoqchi bo'lsangiz, shunchaki:
    git add .
    git commit -m "yangilash"
    git push
Render o'zi avtomatik qayta joylaydi.

