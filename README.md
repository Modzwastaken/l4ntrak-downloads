# L4NTrak downloads

**Version 5.1.2 "Night Run"** for Windows x64, Linux Mint/Debian and Android.

[Download Windows ZIP](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v5.1.2/L4NTrak_5.1.2_Windows_x64.zip) · [Download Linux DEB](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v5.1.2/L4NTrak_5.1.2_all.deb) · [Download Android APK](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v5.1.2/L4NTrak_5.1.2_Android.apk) · [Release notes](https://github.com/Modzwastaken/l4ntrak-downloads/releases/tag/v5.1.2) · [Quick Start](releases/5.1.2/L4NTrak_Quick_Start.md) · [Feature and Test Report](releases/5.1.2/L4NTrak_Feature_and_Test_Report.md)

Android 5.1.2 APK is included. It uses a new signing key (alias `lancer-release`; certificate SHA-256 `BA:28:B3:34:53:BC:1F:65:D1:69:A1:2C:CF:3F:CE:33:BA:1E:AC:09:22:DB:49:A4:C4:CA:CD:28:3D:E9:B8:F0`). **Android 4.0.0 installs cannot update in place.** Uninstall the old L4NTrak app first. **The uninstall removes local data on the phone** (projects, photos, receipts, local accounts and settings). Export a backup first if you need that data. Then install the 5.1.2 APK fresh. The package ID `local.lancer.project` and the permissions are unchanged from 4.0.0.

Android permissions are unchanged from 4.0.0: the APK still requests Internet, location, microphone, Bluetooth and install-packages for maps, cameras, voice, nearby sharing, sync and updates. It does not have an internal-only permission set.

## What is new in 5.1.2

5.1.2 is a short polish round on 5.1.1. Every feature, route, data structure, theme, offline asset, security header and test stays.

- **No "Unknown" as data.** Missing values read "Not recorded". Project overview shows "Build spending: $0 recorded" or "Not recorded", and "Monthly build savings: Not set" with a small "Set a target" link. The Garage vehicle card reads "No work logged".
- **Garage card fraction.** With no jobs the card reads "No jobs validated yet". The fraction shows only when jobs exist.
- **Settings accent color.** A small selected swatch sits beside the five color dots, and the active dot gets an outline. The full-width color bar is gone. Dark and light themes use the same control.
- **Phone Today hero.** The whole car sits inside the card with margin at 390 px, and the two buttons sit on a calm dark part of the art.
- **Sidebar top edge.** The nav list fades at the top as well as the bottom, so no group label sits half cut under the project card.
- **Android 5.1.2.** The Android project is brought up to 5.1.2 without feature changes (new WebView assets, fonts and MIME types; version 5.1.2, versionCode 512). The APK is signed with the new key and requires a fresh install over 4.0.0.

## Kept from 5.1.1

Vector Garage art (sedan bay and empty bay, no raster car), whole hero car in all themes, plain Recent changes labels with merged edits, real Garage receipt count, App health in Settings, clean Parts inventory empty state, sidebar bottom fade, phone Workshop chat clearance and the two-line Live hub Connection card. The 5.1.0 de-templating pass is also kept.

## Files and checks

Installer SHA-256 values are in [releases/latest.json](releases/latest.json). Screenshots of the 5.1.2 screens (dark, light, AMOLED, high contrast, phone and setup) are in [releases/5.1.2/screenshots](releases/5.1.2/screenshots). The [Feature and Test Report](releases/5.1.2/L4NTrak_Feature_and_Test_Report.md) lists the changes, the 32 passing UI checks, the browser checks on the extracted DEB, the Android APK signature and content checks, and the security checks. The APK is `L4NTrak_5.1.2_Android.apk` (89,927,990 bytes, SHA-256 `b1fe4e8370013647c9e84be5c3acc8cafede44519b8d6f44f71e8e2eeab4a740`).

Releases are verified and published by `.github/workflows/publish-release.yml`. People using L4NTrak do not need a GitHub account.
