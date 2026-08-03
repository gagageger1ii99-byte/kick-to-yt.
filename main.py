import os
import time
import threading

# ------------ الإعدادات والمتغيرات ------------

# 1. إعدادات البث الحي (قناة سعد -> يوتيوب)
KICK_LIVE = "saad"
YOUTUBE_KEY_LIVE = "7swd-bmce-ym7w-5e2m-499u"
URL_YT_LIVE = f"rtmp://a.rtmp.youtube.com/live2/{YOUTUBE_KEY_LIVE}"

# 2. إعدادات بث الفيديو المسجل VOD (إلى Restream)
KICK_VOD_URL = "https://kick.com/i_sh7i/videos/019fc7b9-bf78-7568-8bdd-4e72b1826b1f"
RESTREAM_KEY = "re_11725544_eventf8523825b0ec48f8b9a43d948b5b5f97"
URL_RESTREAM = f"rtmp://live.restream.io/live/{RESTREAM_KEY}"


# ------------ دالة البث الحي المباشر ------------
def live_stream_worker(kick_channel, target_url, thread_name):
    print(f"[*] {thread_name} Started monitoring: {kick_channel}")
    while True:
        try:
            stream = os.popen(f'yt-dlp -g "https://kick.com/{kick_channel}"').read().strip()
            
            if "http" in stream:
                print(f"[+] [{kick_channel}] LIVE! Transmitting to YouTube...")
                cmd = (
                    f'ffmpeg -reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5 '
                    f'-i "{stream}" -c:v copy -c:a aac -b:a 128k -ar 44100 '
                    f'-f flv "{target_url}"'
                )
                os.system(cmd)
                print(f"[-] [{kick_channel}] Stream ended. Re-checking in 15s...")
            else:
                time.sleep(15)
        except Exception as e:
            print(f"[!] Error in {kick_channel}: {e}")
            time.sleep(15)


# ------------ دالة إعادة بث الفيديو المسجل VOD ------------
def vod_stream_worker(vod_url, target_url, thread_name):
    print(f"[*] {thread_name} Started VOD re-stream...")
    while True:
        try:
            stream_url = os.popen(f'yt-dlp -g "{vod_url}"').read().strip()
            
            if "http" in stream_url:
                print(f"[+] [VOD] Found! Transmitting live to Restream...")
                cmd = (
                    f'ffmpeg -re -i "{stream_url}" '
                    f'-c:v copy -c:a aac -b:a 128k -ar 44100 '
                    f'-f flv "{target_url}"'
                )
                os.system(cmd)
                print(f"[-] [VOD] Stream finished. Restarting VOD loop in 10s...")
            else:
                print(f"[!] Failed to fetch VOD link. Retrying in 30s...")
            time.sleep(30)
        except Exception as e:
            print(f"[!] Error in VOD worker: {e}")
            time.sleep(30)


# ------------ تشغيل المهام بالخلفية (Threads) ------------
t_live = threading.Thread(target=live_stream_worker, args=(KICK_LIVE, URL_YT_LIVE, "Thread [Live -> YouTube]"))
t_vod = threading.Thread(target=vod_stream_worker, args=(KICK_VOD_URL, URL_RESTREAM, "Thread [VOD -> Restream]"))

t_live.start()
t_vod.start()
