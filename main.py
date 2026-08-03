import os
import time
import threading

# ------------ الإعدادات والمتغيرات ------------

# القناة الأولى (يوتيوب)
KICK_1 = "Firas"
YOUTUBE_KEY = "7swd-bmce-ym7w-5e2m-499u"
URL_YT = f"rtmp://a.rtmp.youtube.com/live2/{YOUTUBE_KEY}"

# القناة الثانية (ريستريم 1)
KICK_2 = "iMonkey_D"
RESTREAM_KEY = "re_11725544_eventa752cf60ea2c4cecbd8820b54335d0aa"
URL_REST_1 = f"rtmp://live.restream.io/live/{RESTREAM_KEY}"

# القناة الثالثة (ريستريم 2)
KICK_3 = "SXB"
RESTREAM_KEY_3 = "re_11725544_event8ead9cebe8f7413e91214329ef07c0ae"
URL_REST_2 = f"rtmp://live.restream.io/live/{RESTREAM_KEY_3}"

# ------------ دالة التمرير للبث ------------
def stream_worker(kick_channel, target_url, thread_name):
    print(f"[*] {thread_name} Started monitoring: {kick_channel}")
    while True:
        try:
            # استخراج رابط البث
            stream = os.popen(f'yt-dlp -g "https://kick.com/{kick_channel}"').read().strip()
            
            if "http" in stream:
                print(f"[+] [{kick_channel}] LIVE! Transmitting...")
                # أمر ffmpeg محسن بإعادات اتصال تلقائية لثبات البث
                cmd = (
                    f'ffmpeg -reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5 '
                    f'-i "{stream}" -c:v copy -c:a aac -b:a 128k -ar 44100 '
                    f'-f flv "{target_url}"'
                )
                os.system(cmd)
                print(f"[-] [{kick_channel}] Stream stopped. Re-checking in 10s...")
            else:
                # إذا كانت القناة أوفلاين
                time.sleep(15)
        except Exception as e:
            print(f"[!] Error in {kick_channel}: {e}")
            time.sleep(15)

# ------------ تشغيل البثوث بالخلفية ------------
t1 = threading.Thread(target=stream_worker, args=(KICK_1, URL_YT, "Thread-1 [YT]"))
t2 = threading.Thread(target=stream_worker, args=(KICK_2, URL_REST_1, "Thread-2 [Restream 1]"))
t3 = threading.Thread(target=stream_worker, args=(KICK_3, URL_REST_2, "Thread-3 [Restream 2]"))

t1.start()
t2.start()
t3.start()
