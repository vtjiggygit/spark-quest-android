# Spark Quest ✨

A pastel, kid-friendly educational Android game for grade 6 — math, US capitals, cities, travel memories, world facts, logo monograms, geometry, match puzzles, jigsaw slides, and tic-tac-toe.

**Package:** `com.educationalgam.quest`  
**Built with:** Kotlin + Jetpack Compose (Material 3) · light pastel theme only

## Features
- Name entry on first launch; greets the player by name
- **66 linear levels** mixing mini-games
- Type-answer, tap-to-match, slide jigsaw, tic-tac-toe (1P AI + 2P)
- Logo detective with **1100+** monogram tiles (no copyrighted bitmaps)
- Hints (−5 pts) and kind Skip (−15 pts)
- Score & progress persisted with DataStore

## Mini-games / level types
| Type | Mechanic |
|------|----------|
| MATH | Type the answer (fractions, decimals, %, area, word problems…) |
| CAPITAL | Type US state capitals |
| USA_CITY | Type state for a US city |
| WORLD_FACT | Guess the city from a fun fact |
| TRAVEL | Questions about cities she's visited (US + Europe) |
| LOGO | Identify brand from colorful monogram tile |
| GEOMETRY | Sides / area type-answers |
| MATCH | Tap state ↔ capital pairs |
| JIGSAW | Slide-tile puzzle |
| TICTACTOE_AI / _2P | Classic taps |

## Data assets
- `assets/logos.json` — 1100 brands
- `assets/usa_cities.json` — 200 cities
- `assets/world_cities.json` — 100 cities + facts
- `assets/state_capitals.json` — 50 capitals
- `assets/travel_cities.json` — 20 visited cities
- `assets/levels.json` — 66 levels

## Build
```bash
# Requires JDK 17+ and Android SDK 34
./gradlew assembleDebug
# APK: app/build/outputs/apk/debug/app-debug.apk
# Also copied to: artifacts/spark-quest-debug.apk
```

## Install on a phone
1. On your Android phone, enable **Settings → Developer options → USB debugging** (or allow install from files).
2. Copy `artifacts/spark-quest-debug.apk` to the phone.
3. Open the APK and tap **Install**.
4. Launch **Spark Quest**, enter a name, and play!

Or with a USB cable and `adb`:
```bash
adb install -r artifacts/spark-quest-debug.apk
```

## License
Educational / personal use. Brand *names* are used as text for learning; no official logos or trademarks are reproduced as images.

## Screenshots
See [`screenshots/`](screenshots/) for 30 UI previews (welcome, home, level map, math, logos, capitals, match, jigsaw, tic-tac-toe, travel, and more).

> **Note:** The build box had `/dev/kvm` but only ~2.8 GiB free RAM and no emulator system image installed, so these are high-fidelity Compose-style phone mockups of the real screens rather than live emulator captures.
