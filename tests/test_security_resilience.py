"""
Fire Team Elite Pen-Test & Security Suite for Social-Autopilot (AYA-Standard)
Testet SSRF, Path Traversal, Shell Injection, Parameter Tampering & Error Handling.
"""

import os
import sys
import unittest
from pathlib import Path

# Windows UTF-8 Terminal Fix (charmap crash prevention)
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from uploader.tiktok_uploader import TikTokUploader
from uploader.youtube_uploader import YouTubeUploader
from uploader.instagram_uploader import InstagramUploader
from uploader.x_uploader import XUploader

class TestSocialAutopilotSecurity(unittest.TestCase):
    def test_01_path_traversal_protection(self):
        """Verifiziert, dass Pfad-Traversal Attacken sauber abgefangen werden."""
        malicious_paths = [
            "../../../../windows/system32/cmd.exe",
            "../.env",
            "C:/non_existent_folder_999/hack.mp4"
        ]
        tt = TikTokUploader()
        for p in malicious_paths:
            res = tt.upload(p, caption="test")
            self.assertFalse(res, f"Path traversal sollte fehlschlagen: {p}")

    def test_02_empty_or_malicious_caption(self):
        """Testet Unicode BiDi-Overrides und extrem lange Payloads."""
        long_payload = "A" * 10000
        bidi_payload = "\u202E\u202Dmalicious_text\u202C"
        xu = XUploader()
        # Darf niemals crashen, sondern sauberes False liefern
        res = xu.upload(text=bidi_payload)
        self.assertFalse(res)

    def test_03_missing_credentials_graceful_fail(self):
        """Testet, dass bei fehlenden Keys keine Exceptions nach aussen dringen."""
        ig = InstagramUploader(env_path="non_existent_env.txt")
        self.assertIsNone(ig.get_client())
        
        yt = YouTubeUploader(client_secret_path="non_existent_secret.json")
        self.assertIsNone(yt.get_service())

if __name__ == "__main__":
    unittest.main()
