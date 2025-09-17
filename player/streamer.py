import requests
import subprocess
import threading
import time
import os
import tempfile
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

class VideoStreamer:
    MEDIA_PLAYERS = ["mpv", "vlc", "ffplay", "mplayer"]
    TIMEOUT = 20
    CHUNK_SIZE = 1024 * 1024

    def __init__(self, video_url: str, cf_clearance: str, headers: dict):
        self.video_url = video_url
        self.cf_clearance = cf_clearance
        self.headers = headers
        self.session = self._build_session()

    def _build_session(self):
        s = requests.Session()
        retries = Retry(total=3, backoff_factor=0.5,
                        status_forcelist=(429, 500, 502, 503, 504),
                        allowed_methods=frozenset(['GET', 'POST']))
        s.mount("https://", HTTPAdapter(max_retries=retries))
        s.cookies.set("cf_clearance", self.cf_clearance, domain="oca.flutch05.workers.dev")
        s.cookies.set("cf_clearance", self.cf_clearance, domain="backend.xprime.tv")
        s.headers.update(self.headers)
        return s

    def _find_media_player(self):
        for player in self.MEDIA_PLAYERS:
            try:
                subprocess.run([player, '--version'], capture_output=True, check=True, timeout=5)
                return player
            except Exception:
                continue
        return None

    def stream(self):
        player = self._find_media_player()
        if not player:
            raise RuntimeError("No supported media player found")

        cmd = [player, '-']  # simplified
        print(f"Starting stream with {player}...")
        with self.session.get(self.video_url, timeout=self.TIMEOUT, stream=True) as resp:
            if resp.status_code != 200:
                raise RuntimeError(f"Failed HTTP {resp.status_code}")
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
            for chunk in resp.iter_content(chunk_size=self.CHUNK_SIZE):
                if chunk:
                    try:
                        proc.stdin.write(chunk)
                        proc.stdin.flush()
                    except BrokenPipeError:
                        break
