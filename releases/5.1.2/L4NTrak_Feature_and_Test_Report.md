# L4NTrak 5.1.2 "Night Run" — Feature and Test Report

Date: 2027-01-02. Build: 5.1.2. Platforms in this release: Windows x64, Linux Mint/Debian.

## Summary

5.1.2 is a short polish round on 5.1.1. It fixes the five items below and keeps all 5.1.1 and 5.1.0 work: every feature, route, data structure, theme (dark, light, AMOLED, high contrast), offline asset, security header and update-feed contract. No data migration is needed beyond the existing 5.x marker. Rollback to 5.1.1, 5.1.0 or 5.0.0 is safe.

Published at <https://github.com/Modzwastaken/l4ntrak-downloads/releases/tag/v5.1.2> by the repository's `publish-release.yml` workflow, which verifies the update feed, rebuilds both installers from the parts, uploads them, and compares anonymous downloads byte for byte.

## What changed in 5.1.2

1. **No "Unknown" as data.** Missing money, number, status and field values read "Not recorded". Project overview shows Build spending as "$0 recorded" or "Not recorded", and Monthly build savings as "Not set" with a small "Set a target" link (dark and light theme). The Garage vehicle card reads "No work logged".
2. **Garage card empty state.** The second line reads "No jobs validated yet" when there are no jobs; the fraction shows only when jobs exist (for example 2/5 jobs validated).
3. **Settings accent color.** The full-width color bar is replaced by a compact swatch row: a small 30 × 26 px selected swatch beside the five 24 px color dots. The active dot gets a 2 px outline and `aria-pressed="true"`. Checked in dark and light theme.
4. **Phone Today hero.** The scene is scaled to 0.80, moved 4% right and 7% up over a stronger lower scrim. At 390 × 844 the whole car sits inside the card with margin, and the Project overview and Build plan buttons sit on a calm dark part of the art.
5. **Sidebar top edge.** `#nav` has 14 px top padding plus an 18 px top fade mask (and the existing bottom padding and fade). A scrolled nav (Garage, Settings, Parts inventory) fades the top row under the project card; no label sits half cut.

### Verification for 5.1.2

- `node tests/check_ui.mjs`: 32 checks pass. The new test covers the "Not recorded" helper, savings "Not set" card and target link, "$0 recorded", Garage empty card text, compact accent picker and active dot, phone hero scale/translate, and the top+bottom sidebar fade.
- `node --check` on every app JS file and `python3 -m compileall` pass.
- All 24 screenshots were retaken from the built 5.1.2 DEB (extracted package, data upgraded from 5.1.0): Project overview, Garage dark and light (plus AMOLED and high contrast), Settings dark and light, phone Today, and the full previous set (Today themes, phone screens, Maps, Live hub, Friends, Photos, Parts inventory, phone Workshop chat, Setup Welcome, AI engine, sign-in gate).
- Playwright on the extracted DEB: 0 page errors, 0 external requests. Project overview has no "Unknown" text. Garage card reads "No jobs validated yet | No work logged". Accent picker is 30 × 34 px input height with five 24 px dots; clicking a dot marks one active dot. Phone hero transforms to matrix(0.8, …, 11.648, -10.5219) inside the 366 px card. Nav mask starts transparent, opaque at 18 px, and fades the last 26 px.
- Security: headers unchanged (`Content-Security-Policy` with `default-src 'self'`, `connect-src 'self'`, `frame-ancestors 'none'`, `base-uri 'none'`, `form-action 'self'`; `X-Content-Type-Options: nosniff`; `Referrer-Policy`; `Cache-Control: no-store` on the app shell). Token scan of source and repository is clean; server logs contain no credentials. The DEB app tree matches `src/L4NTrak` file for file (packaging metadata aside).

## Summary of 5.1.1

5.1.1 fixed the nine review items from 5.1.0.

5.1.1 is a focused follow-up to the 5.1.0 de-templating pass. It fixes the nine review items below and keeps the full 5.1.0 de-templating work, every feature, route, data structure, theme (dark, light, AMOLED, high contrast), offline asset, security header and update-feed contract. No data migration is needed beyond the existing 5.x marker. Rollback to 5.1.0 or 5.0.0 is safe.

## What changed in 5.1.1

1. **Garage artwork.** Both garage cards use vector Night Run art: the 2003-era rally sedan (boxy four-door, trunk wing, round fog lights) in a garage bay for the vehicle card, and the same empty bay with a dashed car outline for "Add a vehicle". `TrakArt.raster` is empty and no raster car renders anywhere; the old WebP files stay on disk as offline assets only.
2. **Today hero framing.** The hero art box is 41% wide (max 444 px) and the scene is scaled to 0.86 (0.9 on phones), so the whole car sits inside the card with space around the wing and tail lights at 1440 px and at 390 px in dark, light, AMOLED and high contrast.
3. **Recent changes.** Plain labels ("App updated to 5.1.1", "Garage preferences changed"); detail stacks under each label; consecutive settings edits merge with the changed fields and count; consecutive app upgrade rows merge; non-settings rows no longer show raw field keys.
4. **Garage stats.** The slogan stat is replaced with a real count: vehicles, build jobs and work receipts.
5. **App health.** Removed from the page headers of Today, Garage, Photos, Parts inventory and Workshop chat. It lives in Settings next to Suite & AI preferences.
6. **Parts inventory empty state.** With no records, the empty card shows alone with the Add button in the header. The table header, table frame and count line stay hidden until records exist.
7. **Sidebar edge.** The nav list has 36 px bottom padding and a 26 px bottom fade mask above the save/quit footer. No row sits half cut; Software updates remains reachable.
8. **Phone Workshop chat.** The chat panel grows with its content and the composer has bottom padding, so Reply speed and Prepare model clear the bottom navigation (toolbar bottom 610 px, nav top 767 px at 390 × 844).
9. **Live hub Connection card.** Two short lines stay under the checkboxes (live status and "Records, photos and verified sync work without Live hub."). The device hint and sync details moved into the Connection setup expander.

### Verification for 5.1.1

- `node tests/check_ui.mjs`: 31 checks pass (including new checks for the vector garage bay, empty bay, hero scale, recent-change merge, App health location, inventory empty branch, sidebar fade, phone chat padding, Connection card short lines and expander content).
- `node --check` on every app JS file and `python3 -m compileall` pass.
- All 24 screenshots were retaken from the built 5.1.1 DEB (extracted package, upgraded 5.1.0 data): Today in dark, light, AMOLED, high contrast and phone; Garage in all four themes; Project overview; Parts inventory; Photos; Live hub; Settings; Workshop chat (desktop dark/light and phone); Maps; Friends & calls; phone Garage and Photos; Setup Welcome, AI engine and sign-in gate.
- Playwright run on the extracted DEB: 0 page errors, 0 external requests, 0 unexpected 4xx/5xx responses (only the expected offline `/api/music` 500 with the friendly unavailable message). Garage shows 0 visible raster images and 2 vector cards; inventory has no table header or frame; Connection card has exactly two short lines; light theme fills the viewport bottom.
- Security: headers unchanged (`Content-Security-Policy` with `default-src 'self'`, `connect-src 'self'`, `frame-ancestors 'none'`, `base-uri 'none'`, `form-action 'self'`; `X-Content-Type-Options: nosniff`; `Referrer-Policy`; `Cache-Control: no-store` on the app shell). Token scan of source and repository is clean; server logs contain no credentials.
- DEB app tree matches `src/L4NTrak` file for file (packaging metadata aside).

## What changed in 5.1.0 Every feature, route, data structure, theme (dark, light, AMOLED, high contrast), offline asset, security header and update-feed contract stays. No data migration is needed beyond the existing 5.x marker. Rollback to 5.0.0 is safe.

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
