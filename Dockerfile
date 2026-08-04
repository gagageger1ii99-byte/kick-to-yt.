FROM python:3.10-slim

# تثبيت حزمة ffmpeg ونظام التشغيل الأساسي
RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*

# تثبيت مكتبات بايثون المطلوبة
RUN pip install --no-cache-dir curl-cffi

# نسخ ملف السكربت داخل الحاوية
COPY main.py .

# تشغيل السكربت تلقائياً
CMD ["python", "main.py"]
