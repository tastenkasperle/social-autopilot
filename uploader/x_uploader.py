"""
X / Twitter Video & Card Uploader Module for Social-Autopilot (by Diamantenschmiede)
Portiert und veredelt nach dem AYA-Standard (Are You Alpha).
"""

import os
import sys
from pathlib import Path
import tweepy

class XUploader:
    def __init__(self, env_path: str = None):
        self.base_dir = Path(__file__).resolve().parent.parent
        self.env_path = Path(env_path) if env_path else self.base_dir / "config" / ".env"

    def _load_env_credentials(self):
        creds = {}
        if self.env_path.exists():
            with open(self.env_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        creds[k.strip()] = v.strip("\"' ")
        return creds

    def get_clients(self):
        creds = self._load_env_credentials()
        ck = creds.get("TWITTER_API_KEY")
        cs = creds.get("TWITTER_API_SECRET")
        at = creds.get("TWITTER_ACCESS_TOKEN")
        ats = creds.get("TWITTER_ACCESS_TOKEN_SECRET")

        if not all([ck, cs, at, ats]):
            print("❌ [X/Twitter] Fehlende API-Keys in .env!")
            return None, None

        # API v2 Client fuer Tweets
        client = tweepy.Client(consumer_key=ck, consumer_secret=cs, access_token=at, access_token_secret=ats)
        # API v1.1 Handler fuer Chunked Media Upload
        auth = tweepy.OAuth1UserHandler(ck, cs, at, ats)
        api_v1 = tweepy.API(auth)
        return client, api_v1

    def upload(self, text: str, video_path: str = None) -> bool:
        client, api_v1 = self.get_clients()
        if not client:
            return False

        media_ids = []
        if video_path and os.path.exists(video_path):
            v_path = Path(video_path).resolve()
            print(f"\n🚀 [X/Twitter] Lade Video hoch: {v_path.name}...")
            try:
                media = api_v1.media_upload(
                    filename=str(v_path),
                    media_category="tweet_video"
                )
                media_ids.append(media.media_id)
                print(f"✅ [X/Twitter] Video hochgeladen! Media-ID: {media.media_id}")
            except Exception as e:
                print(f"⚠️ [X/Twitter] Video-Upload fehlgeschlagen: {e}. Sende Text-Fallback...")

        try:
            resp = client.create_tweet(text=text, media_ids=media_ids if media_ids else None)
            tweet_id = resp.data["id"]
            print(f"✅ [X/Twitter] Tweet live! ID: {tweet_id}")
            print(f"🔗 Link: https://x.com/tastenkasperle/status/{tweet_id}")
            return True
        except Exception as e:
            print(f"❌ [X/Twitter] Tweet konnte nicht abgesetzt werden: {e}")
            return False
