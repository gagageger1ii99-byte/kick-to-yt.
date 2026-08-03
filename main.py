import os
import time
import threading

# ─── الإعدادات والقنوات ───
# القناة الأولى -> يوتيوب
KICK_1 = 'tmnaa'
YOUTUBE_KEY = "7swd-bmce-ym7w-5e2m-499u"
URL_YT = f"rtmp://a.rtmp.youtube.com/live2/{YOUTUBE_KEY}"

# القناة الثانية -> ريستريم
KICK_2 = 'CHANNEL_2_HERE'  # <--- ضع اسم قناة كيك الثانية هنا
RESTREAM_KEY = "re_11725544_eventa752cf60ea2c4cecbd8820b54335d0aa"
URL_RESTREAM = f"rtmp://live.restream.io/live/{RESTREAM_KEY}"


# ─── دالة بث القناة الأولى (YouTube) ───
def start_youtube_stream():
    print(f"[*] Thread 1 started: [{KICK_1}] -> YouTube")
    while True:
        stream = os.popen(f'yt-dlp -g "https://kick.com/{KICK_1}"').read().strip()
        if 'http' in stream:
            print(f"[+] [{KICK_1}] LIVE detected! Transmitting to YouTube...")
            cmd = (
                f'ffmpeg -reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5 '
                f'-rw_timeout 15000000 -re -i "{stream}" '
                f'-c:v copy -c:a aac -b:a 128k -ar 44100 -f flv "{URL_YT}"'
            )
            os.system(cmd)
            print(f"[-] [{KICK_1}] Stream ended. Re-checking in 3s...")
        else:
            time.sleep(10)

# ─── دالة بث القناة الثانية (Restream) ───
def start_restream_stream():
    print(f"[*] Thread 2 started: [{KICK_2}] -> Restream")
    while True:
        stream = os.popen(f'yt-dlp -g "https://kick.com/{KICK_2}"').read().strip()
        if 'http' in stream:
            print(f"[+] [{KICK_2}] LIVE detected! Transmitting to Restream...")
            cmd = (
                f'ffmpeg -reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5 '
                f'-rw_timeout 15000000 -re -i "{stream}" '
                f'-c:v copy -c:a aac -b:a 128k -ar 44100 -f flv "{URL_RESTREAM}"'
            )
            os.system(cmd)
            print(f"[-] [{KICK_2}] Stream ended. Re-checking in 3s...")
        else:
            time.sleep(10)

# ─── تشغيل البثين بالتوازي ───
if __name__ == "__main__":
    t1 = threading.Thread(target=start_youtube_stream)
    t2 = threading.Thread(target=start_restream_stream)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

