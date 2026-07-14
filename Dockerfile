FROM python:3.10-slim

# تثبيت أداة FFmpeg وتحديث حزم النظام
RUN apt-get update && apt-get install -y ffmpeg && apt-get clean

WORKDIR /app
COPY . /app

# تثبيت مكتبات البايثون
RUN pip install --no-cache-dir -r requirements.txt

# تشغيل البوت
CMD ["python", "main.py"]
