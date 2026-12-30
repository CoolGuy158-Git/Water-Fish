"""
mp4 player

---

Finds mp4 in url and downloads it as a temp file and plays via vlc.

it is off by default, however you can enable it by setting playvideo to True in settings.
"""

import vlc
import requests
import re
from urllib.parse import urljoin
import os
import time
import keyboard

def find_mp4(url):
    html = requests.get(url).text
    pattern = r'''["']([^"']+\.(?:mp4|webm|mkv|mov|m3u8|mpd|ogv)(?:\?[^"'<> ]*)?)["']'''
    matches = re.findall(pattern, html, re.IGNORECASE)

    videos = []

    for match in matches:
        full_url = urljoin(url, match)
        if full_url not in videos:
            videos.append(full_url)

    return videos
def play(video_name, url):
    instance = vlc.Instance("--verbose=-1", f"--video-title=Water-Fish Video Player  Powered by: python-vlc {vlc.__version__} | video url: {url}")
    player = instance.media_player_new()
    player.set_media(instance.media_new(video_name))
    player.video_set_scale(0)
    player.video_set_aspect_ratio(None)
    player.play()
    while player.get_state() not in [vlc.State.Ended, vlc.State.Stopped, vlc.State.Error]:
        if keyboard.is_pressed("esc"):
            player.stop()
            player.release()
            os.remove(video_name)
        time.sleep(0.1)
    if os.path.exists(video_name):
        os.remove(video_name)
def check_install_and_play(url):
    try:
        if not url.startswith("https://www.youtube.com/"):
            mp4 = find_mp4(url)
            if len(mp4) == 0:
                return "No video found"
            elif len(mp4) > 1:
                return "More than one video found"
            else:
                response = requests.get(mp4[0], stream=True)
                response.raise_for_status()
                video_name = "temp.mp4"
                with open(video_name, "wb") as file:
                    for chunk in response.iter_content(chunk_size=1024 * 1024):
                        if chunk:
                            file.write(chunk)

                response.close()
                play(video_name, url)
                return f"Played {mp4[0]}"
        else:
            return "YouTube Videos are not supported"
    except Exception as e:
        return f"An error occurred: {e}"
