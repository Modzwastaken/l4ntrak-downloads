# L4NTrak downloads

**Version 5.1.1 "Night Run"** for Windows x64 and Linux Mint/Debian.

[Download Windows ZIP](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v5.1.1/L4NTrak_5.1.1_Windows_x64.zip) · [Download Linux DEB](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v5.1.1/L4NTrak_5.1.1_all.deb) · [Release notes](https://github.com/Modzwastaken/l4ntrak-downloads/releases/tag/v5.1.1) · [Quick Start](releases/5.1.1/L4NTrak_Quick_Start.md) · [Feature and Test Report](releases/5.1.1/L4NTrak_Feature_and_Test_Report.md)

Android 5.1.1 is not part of this release: the private signing keystore is not available, so no APK can be signed to install over 4.0.0. The [Android 4.0.0 APK](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v4.0.0/L4NTrak_4.0.0_Android.apk) remains the latest Android build.

## What is new in 5.1.1

5.1.1 fixes the nine follow-up review items on top of the 5.1.0 de-templating pass. Every feature, route, data structure, theme, offline asset, security header and test stays.

- **Garage art.** Vector Night Run art on both cards: the 2003-era rally sedan in a garage bay for the vehicle card, and an empty bay with a faint car outline for "Add a vehicle". No raster car remains in the app.
- **Today hero framing.** The whole sedan sits inside the hero card with space around the wing and tail lights, on desktop and at 390 px, in dark, light, AMOLED and high contrast.
- **Recent changes.** Plain labels ("App updated to 5.1.1", "Garage preferences changed"), detail under each label, repeated settings edits merged with the changed fields. No raw keys.
- **Garage stats.** Vehicles, build jobs and work receipts replace the slogan stat.
- **App health.** Moved from page headers into Settings.
- **Parts inventory empty state.** The empty card shows alone with the Add button; the table header and frame stay hidden until records exist.
- **Sidebar edge.** Bottom padding and a short fade above the save/quit footer; no row is cut in half.
- **Phone Workshop chat.** The panel grows with its content and clears the bottom navigation.
- **Live hub Connection card.** Two short lines under the checkboxes; setup details moved into the Connection setup expander.

## What changed in 5.1.0

The 5.1.0 de-templating pass stays: plain page titles, flat panels, a full-width Maps page with a collapsible cameras drawer, a compact Live hub player, a single vector hero sedan on Today and Setup Welcome, the plain Settings layout and the copy pass.

## Files and checks

Installer SHA-256 values are in [releases/latest.json](releases/latest.json). Screenshots of the 5.1.1 screens (dark, light, AMOLED, high contrast, phone and setup) are in [releases/5.1.1/screenshots](releases/5.1.1/screenshots). The [Feature and Test Report](releases/5.1.1/L4NTrak_Feature_and_Test_Report.md) lists the changes, the 31 passing UI checks, the browser checks on the extracted DEB and the security checks.

Releases are verified and published by `.github/workflows/publish-release.yml`. People using L4NTrak do not need a GitHub account.
