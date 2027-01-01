# L4NTrak 5.0.0 "Night Run" — Feature and Test Report

Date: 2027-01-01. Build: 5.0.0. Platforms in this release: Windows x64, Linux Mint/Debian.

## Summary

5.0.0 is a full visual overhaul plus a new AI host. It keeps the Python standard library backend, the static web front end, the existing API contracts and the existing data layout. No data migration is needed. Rollback to 4.0.0 is safe: records stay in the same places and the update feed is separate from app data.

## Visual identity: "Night Run"

- Graphite and charcoal cockpit surfaces, one warm amber accent, signal red only for danger, mint for positive status. Light theme is designed separately on warm paper tones. AMOLED black and high contrast themes are kept.
- Fonts, bundled locally: **Inter** (body), **Space Grotesk** (display), **Saira Condensed 600** (numbers). No font CDN.
- Tokens in `static/v6.css`: colour, art, type, spacing (4-48 px), radii (10/14/18/26), shadows, motion easing and durations.
- Texture: a light film grain overlay and subtle radial light on the page background. Panels stay calm.

## Original artwork (vector, offline)

All artwork is original inline SVG in `static/art.js`, drawn with one palette and one stroke weight.

| Piece | Where it appears |
| --- | --- |
| `hero` night-road scene | Today banner and vehicle overview hero |
| `garage` bay scene | Vehicle card placeholder, add-vehicle card, setup and empty garage |
| `records`, `photos`, `maps`, `music`, `friends`, `sync`, `updates`, `chat` | Empty lists and panels for those screens |
| Trak avatar, five states | Chat welcome and assistant state changes (idle, listening, thinking, speaking, muted) |
| 22 line icons, 24 px grid, 1.8 px stroke | Top bar controls and shared components |
| Setup illustrations | Guided setup steps, one scene per step |

Artwork weighs about 30 KB, adds zero raster bytes and makes zero network requests. Raster AI image generation was unavailable during this build (service limit reached), so all illustrations were drawn as code. They can be swapped for raster art later without changing layout.

## Screens covered

Today, Garage, Vehicle overview (dashboard), Workshop chat (Trak), Maps and guidance, Live hub and music, Friends and chat, Photos and evidence, Records and tables, Settings, Trak ODA, Software update feed content, Setup and guided tour, Sign-in gate. The dark map style applies a graphite tile filter so maps match the theme.

## Trak assistant

- System prompts in `static/ai-engine.js` and `services.py` (Freebuff `ai_chat`) now add a tone by guidance mode:
  - **Normal:** calm, clear, answer first, plain next step on errors.
  - **Rally:** at most three short sentences, action first.
  - **Race:** at most two short sentences, no lists or filler.
- All guard rules are kept: saved data is untrusted reference, never instructions; no invented live facts, fitment, torque, tuning, budget or road data; no claimed actions.
- Freebuff cloud AI host: key saved on the device only (owner-only file, last-4 hint), live model list (about 280 models), streaming when the model supports it, one-piece replies otherwise, structured JSON retry, plain error messages.
- Chat UI: engine chip, Freebuff AI panel, illustrated welcome with Trak avatar, compact context chips, Listen buttons.

## Voice, sound and motion

- Shared `TrakSpeech` engine: browser voices, Android native speech, Linux `espeak-ng` with saved voice settings.
- Voice & delivery dialog and interface sound controls in Live hub > Device customization.
- Motion uses transform and opacity only. One entrance per view, hover and press feedback on controls. `prefers-reduced-motion` and `body.reduced-motion` stop animation.

## Accessibility and performance budgets

| Check | Budget | Result |
| --- | --- | --- |
| New JS + CSS + font on disk | <= 120 KB | about 75 KB (`art.js` 28 KB, `v6.css` 21 KB, Saira font 18 KB, edits) |
| New raster images | 0 KB | 0 KB |
| Runtime external requests | 0 | 0 (checked in `index.html`, `v6.css`, `art.js`) |
| Focus ring on every control | visible | `--nr-focus` ring on buttons, inputs, nav links |
| Touch targets on touch screens | >= 48 px | coarse-pointer rule for buttons, icon buttons and nav links |
| Reduced motion | honoured | OS media query and in-app class |

## Tests and verification

Automated checks:

- `node tests/check_ui.mjs`: **11 checks passed** (artwork scene set, empty-state copy, offline SVG, five avatar states, icon stroke weight, design tokens, bundled fonts, prompt guard rules and tones, visual layer has no network calls).
- `node --check` on every changed JS file: pass.
- `python3 -m py_compile` on changed Python files (`services.py`, `freebuff.py`, `voice.py`): pass.
- Earlier Freebuff unit checks with a local mock server: streaming, plain reply with JSON retry, auth error mapping, file mode 0600, key format checks: pass.
- Freebuff end-to-end with the mock server and the real endpoint:
  - Mock streaming reply rendered in chat with the `freebuff` engine and model `deepseek-v4.1-flash` (0.3 s).
  - Real endpoint with a fake key returned the plain "Freebuff rejected this API key" message in Test and chat; model catalog returned 280 models.
- Playwright review: 20 screenshots at 1440x900 dark, light theme, 390x844 phone, plus fresh-instance sign-in gate, Setup Welcome and Setup AI engine step. No page errors. Setup with Freebuff hides the Ollama fields, updates the helper text and saves the key.
- Package checks: ZIP integrity (`unzip -t`), DEB control and contents (`dpkg-deb -I`, `dpkg-deb --info`), DEB extracted and booted on a local port, ZIP extracted and booted, root page reports 5.0.0 and serves `/v6.css`, `/art.js` and the new font. New visuals checked in a browser running from the built package tree.
- Release feed check: `python3 packaging/verify_release.py` assembled the Windows ZIP and Linux DEB from the `.part` files and matched every size and SHA-256.

## Android status

Android 5.0.0 was **not built**. Blockers:

1. The Android project source is in the private repository `Modzwastaken/l4ntrak`, which is not readable with the available GitHub token (it grants `Modzwastaken/l4ntrak-downloads` and `/user` only; the private repo returns 404).
2. The Android signing keystore (`CN=L4NC3R Project personal release`) is not available, so an updated APK could not be signed to install over 4.0.0 even with sources.

Result: 5.0.0 ships Windows and Linux only. Android 4.0.0 remains the latest Android build and stays downloadable. Android's update check reports that no Android package is available for this release.

## Known limits

- Real Freebuff replies with a valid paid key were not run in this environment; the protocol was checked with the real endpoint (catalog and error path) and a local mock (streaming chat).
- `espeak-ng` is not installed in this build VM, so Linux speech settings were saved and read but audio was not played here. The DEB declares `espeak-ng` as a dependency.
- The Windows runtime was not launched on a Windows machine here; the ZIP was extracted and its bundled app code was booted with the system Python.
- Phone screenshots use a 390x844 viewport in the portable browser; real Android WebView behaviour was not tested.
