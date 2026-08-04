import os
import time

# ------------ الإعدادات ------------
KICK_CHANNEL = "xEiD"
YOUTUBE_KEY = "7swd-bmce-ym7w-5e2m-499u"
URL_YT = f"rtmp://a.rtmp.youtube.com/live2/{YOUTUBE_KEY}"

# ------------ دالة التشغيل المستمر 24/7 ------------
def start_monitor():
    print(f"[*] Monitoring started for Kick channel: {KICK_CHANNEL}")
    while True:
        try:
            # استخراج رابط البث من Kick
            stream = os.popen(f'yt-dlp -g "https://kick.com/{KICK_CHANNEL}"').read().strip()
            
            if "http" in stream:
                print(f"[+] [{KICK_CHANNEL}] LIVE! Streaming to YouTube...")
                # أمر FFmpeg لإرسال البث مع إعادة الاتصال التلقائي عند أي انقطاع
                cmd = (
                    f'ffmpeg -reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5 '
                    f'-i "{stream}" -c:v copy -c:a aac -b:a 128k -ar 44100 '
                    f'-f flv "{URL_YT}"'
                )
                os.system(cmd)
                print(f"[-] Stream disconnected. Re-checking in 10s...")
            else:
                # القناة أوفلاين، الانتظار 15 ثانية قبل الفحص التالي
                time.sleep(15)
        except Exception as e:
            print(f"[!] Error: {e}")
            time.sleep(15)

if __name__ == "__main__":
    start_monitor()
