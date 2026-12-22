# Golden Ridge: working notes for Claude (and humans)

A mobile downhill MTB game in one file (`index.html`; three.js r160 and PeerJS are bundled in `vendor/`) with a painterly look. It is played as a home-screen web app from GitHub Pages: https://markusfjelner.github.io/golden-ridge/

Read this file first in every new session. Keep it current: when a decision is made or reversed, update it in the same commit.

## Design principles (decided by the owner, don't re-litigate without asking)
- **Fun, with the player in control.** No assists that steer for you. The player's own judgement decides the outcome.
- **The environment does the teaching.** No text cues, speed signs or "brake now" boards. Corners must be readable from the trail itself: berm walls, braking bumps (ruts) before tight corners, and rollers you can see.
- **Punishment is fair and quick.** Coming in too fast should cost you: a slide, scrubbed speed, trees. Being far off the trail means a crash and a quick reset, not a slow climb back.
- **Discoverable controls** without tutorials. Silent hints only (e.g. the moving steering circle during the countdown).
- **Dynamics:** alternate between forced-slow sections and places to win speed back (steep run-outs, pumps, tricks).
- Speed comes from carving first, then pumping, then tricks. Harder tricks pay more, and repeating a trick pays less.

## Controls (current spec)
- **Left thumb:** steer by dragging sideways (a single moving circle; the inner dot shows the actual steer). Pull down to brake. No steering or braking in the air.
- **Right thumb (PUSH):**
  - Hold to pedal: about 1 kW, below 45 km/h, or up to about 70 km/h on gentle ground. Costs 8 fatigue/s, or 11/s above 45 km/h.
  - Above that it is a tuck: less drag, 5 fatigue/s.
  - Let go on a crest to pump; at a lip to pop.
- **Tricks:** in the air, swipe the right thumb (the touch must start in the air). ◀ ▶ spins, ▲ backflip. Fires at 18 px. There is no tap-to-trick.
- **BOOST button:** carve to charge it (3 charges).
- **Fatigue 0–100:**
  - Recovery rate depends on the peak reached since fatigue was last 0: peak ≤40 → 5/s, ≤50 → 4/s, ≤60 → 3/s, ≤80 → 2/s, higher → 1/s.
  - Above 50: random bar twitches, and pedalling power fades to about 45% at 100.
  - At 100 you are locked out until fatigue drops below 90.
- **Missed pump:** going over a crest without letting go gives a float (about 0.6 s of air), 55% less grip for about 1 s and a bar wobble.
- **Trick boost:** `dv = min(9, 1.5 + D^1.35)` m/s, where `D = spins^1.6 + 1.8·flips (+0.8 if combined)`. Repeating the same trick, with left and right spins counting as different tricks, pays ×0.6, ×0.35, ×0.2.
- **Respawn after a crash:** about 27 km/h. The race clock and the ghost keep running during the crash.

## Track
- `SEGS` in `index.html`: `[length m, turn deg (+right), grade, half-width m, berm bank multiplier (0 = flat), feature, zone]`. Features: `kicker`, `table`, `jumpline`, `rollers`, `pump`, `stepdown`, `hip`, `bridge`, `gate`, `finish`.
- Berm grip tops out at 2 g (`latLimit`). Corner speed ≈ `min(sqrt(latLimit·R), 1.3·R)`. Braking bumps are drawn automatically before any corner below about 115 km/h.
- **Braking corners:** Alpine 112°, Dark Pine 80°/120°/90°, Birch 70°.
- **Flow corners** (full speed): the 210 m, 1660 m, 2360 m and 2735 m berms.
- Changing grades shifts times. Ghosts follow track distance, so small edits keep the PB valid. For a real re-layout, bump `GKEY` to reset the ghost and best time.

## Racing friends (v98 two riders, v99 lobby for four)
- **Use:** two to four phones, usually in the same room on the same Wi-Fi. CREATE LOBBY shows a 4-digit code; the others tap JOIN LOBBY and type it. Only the creator ("host") has START RACE, and can remove riders. Solo must always work offline; only racing friends needs internet.
- **Names:** everyone gets a random fun name and can edit it (an edited name is remembered on the phone). Names come from other phones: always clean them with `mpClean` and show them with `textContent`.
- **Colours:** each lobby spot has one colour, the same on every phone; your own jersey is recoloured too (`mpTint`).
- **Connection:** PeerJS's free public server introduces the phones, then they talk directly (WebRTC). It is a star: each guest is linked to the host's phone, which passes messages on. If the host leaves, the lobby ends, but riders on the track can finish. If PeerJS proves flaky, the agreed fallback is a Cloudflare relay (the owner has no account yet).
- **Clock:** the host's clock is the race clock (`MP.goAt`, `MP.off`). Each phone simulates only its own rider and predicts the others to now (`mpGuess`).
- **Late joiners** wait in the lobby and are in the next race. The start order across the gate is random.
- **Bumps:** `mpStep` and `mpShove`. A shove becomes sideways speed that you steer out of yourself, and never crashes you directly. Whoever leans in moves less. In wheel contact the rider behind loses speed and the one ahead gets a small push. No bumps in the air, near a lip, on the bridge, after a respawn or in the first 1.5 s.
- **Slipstream:** `DRAFT` = share of air drag removed right behind another rider (0.6). Reach is 8 m + 0.4 s of speed; only the strongest wake counts. Cues are silent: wider view, calmer camera, tumbling leaves, blue speed arc. No streak lines.
- **HUD:** place and gap in seconds to the rider ahead (or behind, if you lead) in the ghost's pill; a glow at the bottom edge in the colour of whoever is right behind you; names above riders 6–90 m ahead.
- Races with friends never count as a PB, because of the slipstream. The PB ghost is hidden.
- Log field `duel`: riders, place, seconds in the slipstream, speed gained, place changes, bumps, delay (`rtt`).
- **Next:** tune bumps, slipstream and phone heat with four riders from playtests.

## Tried and rejected (don't propose these again)
- LINE auto-steer ("awful").
- Tilt steering.
- The steering cross HUD.
- Tap-to-360.
- Left-thumb trick swipes (lost the A/B test to the right thumb).
- Chevron and speed boards, and speed readouts.
- Hip whip (air steering on hips).
- Wind or speed streak lines ("cheap").
- Respawn from a standstill.
- A secret narrow shortcut.
- A hip jump directly after a landing or right before a turn: always leave visible ground between a lip and a corner.

## Known platform gotcha
iOS cancels every touch, including the steering thumb, when a fast flick runs off the screen edge. So the PUSH button sits away from the right edge: in landscape, `right: 102px`. The log field `right_flicks_to_edge` watches for this. If steering is lost, the steering circle pulses orange.

## Release process
1. Bump `BUILD` in `index.html` (e.g. `gr22-v98`).
2. Write the same string to `version.txt`. The home-screen app compares it and reloads itself on the menu or finish screen.
3. If a file in `vendor/` changes, rename `STORE` in `sw.js`, or phones keep the old copy.
4. Commit and push to `main`. GitHub Pages deploys.

## Telemetry (the main feedback loop)
- Run logs are stored per build on the phone.
- On the finish screen, **"copy run log"** copies the *short* log: summary, corners, splits, crashes, performance. That's about 2–4k characters per run.
- **"full log"** adds the 50 m bins, every event and per-10-second performance traces. Ask for it only when hunting a specific problem.
- Read logs with these questions:
  - Where do the crashes cluster (`crash` with metre)?
  - Corner entry vs slowest speed vs braking: is this a judgement corner or a forgiving one?
  - Pump `floated` vs `timed`.
  - Fatigue `over50_s`.
  - `perf.res_s`, the time spent at each paint resolution.
- New mechanics need their own log fields before the owner playtests them.

## Test harness (`tools/`)
```sh
pip install playwright && playwright install chromium   # once
python3 tools/mk.py           # builds tools/serve/ride.html with test hooks (see mk.py docstring)
tools/serve.sh &              # serves it on :8765
cd tools && python3 err.py    # console errors (a 404 for the icons is fine)
python3 reg3.py               # bot runs the whole track, landscape + portrait: expect 'finished', 0 crashes
```
Other scripts:
- `duel.py`: four simulated phones use the lobby, race the whole track, race again and drop out. Needs a local PeerJS server (see its docstring).
- `bump.py`: staged gate, bumps and slipstream on four linked phones, with pictures.
- `offline.py`: the game starts with the network cut, and still updates afterwards.
- `sig.py`: airtimes and landing headings in a range.
- `flt.py`: pumping vs coasting over rollers.
- `ped.py`: pedalling vs coasting.
- `brk.py`: full-brake deceleration.
- `roll.py`, `at.py`: chase-camera screenshots.
- `mv.py`: screenshots from arbitrary viewpoints via `__MC`.
- `fin.py`: the finish screen.
- `mshot.py`: the menu.
- `lg.py`: short vs full log size.

Screenshots go to `tools/out/`. The bot can't judge *feel*: before building a new feature, describe the intended line through it (speeds, where the player lands, what they see) and sanity-check it with `sig.py`.

## Working agreement (owner ↔ Claude)
- Feedback comes in batches: several runs, one message with all points and a short log.
- For anything that changes feel, Claude proposes options first. Small, clear tweaks just ship.
- Every change is deployed (version bump and push) and summarised in chat. No separate documents unless asked.
- Prefer a fresh session per milestone, starting from this file, over one endless chat.
