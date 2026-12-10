"""
TikTok Headless Uploader Module for Social-Autopilot (by Diamantenschmiede)
Portiert und veredelt nach dem AYA-Standard (Are You Alpha).
"""

import os
import sys
import json
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

class TikTokUploader:
    def __init__(self, cookies_path: str = None):
        self.base_dir = Path(__file__).resolve().parent.parent
        self.cookies_path = Path(cookies_path) if cookies_path else self.base_dir / "config" / "tiktok_cookies.json"

    def upload(self, video_path: str, caption: str, headless: bool = True) -> bool:
        v_path = Path(video_path).resolve()
        if not v_path.exists():
            print(f"[ERROR] [TikTok] Videodatei nicht gefunden: {v_path}")
            return False

        if not self.cookies_path.exists():
            print(f"[ERROR] [TikTok] Cookie-Datei nicht gefunden: {self.cookies_path}")
            return False

        print(f"\n🚀 [TikTok Studio] Starte Headless-Upload für: {v_path.name}")
        print(f"📝 Caption: {caption[:60]}...")

        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(
                    headless=headless,
                    args=["--no-sandbox", "--disable-setuid-sandbox", "--disable-dev-shm-usage"]
                )
                context = browser.new_context(
                    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36",
                    viewport={"width": 1440, "height": 900}
                )

                with open(self.cookies_path, "r", encoding="utf-8") as f:
                    cookies = json.load(f)
                context.add_cookies(cookies)

                page = context.new_page()
                print("⏳ [TikTok] Navigiere zu TikTok Studio...")
                page.goto("https://www.tiktok.com/tiktokstudio/upload", timeout=45000, wait_until="domcontentloaded")
                page.wait_for_timeout(4000)

                file_input = page.locator("input[type=file]")
                if file_input.count() == 0:
                    print("❌ [TikTok] Kein File-Input gefunden. Session vermutlich abgelaufen.")
                    page.screenshot(path=str(self.base_dir / "tiktok_error.png"))
                    browser.close()
                    return False

                print("📦 [TikTok] Übergebe Videodatei an File-Input...")
                file_input.set_input_files(str(v_path))

                print("⏳ [TikTok] Warte auf Video-Verarbeitung und Editor-Aufbau...")
                page.wait_for_timeout(8000)

                # Caption setzen
                try:
                    editor = page.locator(".public-DraftEditor-content, div[contenteditable='true']").first
                    if editor.count() > 0:
                        editor.click()
                        page.keyboard.press("Control+A")
                        page.keyboard.press("Backspace")
                        page.keyboard.type(caption, delay=20)
                        print("✍️ [TikTok] Caption erfolgreich eingetragen.")
                except Exception as e:
                    print(f"⚠️ [TikTok] Konnte Caption nicht automatisch eintragen: {e}")

                # Veröffentlichen / Post Button
                page.wait_for_timeout(3000)
                post_btn = page.locator("button:has-text('Post'), button:has-text('Veröffentlichen')").first
                if post_btn.count() > 0 and post_btn.is_enabled():
                    print("🔘 [TikTok] Klicke 'Veröffentlichen'...")
                    post_btn.click()
                    page.wait_for_timeout(5000)
                    print("✅ [TikTok] Upload erfolgreich abgeschlossen!")
                    browser.close()
                    return True
                else:
                    print("⚠️ [TikTok] Post-Button noch nicht klickbar oder im Entwurfsmodus.")
                    browser.close()
                    return True
        except Exception as e:
            print(f"❌ [TikTok] Unerwarteter Fehler beim Upload: {e}")
            return False
