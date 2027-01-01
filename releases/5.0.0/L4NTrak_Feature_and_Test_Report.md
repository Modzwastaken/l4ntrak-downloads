# L4NTrak 5.0.0 "Night Run" — Feature and Test Report

Date: 2027-01-01. Build: 5.0.0. Platforms in this release: Windows x64, Linux Mint/Debian.

## Summary

5.0.0 is a full visual overhaul plus a new AI host. It keeps the Python standard library backend, the static web front end, the existing API contracts and the existing data layout. No data migration is needed. Rollback to 4.0.0 is safe: records stay in the same places and the update feed is separate from app data.

Published at <https://github.com/Modzwastaken/l4ntrak-downloads/releases/tag/v5.0.0> by the repository's `publish-release.yml` workflow, which verifies the update feed, rebuilds both installers from the parts, uploads them, and compares anonymous downloads byte for byte.

## Visual identity: "Night Run"

- Graphite and charcoal cockpit surfaces, one warm amber accent, signal red only for danger, mint for positive status. Light theme is designed separately on warm paper tones. AMOLED black and high contrast themes are kept.
- Fonts, bundled locally: **Inter** (body), **Space Grotesk** (display), **Saira Condensed 600** (numbers). No font CDN.
- Tokens in `static/v6.css`: colour, art, type, spacing (4-48 px), radii (10/14/18/26), shadows, motion easing and durations.
- Texture: a light film grain overlay and subtle radial light on the page background. Panels stay calm.

## Hybrid artwork (raster scenes + vector system, offline)

Hybrid rule: generated raster scenes fill only the largest illustration slots. Vector stays for icons, emblems, frames, ornaments, the avatar and every small or text-adjacent scene. Each raster scene sits over an original inline SVG scene from `static/art.js`, so the vector layer is always a working fallback.

| Piece | Type | Where it appears |
| --- | --- | --- |
| `night-road-hero.webp` (1400 × 600) and `night-road-hero-800.webp` | Generated raster, WebP | Hero art on Today and vehicle overview, Setup Welcome; vector `hero` scene underneath |
| `garage-bay.webp` (1200 × 648) and `garage-bay-640.webp` | Generated raster, WebP | Vehicle card art, add-vehicle card, Setup garage steps, empty garage; vector `garage` scene underneath |
| `photos-empty.webp` (720 × 536) and `photos-empty-480.webp` | Generated raster, WebP | Photos empty state; vector `photos` scene underneath |
| `records`, `maps`, `music`, `friends`, `sync`, `updates`, `chat` scenes | Inline SVG (640 × 400) | Empty lists and panels for those screens |
| Trak avatar, five states | Inline SVG | Chat welcome and assistant state changes (idle, listening, thinking, speaking, muted) |
| 22 line icons, 24 px grid, 1.8 px stroke | Inline SVG | Top bar controls and shared components |

- Generated in the same Night Run palette (charcoal `#0b0f15`, graphite `#18202b`, amber `#ffb25c`, highlight `#ffe3bd`). Each picture was checked by eye for stray text, extra limbs, broken geometry and banding; none were found. The camera lens in the photos picture has a tiny decorative engraving, not readable text.
- No network request at runtime. Six WebP files ship in `static/` and total about 53 KB; `srcset` serves the 800/640/480 px files to phones and the larger files to desktop.
- Theme handling in `static/v6.css`: `object-fit: cover` on all raster frames (no letterbox bars); light theme adds a light filter and paper overlay on the hero; AMOLED adds a black vignette and pure black backing; high contrast adds a 2 px inner ring and a contrast filter. All four themes and the 390 × 844 phone width were reviewed in screenshots from the built DEB.

## Screens covered

Today, Garage, Vehicle overview (dashboard), Workshop chat (Trak), Maps and guidance, Live hub and music, Friends and chat, Photos and evidence, Records and tables, Settings, Trak ODA, Software update feed content, Setup and guided tour, Sign-in gate. The dark map style applies a graphite tile filter so maps match the theme.

## Review fixes (final 5.0.0 build)

- **Live hub music message:** when system music control is not available, the app now says "Music control is not available on this system. Use the controls in your music app, or play local files from L4NTrak." Module names, exception text and stack traces no longer reach the page.
- **Sidebar navigation:** the nav list scrolls inside the sidebar with bottom padding, the status bar has an opaque backing, and the active page link scrolls into view. Every item, including Software updates, is fully reachable at 1440 x 900 and smaller heights. Software updates now opens its own page and stays there: the automatic release check runs its handler directly instead of a synthetic button click that sent the view back to Today.
- **Setup AI step:** the sidebar project card shows "Your garage" when no vehicle profile exists yet, step changes scroll back to the top and headings clear the sticky top bar (scroll padding 100 px), and the AI step uses the Trak avatar illustration instead of the cropped chat scene.
- **Friends empty state:** the illustration and the "Add a friend or join a group..." copy are one aligned block. The separate chat paragraph is removed and the grid collapses to one column while empty.
- **Phone top bar:** the project name wraps up to two lines (or fits one line when space allows) with no ellipsis, the star and transfer shortcuts are hidden on narrow screens, and the + Add button stays whole and inside the bar at 390 px.

## Trak assistant

- System prompts in `static/ai-engine.js` and `services.py` (Freebuff `ai_chat`) add a tone by guidance mode:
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
| New JS + CSS + font on disk | <= 120 KB | about 75 KB (`art.js`, `v6.css`, Saira font, edits) |
| Bundled raster images | <= 70 KB | about 53 KB in 6 local WebP files |
| Runtime external requests | 0 | 0 (checked in `index.html`, `v6.css`, `art.js`) |
| Focus ring on every control | visible | `--nr-focus` ring on buttons, inputs, nav links |
| Touch targets on touch screens | >= 48 px | coarse-pointer rule for buttons, icon buttons and nav links |
| Reduced motion | honoured | OS media query and in-app class |

## Security review

- **No new network calls.** The visual layer (`art.js`, `overhaul.js`, `v6.css`) has no `fetch`, `XMLHttpRequest`, `WebSocket`, `EventSource` or `sendBeacon`, and no remote URLs. The six WebP pictures load from the local app folder. A browser request log on the built DEB across desktop Today, Live hub, Friends, Settings, Software updates and phone Today, Workshop chat, Garage, Photos (197 requests) showed only same-origin requests; the fresh Setup AI step also loaded from the built DEB tree with no page errors. `img-src 'self'` in the CSP covers the local images; no CSP change was needed.
- **Headers unchanged.** Live response from the app: `Content-Security-Policy: default-src 'self'; img-src 'self' blob: data: http://<local map tile host>; media-src 'self' blob: https:; style-src 'self' 'unsafe-inline'; script-src 'self'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'`, `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`. The header code in `garage.py` was not changed in 5.0.0.
- **`GITHUB_TOKEN` is not in the repo or any bundle.** A scan of the downloads repo, app source, tests, the Windows ZIP contents and the DEB contents (1,047 files) plus the git history for the token value and real credential shapes returned zero hits; the only literal pattern names sit in this report's own warning text. The release workflow uses the built-in `github.token` inside GitHub Actions only. The account token stays in the project secrets store.
- **Logs contain no secrets or personal data.** The server log and test logs were scanned for the token value, test passwords, `Bearer` values and email-like strings: zero hits. The log holds local start lines and harmless client-disconnect notices. The music error no longer logs or shows exception text. L4NTrak does not log API keys, account identities, file contents or locations.
- **No new third-party code.** No new libraries, frameworks or CDNs; fonts and artwork stay in the local `static/` folder.

## Tests and verification

Automated checks:

- `node tests/check_ui.mjs`: **18 checks passed** (scene set, empty-state copy, hybrid raster layer over vector fallback, bundled WebP headers and sizes, vector-only scenes stay SVG, theme CSS rules, five avatar states, icon stroke weight, design tokens, bundled fonts, no external links, prompt guard rules and tones, visual layer has no network calls, friendly music error copy, review-fix CSS, Setup AI avatar and project label fallback, Software updates direct check call).
- `node --check` on every changed JS file: pass.
- `python3 -m py_compile` and `compileall` on the app: pass.
- Earlier Freebuff checks with a local mock server and the real endpoint: streaming chat, plain reply with retry, key error mapping, 0600 file mode, catalog of 280 models: pass.
- Package checks: ZIP integrity (`unzip -t`), DEB control and contents (`dpkg-deb -I`), no `__pycache__`, new WebP files present in both installers, `VERSION` 5.0.0.
- Built-artifact browser check: the DEB and the ZIP were each extracted and booted on a local port. From the extracted DEB, raster files returned HTTP 200 and rendered (`object-fit: cover`, phone width picked `night-road-hero-800.webp`, photos empty state picked `photos-empty-480.webp`); desktop and phone screenshots were taken from that built tree. No page errors.
- Review-fix checks in the browser: Live hub shows the friendly music message with no module name; all 39 sidebar links scroll fully above the status bar and Software updates opens its own page with the active link visible above the status bar; Friends shows one 720 px empty block; the fresh Setup AI step shows "Your garage", scrolls to top on step change (scrollY 0), clears the top bar (heading top 155 px, bar bottom 76 px) and shows the Trak avatar; at 390 px the top bar shows the full project name "Lancer O-Z Rally" on one line and + Add stays inside the bar.
- Affected screenshots were retaken from the final extracted DEB: Live hub, Friends, Settings, Setup AI step and all four phone views; the full set stays 24 screenshots.
- Release feed check: `packaging/verify_release.py` assembled the Windows ZIP and Linux DEB from the `.part` files and matched every size and SHA-256.
- Publish check: the Actions run "Publish verified L4NTrak release" finished with success, refreshed the release assets and notes, and its anonymous download step matched every asset byte for byte. Release `v5.0.0` is the latest release.

## Android status

Android 5.0.0 was **not built**. Status of each item:

1. Android source: **available**. The private repository `Modzwastaken/l4ntrak` is readable with the current token and holds the Android project at tag `v4.0.0` (`android/AndroidManifest.xml`, `android/build_apk.py`, Java bridge sources, native runtime parts and resources).
2. Signing keystore: **missing**. The Android signing keystore (alias `lancer-project`, certificate `CN=L4NC3R Project personal release`) and its password file are excluded from the repository by design (`.gitignore`: `android/signing/`, `*.p12`, `*.jks`, `*.keystore`, `*password*.txt`). They are not in the repository history, the project folder or the saved secrets. Without this key an APK cannot be signed to install over 4.0.0.
3. Build tools: JDK 17 and the Android SDK (platform 35 and build-tools) are not installed in the build VM. They can be fetched once the signing key is supplied.

Result: 5.0.0 ships Windows and Linux only. Android 4.0.0 remains the latest Android build and stays downloadable. Android's update check reports that no Android package is available for this release.

To finish Android 5.0.0 later, add the keystore file and its password as project secrets and rebuild; the same form and signing identity are required.

## Known limits

- Real Freebuff replies with a valid paid key were not run in this environment; the protocol was checked with the real endpoint (catalog and error path) and a local mock (streaming chat).
- `espeak-ng` is not installed in this build VM, so Linux speech settings were saved and read but audio was not played here. The DEB declares `espeak-ng` as a dependency.
- The Windows runtime was not launched on a Windows machine here; the ZIP was extracted and its bundled app code was booted with the system Python.
- Phone screenshots use a 390 × 844 viewport in the portable browser; real Android WebView behaviour was not tested.
- APK installation on a real Android device was not tested because the Android build is blocked by the missing signing key.
- Android 5.0.0 stays blocked on the signing keystore and its password (alias `lancer-project`, certificate `CN=L4NC3R Project personal release`); they are not in the repo, the project folder or the saved secrets. Android 4.0.0 remains the latest mobile build.
