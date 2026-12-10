#!/usr/bin/env python3
"""
Social-Autopilot Central CLI (by Diamantenschmiede)
Headless Multi-Platform Uploader für TikTok Studio, YouTube Shorts, Instagram Reels & X.
"""

import os
import sys
import argparse
from pathlib import Path

# Terminal UTF-8 Encoding Fix fuer Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
from uploader.tiktok_uploader import TikTokUploader
from uploader.youtube_uploader import YouTubeUploader
from uploader.instagram_uploader import InstagramUploader
from uploader.x_uploader import XUploader

def main():
    parser = argparse.ArgumentParser(description="Social-Autopilot CLI // Diamantenschmiede")
    subparsers = parser.add_subparsers(dest="command", help="Verfuegbare Befehle")

    # Upload Command
    upload_parser = subparsers.add_parser("upload", help="Laedt ein Video auf Zielplattformen hoch")
    upload_parser.add_argument("--video", required=True, help="Pfad zur MP4-Videodatei")
    upload_parser.add_argument("--caption", required=True, help="Titel / Caption / Beschreibung")
    upload_parser.add_argument("--platforms", default="all", help="Komma-getrennte Plattformen: tiktok,youtube,instagram,x oder 'all'")
    upload_parser.add_argument("--thumbnail", default=None, help="Optionaler Pfad zum Cover/Thumbnail-Bild")

    # Status / Diagnose Command
    status_parser = subparsers.add_parser("status", help="Prueft Konfiguration und Session-Zustand")

    args = parser.parse_args()

    if args.command == "status":
        print("\n=== SOCIAL-AUTOPILOT STATUS ===")
        cfg_dir = Path(__file__).resolve().parent / "config"
        print(f"Konfigurationsverzeichnis: {cfg_dir}")
        print(f"TikTok Cookies:   {'VORHANDEN' if (cfg_dir / 'tiktok_cookies.json').exists() else 'FEHLT'}")
        print(f"YouTube Pickle:   {'VORHANDEN' if (cfg_dir / 'token_youtube.pickle').exists() else 'FEHLT'}")
        print(f"Instagram Session:{'VORHANDEN' if (cfg_dir / 'instagram_session.json').exists() else 'FEHLT'}")
        print(f".env Konfig:      {'VORHANDEN' if (cfg_dir / '.env').exists() else 'FEHLT'}")
        print("===============================\n")

    elif args.command == "upload":
        target = [p.strip().lower() for p in args.platforms.split(",")]
        run_all = "all" in target

        v_path = Path(args.video).resolve()
        if not v_path.exists():
            print(f"FEHLER: Videodatei nicht gefunden: {v_path}")
            sys.exit(1)

        print(f"\n💎 [DIAMANTENSCHMIEDE // SOCIAL-AUTOPILOT]")
        print(f"Target Video: {v_path.name} ({v_path.stat().st_size / (1024*1024):.2f} MB)")
        print(f"Plattformen:  {', '.join(target)}\n")

        # TikTok
        if run_all or "tiktok" in target:
            tt = TikTokUploader()
            tt.upload(str(v_path), caption=args.caption)

        # YouTube
        if run_all or "youtube" in target:
            yt = YouTubeUploader()
            yt.upload(str(v_path), title=args.caption)

        # Instagram
        if run_all or "instagram" in target:
            ig = InstagramUploader()
            ig.upload(str(v_path), caption=args.caption, thumbnail_path=args.thumbnail)

        # X
        if run_all or "x" in target:
            xu = XUploader()
            xu.upload(text=args.caption, video_path=str(v_path))

        print("\n✨ [SOCIAL-AUTOPILOT] Broadcast-Durchlauf beendet!\n")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
