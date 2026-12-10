# ⚡ Social-Autopilot (by Diamantenschmiede)

> **Headless, zero-overhead multi-platform video uploader for TikTok Studio, Instagram, YouTube Shorts & X.**  
> Built for creators, developers, and autonomous agent swarms who hate manual web UIs.

---

## 🎯 Warum dieses Projekt existiert
Große Agenturen zahlen hunderte Euro für unflexible SaaS-Tools. Unabhängige Entwickler ersticken an manuellen Webformularen oder kaputten Scraping-Bibliotheken.  
**Social-Autopilot** schließt die Lücke: Ein leichtgewichtiges, modulares Python-Framework auf Basis von **Playwright** und nativen Plattform-APIs, das Kurzvideos (9:16 Shorts/Reels/TikToks) vollautomatisch und headless veröffentlicht.

---

## 🚀 Key Features

* **TikTok Studio Automation:** Headless Video-Upload via Playwright unter Verwendung bestehender Session-Cookies (kein reverse-engineered API-Zirkus, kein Shadowban-Risiko durch verdächtige Bot-Tokens).
* **Multi-Channel Synchronisation:** Nativer Support für:
  * 🎵 TikTok Studio
  * 📺 YouTube Shorts (via Google API v3)
  * 📸 Instagram Reels (via Private API)
  * 🐦 X / Twitter (via Tweepy API v2)
* **Zero UI Requirement:** Perfekt geeignet für den 24/7-Betrieb auf sparsamen Einplatinencomputern (Raspberry Pi, VPS, Docker-Container).
* **Smart Engagement Hooks:** Automatisches Ausspielen von Fragen, Hashtags und optimierten SEO-Metadaten pro Plattform.

---

## 📦 Architektur & Module

```text
social-autopilot/
├── uploader/
│   ├── tiktok_uploader.py     # Playwright-basierter Headless TikTok Uploader
│   ├── youtube_uploader.py    # Offizielle YouTube Data API Integration
│   ├── instagram_uploader.py  # Headless / Session-basierter Reels Publisher
│   └── x_uploader.py          # Twitter API v2 Integration
├── config/
│   ├── cookies_sample.json    # Vorlage für Session-Cookies
│   └── .env.example           # API-Keys & Konfiguration
├── cli.py                     # Zentrales CLI-Tool zum Abfeuern von Drops
├── requirements.txt           # Minimale Dependencies
└── README.md
```

---

## 🛠️ Schnellstart

### 1. Installation
```bash
git clone https://github.com/diamantenschmiede/social-autopilot.git
cd social-autopilot
pip install -r requirements.txt
playwright install chromium
```

### 2. Konfiguration
Kopiere `.env.example` nach `.env` und hinterlege deine Zugangsdaten:
```bash
cp config/.env.example .env
```

### 3. Ein Video auf allen Kanälen veröffentlichen
```bash
python cli.py upload --video "path/to/clip.mp4" --caption "Dein Zitat oder Spruch" --platforms all
```

---

## 🛡️ Lizenz & Philosophie
Entwickelt in der **Diamantenschmiede**.  
Lizenziert unter der MIT-Lizenz. Freie Nutzung für Macher, Creator und Open-Source-Enthusiasten.
