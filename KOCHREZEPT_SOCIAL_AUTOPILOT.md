# 🧭 DIE SOCIAL-AUTOPILOT BLUEPRINT (DAS KOCHREZEPT)
**Vom Experiment zur Allzweckwaffe / SaaS-Architektur**  
*Projekt: Diamantenschmiede #16 (`social-autopilot`) – Erprobt & kalibriert am Live-System „Kap der guten Sprüche“.*

---

## 🎯 1. Die Kernphilosophie: Der "Headless Organic Reach Engine"
Die meisten Social-Media-Tools scheitern, weil sie entweder:
1. **Teure API-Paywalls nutzen**, die der Nutzer monatlich zahlen muss (Buffer, Hootsuite etc.).
2. **Generischen KI-Schrott produzieren**, der vom Algorithmus sofort als Spam (Cold Reach Shadowban) abgewatscht wird.
3. **Keine Rückkopplung haben**: Sie posten blind, ohne die Latenzen, Psychoakustik und Batch-Fenster der Plattformen zu kennen.

Unser Rezept baut auf **drei unverrückbaren Säulen** auf:
* **Autonomie & Portabilität:** Zero-Cloud-Kosten, lokale Generierung (PyAV/Pillow/FFmpeg), Headless-Ausführung (Raspberry Pi oder Standardnutzer).
* **Psychoakustische Bindung:** Eigene Sound-DNA statt viraler Trend-Abhängigkeit, Stop-the-Scroll-Hooks in den ersten 0,8 Sekunden.
* **Telemetrische Feedback-Schleife:** Kontinuierliches Auslesen der Schnittstellen (YouTube Data API v3, Meta Graph/Instagrapi, TikTok Studio) und datengestützte A/B-Kalibrierung.

---

## 🍳 2. Das 5-Gänge-Kochrezept (Schritt-für-Schritt)

### Gang 1: Die Content-DNA & Das Anti-Duplikat-Fundament
* **Zutat 1:** Ein Single-Source-of-Truth Inventar (`SPRUCHE_INVENTAR.md` / DB).
  * **Regel:** Jeder Content-Fetzen (Spruch, Produktvorteil, Fact) bekommt eine eindeutige ID und wandert nach dem Rendern unumkehrbar von `ready/` nach `posted/`.
* **Zutat 2:** Format-Disziplin (9:16 Full HD H.264, 30 FPS, exakt 5 Sekunden).
  * **Warum 5 Sekunden?** Garantiert 120% bis 160% Retention-Rate (Looping-Effekt), während der Nutzer 2–3 Sekunden zum Lesen braucht.

### Gang 2: Die Psychoakustik (Der akustische Fingerabdruck)
* **Zutat:** Eigene lizenzfreie Audio-Archetypen (z.B. Suno AI / eigene Synthese).
  * **Archetyp 1 (Morgen / Klarheit):** Minimaler Drone, ruhige Wellen (AT-3).
  * **Archetyp 2 (Mittag / Disziplin):** Dystopischer Sub-Bass, Maschinenraum, Cello-Puls (AT-2).
  * **Archetyp 3 (Nacht / Tiefe):** Rohe, melancholische Gitarre (AT-1).
* **Zubereitung (Audio-Bake-In):** Das Audio wird nicht in der App ausgewählt, sondern fest im MP4-Container verheiratet (`container.mux`). Plattformen (TikTok/YouTube) erkennen es als Original-Sound und bauen den Brand-Katalog automatisch auf.

### Gang 3: Die Latenz-Architektur (Slot-Timing & Batch-Phasen)
Die Algorithmen haben eine **20–45 Minuten Auswertungslatenz** (Content-Scanning, Audio-Fingerprinting, Verteilung im Test-Batch von 50–200 Accounts).
* **Früh-Slot (Early Bird):** Nicht um 07:00 posten, sondern um **06:15 Uhr**, damit die Ausspielung exakt im Pendler-Peak (07:00–07:45 Uhr) greift.
* **Mittags-Slot (High Noon):** Nicht um 12:30 posten, sondern **11:45 Uhr**, damit der Batch um 12:15 Uhr im Kantinen-Traffic brennt.
* **Abend-Slot (Late Night):** Testen um **20:30 Uhr**, damit das Video um 21:00–22:00 Uhr im Bett-Scroll-Peak serviert wird.

### Gang 4: Der Multi-Platform Synchron-Drop
Ein einzelnes Video wird gleichzeitig über 5 Vektoren synchron abgefeuert:
1. **YouTube Shorts:** Vollautomatisch via OAuth2 Refresh-Token (`youtube_uploader.py`). Baut das verlässliche Long-Tail-Archiv auf (über 9.500 Views, 6 Shorts > 1.000).
2. **Instagram Reels + Facebook:** Automatische Koppelung via Meta Business Suite / Creator API (`instagram_uploader.py`).
3. **X (Twitter):** Text-Hook + Video via Tweepy OAuth (`x_uploader.py`).
4. **Pinterest Video-Pins:** 24/7 Traffic-Treiber für Shops/Blogs mit festen Board-Tags (`Weisheiten`, `Growth Mindset`).
5. **TikTok:** Headless/Playwright Studio Automation (`tiktok_auto_uploader.py`).

### Gang 5: Das Community-Binding (Der "Second Life"-Hebel)
* **Regel:** Niemals sofort auf Kommentare antworten!
* **Timing:** Erst nach **24 bis 48 Stunden** mit stoischer Kante und Tiefgang antworten.
* **Effekt:** Triggert eine System-Push-Notification beim User, bringt ihn zurück aufs Video und signalisiert dem YouTube/TikTok-Algorithmus eine erneute Sitzungszeit (Re-Engagement-Boost).

---

## 💎 3. Monetarisierungs- & Skalierungs-Trichter (SaaS & Multi-Produkt)

Das System ist **vollkommen agnostisch** gegenüber der Nische:

```mermaid
flowchart TD
    A["Content-Ideen / Rohdaten<br/>(Sprüche, Coding-Tipps, Merch, Zitate)"] --> B["Render-Engine (generator.py / AV)<br/>5s Video + Signature-Audio"]
    B --> C["Single-Source Inventar<br/>(ready / posted)"]
    C --> D["Headless Multi-Plattform Broadcast<br/>(YT, IG, TT, X, Pinterest)"]
    D --> E["Organische Reichweite<br/>(Views, Likes, Kommentare)"]
    
    E --> F1["Kanal A: Affiliate / Merch<br/>(Printify POD / Maja's Shop)"]
    E --> F2["Kanal B: Long-Form YouTube<br/>(60min Ambient Loops -> Monetarisierung)"]
    E --> F3["Kanal C: Produkt-Validierung<br/>(App-Launches, Newsletter, Kurs)"]
    E --> F4["Kanal D: SaaS-Plattform<br/>(social-autopilot als Multi-Tenant Tool)"]
```

### Wie wir das auf beliebige Produkte anwenden:
1. **Anderes Produkt = Nur Template & Sound tauschen:**
   * **Beispiel E-Commerce / Merch:** Spruch vorne, dezent eingeblendetes Hoodie-Design im Abspann.
   * **Beispiel Dev-Tools / Tech:** 5-Sekunden Coding-Shortcuts mit Synthwave-Sound.
   * **Beispiel Lokales Business:** 5-Sekunden Zitate / Fakten für Berater, Kanzleien oder Handwerker.
2. **Der SaaS-Weg (`social-autopilot`):**
   * Das Repo `diamantenschmiede/social-autopilot` abstrahiert unsere Uploader und Generatoren in ein CLI/API-Framework.
   * Jeder Kunde / jedes Projekt bekommt nur eine eigene `config.yaml` (Credentials, Templates, Sound-Pool, Schedule).
   * Die Maschine läuft 24/7 geräuschlos auf einem Raspberry Pi oder VPS.

---

## 🛡️ 4. Die Goldenen Regeln (Damit die Waffeln nicht verbrennen)
1. **Kein KI-Slop im Bild:** Saubere, minimalistische Kontraste, klare Typografie, dunkle Ästhetik.
2. **Keine Duplikate:** Das Inventar (`SPRUCHE_INVENTAR.md`) wird vor jedem Renderjob auditiert.
3. **Respektiere die Batch-Phasen:** Wer mitten in der Nacht oder direkt zum Pausenende postet, verschenkt 70% der organischen Kraft.
4. **Schütze das System:** Immer portabel, immer Standardnutzer-kompatibel, keine harten System-Abhängigkeiten.
