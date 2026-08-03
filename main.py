import os
import time
import threading

# ------------ الإعدادات والمتغيرات ------------

# قناة SXB - بث مباشر إلى يوتيوب
KICK_SXB = "saad"
YOUTUBE_KEY_SXB = "7swd-bmce-ym7w-5e2m-499u"
URL_YT_SXB = f"rtmp://a.rtmp.youtube.com/live2/{YOUTUBE_KEY_SXB}"

# ------------ دالة التمرير للبث ------------
def stream_worker(kick_channel, target_url, thread_name):
    print(f"[*] {thread_name} Started monitoring: {kick_channel}")
    while True:
        try:
            # استخراج رابط البث من Kick
            stream = os.popen(f'yt-dlp -g "https://kick.com/{kick_channel}"').read().strip()
            
            if "http" in stream:
                print(f"[+] [{kick_channel}] LIVE! Transmitting to YouTube...")
                # أمر ffmpeg مع إعدادات إعادة الاتصال التلقائي للثبات
                cmd = (
                    f'ffmpeg -reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5 '
                    f'-i "{stream}" -c:v copy -c:a aac -b:a 128k -ar 44100 '
                    f'-f flv "{target_url}"'
                )
                os.system(cmd)
                print(f"[-] [{kick_channel}] Stream ended or disconnected. Re-checking in 10s...")
            else:
                # القناة أوفلاين، انتظر قبل الفحص القادم
                time.sleep(15)
        except Exception as e:
            print(f"[!] Error in {kick_channel}: {e}")
            time.sleep(15)

# ------------ تشغيل البث بالخلفية ------------
t_sxb = threading.Thread(target=stream_worker, args=(KICK_SXB, URL_YT_SXB, "Thread [SXB -> YouTube]"))
t_sxb.start()
