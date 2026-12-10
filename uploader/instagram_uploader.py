"""
Instagram Reels Uploader Module for Social-Autopilot (by Diamantenschmiede)
Portiert und veredelt nach dem AYA-Standard (Are You Alpha).
"""

import os
import sys
import json
from pathlib import Path
from instagrapi import Client

class InstagramUploader:
    def __init__(self, session_path: str = None, env_path: str = None):
        self.base_dir = Path(__file__).resolve().parent.parent
        self.session_path = Path(session_path) if session_path else self.base_dir / "config" / "instagram_session.json"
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

    def get_client(self):
        cl = Client()
        if self.session_path.exists():
            try:
                print("🔄 [Instagram] Lade gespeicherte Session...")
                cl.load_settings(self.session_path)
                cl.get_timeline_feed()
                print("✅ [Instagram] Session gültig.")
                return cl
            except Exception as e:
                print(f"⚠️ [Instagram] Session ungültig ({e}), führe Neu-Login durch...")

        creds = self._load_env_credentials()
        username = creds.get("INSTAGRAM_USERNAME")
        password = creds.get("INSTAGRAM_PASSWORD")

        if not username or not password:
            print("❌ [Instagram] INSTAGRAM_USERNAME oder INSTAGRAM_PASSWORD fehlen in .env!")
            return None

        print(f"🔑 [Instagram] Logge ein als '{username}'...")
        try:
            cl.login(username, password)
            cl.dump_settings(self.session_path)
            print("✅ [Instagram] Login erfolgreich! Session gesichert.")
            return cl
        except Exception as e:
            print(f"❌ [Instagram] Login fehlgeschlagen: {e}")
            return None

    def upload(self, video_path: str, caption: str, thumbnail_path: str = None) -> bool:
        v_path = Path(video_path).resolve()
        if not v_path.exists():
            print(f"❌ [Instagram] Video nicht gefunden: {v_path}")
            return False

        cl = self.get_client()
        if not cl:
            return False

        print(f"\n🚀 [Instagram Reels] Starte Upload für: {v_path.name}")
        t_path = Path(thumbnail_path).resolve() if thumbnail_path and os.path.exists(thumbnail_path) else None

        try:
            media = cl.clip_upload(
                path=v_path,
                caption=caption,
                thumbnail=t_path
            )
            print(f"✅ [Instagram] Reel live! Media-ID: {media.pk}")
            return True
        except Exception as e:
            print(f"❌ [Instagram] Upload fehlgeschlagen: {e}")
            return False
