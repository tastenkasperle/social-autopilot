"""
YouTube Shorts Uploader Module for Social-Autopilot (by Diamantenschmiede)
Portiert und veredelt nach dem AYA-Standard (Are You Alpha).
"""

import os
import sys
import json
from pathlib import Path
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly"
]

class YouTubeUploader:
    def __init__(self, client_secret_path: str = None, token_pickle_path: str = None):
        self.base_dir = Path(__file__).resolve().parent.parent
        self.client_secret_path = Path(client_secret_path) if client_secret_path else self.base_dir / "config" / "client_secret.json"
        self.token_pickle_path = Path(token_pickle_path) if token_pickle_path else self.base_dir / "config" / "token_youtube.json"

    def get_service(self):
        creds = None
        if self.token_pickle_path.exists():
            try:
                creds = Credentials.from_authorized_user_file(str(self.token_pickle_path), SCOPES)
            except Exception:
                creds = None

        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                print("🔄 [YouTube] Aktualisiere abgelaufenen OAuth-Token...")
                creds.refresh(Request())
            else:
                if not self.client_secret_path.exists():
                    print(f"❌ [YouTube] Client-Secret Datei nicht gefunden: {self.client_secret_path}")
                    return None
                print("🔑 [YouTube] Starte OAuth2-Flow...")
                flow = InstalledAppFlow.from_client_secrets_file(str(self.client_secret_path), SCOPES)
                creds = flow.run_local_server(port=8088, prompt="consent")

            self.token_pickle_path.parent.mkdir(parents=True, exist_ok=True)
            self.token_pickle_path.write_text(creds.to_json(), encoding="utf-8")

        return build("youtube", "v3", credentials=creds)

    def upload(self, video_path: str, title: str, description: str = "", tags: list = None) -> str:
        v_path = Path(video_path).resolve()
        if not v_path.exists():
            print(f"❌ [YouTube] Video nicht gefunden: {v_path}")
            return None

        service = self.get_service()
        if not service:
            return None

        body = {
            "snippet": {
                "title": title[:100],
                "description": description or f"{title}\n\n#shorts #diamantenschmiede",
                "tags": tags or ["shorts", "diamantenschmiede", "technology"],
                "categoryId": "28"
            },
            "status": {
                "privacyStatus": "public",
                "selfDeclaredMadeForKids": False
            }
        }

        print(f"\n🚀 [YouTube Shorts] Starte Upload für: {v_path.name}")
        media = MediaFileUpload(str(v_path), chunksize=-1, resumable=True, mimetype="video/mp4")
        request = service.videos().insert(part="snippet,status", body=body, media_body=media)

        response = None
        while response is None:
            status, response = request.next_chunk()
            if status:
                print(f"⏳ [YouTube] Upload-Fortschritt: {int(status.progress() * 100)}%")

        video_id = response.get("id")
        print(f"✅ [YouTube] Upload erfolgreich! Video-ID: {video_id}")
        print(f"🔗 Link: https://youtube.com/shorts/{video_id}")
        return video_id
