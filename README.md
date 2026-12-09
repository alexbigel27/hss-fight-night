# HSS FIGHT NIGHT — Browser Game Build

Build: 0.7 (high-resolution arena textures + recorded synthetic Indonesian ring MC + crowd ambience)  
Target: iPhone Safari in landscape + desktop browsers. No login or registration.

## Run on PC
1. Extract the complete ZIP.
2. Install Python 3.
3. Open `03-GAME` and run `START-WINDOWS.bat` (Windows), or run `python3 serve.py` on macOS/Linux.
4. Open `http://127.0.0.1:8000`.

## Run on iPhone
Upload the contents of this folder to an HTTPS static host, open the URL in Safari, rotate to landscape, then use Share → Add to Home Screen. iOS may not permit a website to force orientation lock. Three.js is loaded from jsDelivr, so internet is required.

## Controls
- Move: WASD / arrow keys; mobile directional pad
- Jab: J; Cross: K; Hook: L; Uppercut: I
- Block: Space / BLOCK; Dodge: Shift / DODGE
- Pause/resume: P
- Mobile: on-screen fight controls

## Build features
- 3D browser arena and procedural placeholder fighters
- Fighter selection using a 53-name documented public-source snapshot
- AI opponent, health/stamina, round timer, block, dodge, punch effects, knockdown and KO
- Original synthesized sound effects (punch, block, dodge, bell, KO), a 32-second seamless crowd ambience loop, and five prerecorded Indonesian announcer clips; SFX can be toggled
- Original Indonesian ring-MC audio clips are bundled and played during welcome, intro, and result moments; dynamic fighter names still use device/browser speech synthesis when available. MC can be toggled and tested from the menu
- No login; responsive landscape mobile and desktop UI; PWA manifest/service worker

## Accuracy and release limitations
This is a playable prototype, not a console-grade/AAA finished commercial game. Fighter meshes are generic procedural avatars; the Paris GLB is a blockout, not a verified likeness and not rigged. Animation is procedural, not motion capture. The roster JSON/workbook is a documented public-source snapshot, not a certified complete all-time HSS/HSN roster. The arena GLB is a detailed low-poly blockout. Sound effects and crowd are synthesized. The new ring MC is browser text-to-speech, not a recorded professional voice, not a Paris Pernandes voice clone, and voice availability/quality depends on the device language pack. No recorded crowd, licensed music or professional SFX. Real iPhone/PC browser performance, hosting, installation and long-session QA remain to be tested.

For likeness/voice use, supply approved reference material and permission for the intended use. Do not present generated generic avatars as actual athletes.


## Build 0.7 added assets
- `assets/ring-mat-2k.jpg`: 2048px ring canvas texture loaded into the 3D ring at runtime.
- `assets/arena-led-2k.jpg`: 2048px LED wall texture loaded into the arena at runtime.
- `assets/mc-*.mp3`: five original Indonesian synthetic announcer recordings.
- `assets/crowd-ambience-loop.mp3`: 32-second generated arena ambience loop.
- Source texture masters are also in `04-3D/TEXTURES`.
