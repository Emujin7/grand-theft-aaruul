# Garbage Theft Auto VI: Grand Theft Aaruul — Raccoon Edition
A merged classroom release by Broke Raccoon Studios. Original pixel art and fictional satire; unofficial parody. No external game assets, APIs or fonts required.

## Run on macOS
Unzip into a new folder. Open Terminal:

```bash
cd ~/Downloads/gero_final
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
```

Open http://localhost:8765 for direct gameplay or http://localhost:8501 for the Streamlit wrapper. They display the same game. Keep the terminal running. Ctrl+C stops the processes. For direct gameplay only: `python -m uvicorn server:app --host 0.0.0.0 --port 8765`. Python 3.10+ recommended. Old saves are incompatible. New saves are JSON files on the host, identified by private browser tokens.

## What is in this release
- Original raccoon Jason/Lucia sprite sheets with streetwear, winterwear and deel outfits; the clean rebuild's Emee, Uvuu and Bankhar sprites retained. Different coat silhouettes, subtle faces.
- A 2100 x 1240 scrollable six-district map, 16 enterable interiors, 18 dumpsters, 36 local pedestrians with different routes and pauses, and 12 decorative traffic cars. Six driveable vehicles with acceleration, steering, drift and passenger support in LAN co-op after rescue.
- Narantuul outdoor stalls and indoor trading; Second Hand outfit purchases/previews; apartment mirrors.
- New sunset title screen, illustrated three-part prologue, styled battle screen, bottom-left Nokia mission/messages panel, item icons, FPS/round-trip latency indicator, zoom, FPS cap and steering setting.
- Six story chapters, 15 objectives, physical warehouse cell rescue and four endings. Mercy/trust/greed influence ending choices. Turn-based boss encounters, dodge and simple overworld stun attacks, ammunition after rescue.
- Optional rat rental upgrades/rent, menu-based pigeon race and computer parasite, synthesized radio, screenshots, shared room save state.

## Controls
WASD/arrows move; Shift sprint; Space dodge or drift; E interact or enter/exit; F enter/exit car; W accelerate/S reverse/A-D steer; I inventory; 1-4 equip pan/aaruul/slipper/pistol if owned; click to attack nearby active patrol within the selected weapon's range; Q switch in solo after rescue; C companion; P phone or click bottom-left handset; M map; B toggle synthesized radio; O screenshot; scroll/+/- zoom; 0 reset; Esc settings. Save from Settings. Streetwear is free; new outfits cost 150₮. In co-op, a second player can board the driver's car after rescue; driver exit dismounts passengers. The player-owned starter Prius is parked south of Bataa Motors; F near it. Other cars can add heat once when acquired.

## Co-op on the same Wi-Fi
Host: run.py, open port 8765, Create co-op room. Friend opens `http://HOST_IP:8765` (replace HOST_IP with actual host LAN address), enters room code. macOS `ipconfig getifaddr en0` often shows that address. Both need the same backend. University networks may block peer devices. Lucia starts captive until the warehouse rescue. Each player has independent room state and zoom. Avoid running two servers for the same room. Reconnect using Continue from the same browser.

## Campaign (spoilers)
Bataa → garage keys → CU receipt → Emee → Bankhar → warehouse guard → cell lock → Lucia → HQ rest → market merchant → ledger → district records → Bataa → Chairman → evidence. Apologizing, feeding Bankhar and protecting merchants improve mercy; forgiving Bataa improves trust. Rest at HQ to heal and clear heat. The four endings are Beyond GERO, The New Chairman, No More Traffic and The Last Delivery. Side activities are optional, not story requirements.

## Architecture
`world.py` is authoritative map/room data. `server.py` holds Python game rules and FastAPI WebSocket rooms. `static/game.js` contains rendering, movement, UI and local decorative traffic. `make_art.py` generates the original cached PNG assets (Pillow needed only to regenerate art; assets are included). `app.py` is Streamlit wrapper; `run.py` launches both processes. `test_game.py` is the automated suite (FastAPI TestClient tests require httpx). Run `python -m unittest -v test_game.py`.

## Verification and limitations
12 automated tests cover campaign, endings, map placements, room reachability, outfit purchases, vehicle re-entry, room identity, pedestrian routes, passenger rules, side activities, attacks and an in-process two-client WebSocket test. A headless Chromium simulation called real Python action handlers for opening scenes, movement, car entry/exit, driving, the phone, shop entry and outfit changes. Browser network connections are blocked in the build environment, so integrated Streamlit and two physical laptops have NOT been tested. This is not a guarantee of lag-free deployment.

This is a merged student game, not every feature from earlier brainstorms: co-op joint turns/voting are not implemented in this release; battles are controlled by the initiating player. Ambient traffic and pedestrians are cosmetic and not network synchronized. Cars do not collide with one another, and traffic does not obey traffic signals. Combat is a simplified range-based stun system, not a fully animated shooter. HQ upgrades and parasite/race are small menu activities, not full building or minigame simulations. Artwork is hand-coded pixel art rather than professional illustration; scenes are illustrated dialogue panels, not animated cinematics. No public matchmaking or robust anti-cheat. Hosting requires a persistent HTTPS/WebSocket backend; Streamlit alone is insufficient. `GERO_SERVER_URL` can configure the wrapper for a hosted backend. Do not publicly expose the classroom server without hardening it.
