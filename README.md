# منزّل الوسائط الشامل (النسخة المحدثة)

## التشغيل على استضافة Abasthan المجانية (بدون بطاقة)
1. ارفع الملفات (`index.html`, `server.py`, `requirements.txt`) إلى GitHub.
2. اربط المستودع في Abasthan واستخدم أمر التشغيل:
   `gunicorn server:app --bind 0.0.0.0:$PORT`

## التشغيل على الهاتف عبر Termux
```bash
pip install -r requirements.txt
python server.py
```
ثم افتح `http://127.0.0.1:5000`.
