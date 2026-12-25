OMAD SHOU — Telegram Mini App boshlang‘ich loyiha

TARKIBI
- bot.py: /start buyrug‘i va Mini App tugmasi.
- webapp/index.html: mobil interfeys, baraban animatsiyasi va pastki menyu.
- .env.example: bot tokeni va HTTPS Mini App manzili.

MUHIM
Bu hozircha dizayn/prototip. Balans va spinlar brauzerda namoyish uchun ishlaydi;
haqiqiy foydalanuvchi hisobi, referalni serverda tekshirish, kanal join-request
holatini qayd etish va admin panel hali backendga ulanmagan.
Mukofotlar pulga almashtirilmaydigan demo bonuslardir. Soxta balans yoki
foydalanuvchi tomonidan o‘zgartiriladigan mukofotlarni haqiqiy to‘lov sifatida
ishlatmang.

ISHGA TUSHIRISH
1. Python 3.11+ o‘rnating.
2. pip install -r requirements.txt
3. .env.example faylidan .env yarating va BOT_TOKEN kiriting.
4. webapp papkasini HTTPS hostingga joylang.
5. .env ichidagi WEBAPP_URL ni webapp manziliga almashtiring.
6. python bot.py

Telegram Mini App ishlashi uchun HTTPS manzil va BotFather sozlamalari kerak.
