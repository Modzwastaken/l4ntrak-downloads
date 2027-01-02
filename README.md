# L4NTrak downloads

**Version 5.1.2 "Night Run"** for Windows x64 and Linux Mint/Debian.

[Download Windows ZIP](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v5.1.2/L4NTrak_5.1.2_Windows_x64.zip) · [Download Linux DEB](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v5.1.2/L4NTrak_5.1.2_all.deb) · [Release notes](https://github.com/Modzwastaken/l4ntrak-downloads/releases/tag/v5.1.2) · [Quick Start](releases/5.1.2/L4NTrak_Quick_Start.md) · [Feature and Test Report](releases/5.1.2/L4NTrak_Feature_and_Test_Report.md)

Android 5.1.2 is not part of this release: the private signing keystore is not available, so no APK can be signed to install over 4.0.0. The [Android 4.0.0 APK](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v4.0.0/L4NTrak_4.0.0_Android.apk) remains the latest Android build.

## What is new in 5.1.2

5.1.2 is a short polish round on 5.1.1. Every feature, route, data structure, theme, offline asset, security header and test stays.

- **No "Unknown" as data.** Missing values read "Not recorded". Project overview shows "Build spending: $0 recorded" or "Not recorded", and "Monthly build savings: Not set" with a small "Set a target" link. The Garage vehicle card reads "No work logged".
- **Garage card fraction.** With no jobs the card reads "No jobs validated yet". The fraction shows only when jobs exist.
- **Settings accent color.** A small selected swatch sits beside the five color dots, and the active dot gets an outline. The full-width color bar is gone. Dark and light themes use the same control.
- **Phone Today hero.** The whole car sits inside the card with margin at 390 px, and the two buttons sit on a calm dark part of the art.
- **Sidebar top edge.** The nav list fades at the top as well as the bottom, so no group label sits half cut under the project card.

## Kept from 5.1.1

Vector Garage art (sedan bay and empty bay, no raster car), whole hero car in all themes, plain Recent changes labels with merged edits, real Garage receipt count, App health in Settings, clean Parts inventory empty state, sidebar bottom fade, phone Workshop chat clearance and the two-line Live hub Connection card. The 5.1.0 de-templating pass is also kept.

## Files and checks

Installer SHA-256 values are in [releases/latest.json](releases/latest.json). Screenshots of the 5.1.2 screens (dark, light, AMOLED, high contrast, phone and setup) are in [releases/5.1.2/screenshots](releases/5.1.2/screenshots). The [Feature and Test Report](releases/5.1.2/L4NTrak_Feature_and_Test_Report.md) lists the changes, the 32 passing UI checks, the browser checks on the extracted DEB and the security checks.

Releases are verified and published by `.github/workflows/publish-release.yml`. People using L4NTrak do not need a GitHub account.
