# L4NTrak downloads

**Version 5.1.3 "Night Run"** for Windows x64, Linux Mint/Debian and Android.

[Download Windows ZIP](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v5.1.3/L4NTrak_5.1.3_Windows_x64.zip) · [Download Linux DEB](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v5.1.3/L4NTrak_5.1.3_all.deb) · [Download Android APK](https://github.com/Modzwastaken/l4ntrak-downloads/releases/download/v5.1.3/L4NTrak_5.1.3_Android.apk) · [Release notes](https://github.com/Modzwastaken/l4ntrak-downloads/releases/tag/v5.1.3) · [Quick Start](releases/5.1.3/L4NTrak_Quick_Start.md) · [Feature and Test Report](releases/5.1.3/L4NTrak_Feature_and_Test_Report.md)

Android 5.1.3 APK is included. It is signed with the same `lancer-release` key as 5.1.2 (certificate SHA-256 `BA:28:B3:34:53:BC:1F:65:D1:69:A1:2C:CF:3F:CE:33:BA:1E:AC:09:22:DB:49:A4:C4:CA:CD:28:3D:E9:B8:F0`), so Android 5.1.2 updates in place. **Android 4.0.0 installs cannot update in place.** Uninstall the old L4NTrak app first. **The uninstall removes local data on the phone** (projects, photos, receipts, local accounts and settings). Export a backup first if you need that data. Then install the 5.1.3 APK fresh. The package ID `local.lancer.project` and the permissions are unchanged from 4.0.0.

Android permissions are unchanged from 4.0.0: the APK still requests Internet, location, microphone, Bluetooth and install-packages for maps, cameras, voice, nearby sharing, sync and updates. It does not have an internal-only permission set.

## What is new in 5.1.3

5.1.3 fixes the Android setup blocker and the remaining phone layout issue. Every feature, route, data structure, theme, offline asset, security header and test stays.

- **Setup no longer blocks on old number rows.** A migration repairs vehicle specification rows that store a number as text. It removes thousands separators and spaces when the rest is numeric (for example "204,873" becomes 204873). If the text is not numeric, it stays as text and the value type changes to text. Empty values stay blank. The vehicle name, notes and all other records are kept.
- **Clearer record errors.** Record validation errors now name the section and field, for example "Current build · Odometer: Value must be a number." The Android model and Python backend use the same wording.
- **Phone Assistant fits the screen.** The Assistant sidebar is one column at 800 px and below, and its buttons wrap. At 390 px the page width equals the screen width.
- **Android 5.1.3 APK.** The Android project is version 5.1.3 (versionCode 513) and is signed with the existing `lancer-release` key. Android 5.1.2 updates in place. Android 4.0.0 needs the uninstall and fresh install described above.

## Kept from 5.1.2

The Night Run identity, vector Garage art, whole hero car in every theme, plain Recent changes labels, real Garage receipt count, App health in Settings, clean Parts inventory empty state, sidebar bottom and top fades, phone Workshop chat clearance, compact accent picker, "Not recorded" data states and the two-line Live hub Connection card stay in 5.1.3. The 5.1.0 de-templating pass is also kept.

## Files and checks

Installer SHA-256 values are in [releases/latest.json](releases/latest.json). Screenshots of the 5.1.3 screens (dark, light, AMOLED, high contrast, phone and setup) are in [releases/5.1.3/screenshots](releases/5.1.3/screenshots). The [Feature and Test Report](releases/5.1.3/L4NTrak_Feature_and_Test_Report.md) lists the changes, the passing UI, setup-repair and Android bridge checks, the Android APK signature and content checks, and the security checks. The APK is `L4NTrak_5.1.3_Android.apk` (89,927,990 bytes, SHA-256 `52ce3db6c8209b93b7b6ca74998f8f38dccd1b1192419606bbeaf9fcfe4aca6a`).

Releases are verified and published by `.github/workflows/publish-release.yml`. People using L4NTrak do not need a GitHub account.
