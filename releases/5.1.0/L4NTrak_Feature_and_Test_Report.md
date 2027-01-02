# L4NTrak 5.1.0 "Night Run" — Feature and Test Report

Date: 2027-01-02. Build: 5.1.0. Platforms in this release: Windows x64, Linux Mint/Debian.

## Summary

5.1.0 is one deep de-templating pass on the 5.0.0 "Night Run" interface. Every feature, route, data structure, theme (dark, light, AMOLED, high contrast), offline asset, security header and update-feed contract stays. No data migration is needed beyond the existing 5.x marker. Rollback to 5.0.0 is safe.

Published at <https://github.com/Modzwastaken/l4ntrak-downloads/releases/tag/v5.1.0> by the repository's `publish-release.yml` workflow, which verifies the update feed, rebuilds both installers from the parts, uploads them, and compares anonymous downloads byte for byte.

## What changed in 5.1.0

1. **Plain page headings.** Pages use functional names: Today, Garage, Maps, Photos & evidence, Live hub, Settings, Workshop chat, Project overview. Slogan headlines and amber eyebrow labels are removed. `heading()` ignores the eyebrow and omits empty notes. The "About this page" pill injection is disabled and hidden.
2. **Hero artwork.** The hero is an original vector 2003-era rally sedan (boxy four-door roofline, trunk wing, round fog lights, multi-spoke wheels, amber stripe, night road) in the Night Run palette. It appears once, on Today. Project overview drops the hero and uses compact data.
3. **Top bar.** Keeps Back, Search (Ctrl K) and + Add. The project label and revision chip show on phones only. Device state is shown only in Devices & sync and Live hub. One save status ("Saved on this device") sits in the sidebar footer. Layout & shortcuts and Transfer & backup moved to Settings.
4. **Sidebar.** One fixed plain list, 39 entries, Today first, no duplicate quick pages, no collapsible groups, no overview card. Project switcher at top; save status and Quit at bottom. Long list scrolls and reveals the active item (checked with Software updates).
5. **Density.** Flat panels with 1 px borders, 8–12 px radii and no gradients; tighter rows and table cells; smaller stat numbers; cards `minmax(168px, 1fr)`. The Today hero uses a plain inline stat row (Odometer, Open jobs, Service due, Upcoming events) instead of pill chips. The duplicate Shortcuts panel on Today was removed.
6. **Light theme hero.** One dark rounded image card in every theme with white text, a readable scrim/mask, and dark translucent buttons forced in light theme. The light footer background is transparent.
7. **Maps.** Full-width map (map width equals main width, 1174 px at 1440). One compact toolbar with Locate me, North up, layer tools, Map options and Cameras & alerts. Camera alerts open in a collapsible side drawer with "Back to map" and Escape to close. GPS state is one small status line under the toolbar. The bearing button reads `0°`; "North up" appears once.
8. **Live hub.** Compact player panel: track title, wrapped source/status text including "Music control is not available on this system. Use the controls in your music app, or play local files from L4NTrak.", one row of transport buttons (Previous, Play, Pause, Next, Volume −, Volume +), target select and Refresh. No decorative artwork; the Connection card is compact and carries the device state chip.
9. **Photos & evidence.** Vector two-photo and camera illustration in one tidy empty card. No raster lamp scene. Search box aligned as one field.
10. **Copy pass.** Short practical labels on page headers, panels and buttons. No slogan headlines, no cheerleading and no exclamation marks in app UI strings (remaining `!` strings are only in the bundled `hls.min.js` library).

### Review fixes carried forward

- Unavailable system music control shows the friendly message, never module names or stack text.
- Sidebar scrolls to every entry; Software updates opens directly.
- Setup AI step shows the Trak avatar, the project name and resets scroll.
- Friends empty state is one aligned block spanning the grid.
- Phone top bar fits the project name and + Add.
- Phone: "New conversation" stays inside its 123 × 36 px button on one line (scrollWidth 121 ≤ clientWidth 121); the last Settings panel clears the fixed bottom bar by 266 px at the bottom of the scroll.
- Setup welcome art now shows the full rally sedan (art height 240 px desktop, 210 px phone).

## Unchanged guarantees

- Backend: Python standard library HTTP server; no new routes, data files or network calls.
- Security headers: `Cache-Control: no-store`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, `Content-Security-Policy: default-src 'self'; img-src 'self' blob: data: http://127.0.0.1:<local tile port>; media-src 'self' blob: https:; style-src 'self' 'unsafe-inline'; script-src 'self'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'`. The v5/v6 layers and `garage.py` were not changed.
- Offline assets: all bundled fonts and WebP files stay on disk. `Art.raster` now maps only `garage`; the hero and photos empty state are vector. `v6.css` is unchanged except no edits at all; `v7.css` loads after it.
- Themes: dark, light, AMOLED, high contrast kept; all 17 themed desktop screenshots and 4 phone screenshots retaken from the extracted DEB.
- Android: still blocked. No APK is included in 5.1.0 because the signing keystore and both passwords are not available. Android 4.0.0 stays the latest mobile build.

## Verification (run on the final build)

| Check | Result |
| --- | --- |
| `node tests/check_ui.mjs` | 27 checks passed (artwork, tokens, v6/v7 rules, de-templating rules, Trak prompts, review fixes) |
| `node --check` on 18 changed JS files | passed |
| `python3 -m compileall` on app | passed |
| DEB file list vs `src/L4NTrak/app` | identical; static files byte-identical (`cmp`) |
| ZIP contents | includes `v7.css`, `art.js`, `VERSION` 5.1.0 |
| Manifest `latest.json` | version 5.1.0, notes 1,620 chars, parts SHA-256 and sizes match |
| Screenshot retake from extracted DEB (ports 3017, 3018) | 24 of 24 present; 0 external requests (only loopback app and local tile server); 0 page errors |
| Expected local API responses | `/api/music` returns the friendly unavailable message (HTTP 500 handler, unchanged); `/api/messenger` 403 when signed out |
| Token scan (`GITHUB_TOKEN` value, `ghp_`, `github_pat_`, `gho_`) over source, generated ZIP, DEB, release parts and manifest | 0 hits |
| Server logs (3017, 3018) | no errors, tracebacks or secret values |
| Built DEB checks | 24 screenshot names in `releases/5.1.0/screenshots`; 5 Windows parts + 1 Linux part |

## Screenshots

`releases/5.1.0/screenshots/`: desktop dark Today, Project overview, Garage, Workshop chat, Maps, Live hub, Settings, Friends, Photos, Parts inventory; light Today, Workshop chat, Garage; AMOLED Today, Garage; high-contrast Today, Garage; phone dark Today, Workshop chat, Garage, Photos; setup Welcome, setup AI engine; sign-in gate.

## Open items

- Android 5.1.0 APK: needs the release keystore (alias `lancer-project`) and both passwords; unchanged.
- Windows, real-device GPS, Bluetooth and phone microphone checks still need physical hardware.
