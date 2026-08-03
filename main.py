import os
import time
import threading

# ------------ الإعدادات والمتغيرات ------------
# القناة الأولى -> يوتيوب
KICK_1 = 'Firas'
YOUTUBE_KEY = '7swd-bmce-ym7w-5e2n-499u'
URL_YT = f"rtmp://a.rtmp.youtube.com/live2/{YOUTUBE_KEY}"

# القناة الثانية -> ريستريم
KICK_2 = 'iMonkey_D'
RESTREAM_KEY = 're_11725544_eventa752cf60ea2c4cecbd8820b64335d0aa'
URL_RESTREAM = f"rtmp://live.restream.io/live/{RESTREAM_KEY}"

# القناة الثالثة -> ريستريم 2
KICK_3 = 'SXB'
RESTREAM_KEY_3 = 're_11725544_eventf8523825b0ec48f8b9a43d948b5b5f97'
URL_RESTREAM_3 = f"rtmp://live.restream.io/live/{RESTREAM_KEY_3}"


# ------------ دالة بث القناة الأولى (YouTube) ------------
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


# ------------ دالة بث القناة الثانية (Restream 1) ------------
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


# ------------ دالة بث القناة الثالثة (Restream 2) ------------
def start_restream_stream_3():
    print(f"[*] Thread 3 started: [{KICK_3}] -> Restream 2")
    while True:
        stream = os.popen(f'yt-dlp -g "https://kick.com/{KICK_3}"').read().strip()
        if 'http' in stream:
            print(f"[+] [{KICK_3}] LIVE detected! Transmitting to Restream 2...")
            cmd = (
                f'ffmpeg -reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5 '
                f'-rw_timeout 15000000 -re -i "{stream}" '
                f'-c:v copy -c:a aac -b:a 128k -ar 44100 -f flv "{URL_RESTREAM_3}"'
            )
            os.system(cmd)
            print(f"[-] [{KICK_3}] Stream ended. Re-checking in 3s...")
        else:
            time.sleep(10)


# ------------ تشغيل البث الموازي ------------
if __name__ == "__main__":
    t1 = threading.Thread(target=start_youtube_stream)
    t2 = threading.Thread(target=start_restream_stream)
    t3 = threading.Thread(target=start_restream_stream_3)

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()
