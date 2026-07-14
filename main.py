import os
import yt_dlp
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ضع هنا توكن البوت الخاص بك الذي حصلت عليه من BotFather
TOKEN = "8939078098:AAHgASna0RIxbJL9yehOEGvm-MVsMJQ3caM"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # رسالة الترحيب الخاصة بـ (أسية بوت) مع الإيموجيات المميزة التي استخرجتها
    welcome_message = (
        "<b>- أهلاً بك في أسية بوت 🌸</b>\n"
        "- يمكنك التنزيل من هذه التطبيقات:\n"
        "<tg-emoji id='6165797592065120178'>🎵</tg-emoji> "
        "<tg-emoji id='6165564620154085571'>📸</tg-emoji> "
        "<tg-emoji id='6163489871777241666'>👻</tg-emoji> "
        "<tg-emoji id='6165664843215934572'>✖️</tg-emoji> "
        "<tg-emoji id='6165769112136979691'>▶️</tg-emoji> "
        "<tg-emoji id='6165477118785361400'>🟢</tg-emoji>\n\n"
        "إضغط /start وارسل رابط المنشور.\n"
        "لا تنسى مشاركة البوت مع اصدقائك.\n"
        "خدمتكم واجبنا <tg-emoji id='6231080059877201050'>💖</tg-emoji> ."
    )
    
    await update.message.reply_text(
        text=welcome_message,
        parse_mode="HTML"
    )

async def download_media(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    chat_id = update.message.chat_id
    
    if not url.startswith("http"):
        await update.message.reply_text("من فضلك أرسل رابطاً صالحاً. ⚠️")
        return

    status_message = await update.message.reply_text("جاري معالجة الرابط وتحميل الملف، يرجى الانتظار... ⏳")

    # إعدادات yt-dlp لاستخراج الصوت بصيغة mp3 وتحويله عبر FFmpeg
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{chat_id}.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': True
    }

    try:
        # تحميل ومعالجة الصوت
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        file_path = f"{chat_id}.mp3"
        
        # إرسال الملف الصوتي للمستخدم
        with open(file_path, 'rb') as audio:
            await update.message.reply_audio(audio=audio, title="الصوت المحمل بواسطة أسية")
            
        # حذف الملف بعد الإرسال لتوفير مساحة السيرفر
        os.remove(file_path)
        await status_message.delete()

    except Exception as e:
        await update.message.reply_text(f"حدث خطأ أثناء المعالجة: {str(e)}")
        if os.path.exists(f"{chat_id}.mp3"):
            os.remove(f"{chat_id}.mp3")

def main():
    # بناء البوت وتشغيله
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_media))
    
    print("أسية بوت يعمل الآن بنجاح...")
    app.run_polling()

if __name__ == '__main__':
    main()
