FROM python:3.10-slim

# تثبيت ffmpeg والأدوات المطلوبة
RUN apt-get update && apt-get install -y ffmpeg curl && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir yt-dlp

WORKDIR /app
COPY main.py .

CMD ["python", "-u", "main.py"]

