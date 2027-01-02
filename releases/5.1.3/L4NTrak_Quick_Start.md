# L4NTrak 5.1.3 "Night Run" — Quick Start

L4NTrak is a local multi-vehicle garage app: vehicle records, build plans, receipts, budgets, evidence, maps with guidance, Workshop chat with AI, music controls and encrypted local-device sync.

Version 5.1.3 is available for **Windows x64**, **Linux Mint/Debian** and **Android**. Android 5.1.3 uses the same `lancer-release` signing key as 5.1.2, so Android 5.1.2 updates in place. Android 4.0.0 installs **cannot update in place**: uninstall the old app, install the 5.1.3 APK fresh, and note that the uninstall removes local data on the phone.

## Files in this release

| File | Use |
| --- | --- |
| `L4NTrak_5.1.3_Windows_x64.zip` | Windows 10/11 x64 portable edition |
| `L4NTrak_5.1.3_all.deb` | Linux Mint/Debian package (`lancer-garage`) |
| `L4NTrak_5.1.3_Android.apk` | Android 8.0+ phone app (Android 5.1.2 updates in place; Android 4.0.0 needs a fresh install) |
| `L4NTrak_5.1.3_Update_Manifest.json` | Public update feed copy with SHA-256 values |
| `SHA256SUMS.txt` | Checksums for every release file |
| `L4NTrak_Quick_Start.md` | This guide |
| `L4NTrak_Feature_and_Test_Report.md` | What changed and what was checked |
| `screenshots/` | 5.1.3 screens at desktop and phone sizes, dark, light, AMOLED, high contrast and setup |

## Install or upgrade

### Windows 10/11 x64 (portable)

1. Extract the entire ZIP to a new folder.
2. Quit the old L4NTrak host first if it is open.
3. Double-click **Start L4NTrak.cmd**. The interface opens in your default browser.
4. Records stay in `%LOCALAPPDATA%\L4NTrak`. Use **Quit** in the app to stop the local host.

### Linux Mint/Debian

1. Open the DEB with your package installer, or run `sudo apt install ./L4NTrak_5.1.3_all.deb`.
2. It upgrades `lancer-garage` and keeps your data. `espeak-ng` is included as a dependency for spoken answers.
3. Start **L4NTrak** from the application menu.

### Android 5.1.3

> **Android 4.0.0 must be uninstalled first.** Android 5.1.3 is signed with the `lancer-release` key (alias `lancer-release`), the same key as 5.1.2. Android does not allow an in-place update from 4.0.0 because its signing certificate is different. Android 5.1.2 updates in place.
>
> **The uninstall removes local data on the phone:** projects, photos, receipts, local accounts and settings. Export a backup or sync your data first if you need it. Data on your PC is not touched.

1. Export any phone-only data you need (Transfer & backup) before you start.
2. On Android 4.0.0, uninstall the old **L4NTrak 4.0.0** app from the phone. This removes its local data. On Android 5.1.2, keep the app and install over it.
3. Copy `L4NTrak_5.1.3_Android.apk` to the phone and open it. Allow install from this file source when asked.
4. Open the app and set up or sign in with your account. Import a backup, or pair and sync from your PC. If an older vehicle record stores a number as text, the app repairs it on load and keeps the data.
5. Certificate SHA-256: `BA:28:B3:34:53:BC:1F:65:D1:69:A1:2C:CF:3F:CE:33:BA:1E:AC:09:22:DB:49:A4:C4:CA:CD:28:3D:E9:B8:F0`.

The package ID stays `local.lancer.project`. Android 8.0 (API 26) or newer is required. On-device AI needs an ARM64 phone. Permissions are unchanged from 4.0.0: Internet, location, microphone, Bluetooth and install-packages are used by maps, cameras, voice, nearby sharing, sync and updates.

Install the Windows and Linux packages over the existing app to keep your data. Export an account ZIP or project backup before a major update.

## Connect Freebuff cloud AI

1. Open <https://freebuff.com/account/api> and create a Freebuff Developer API key.
2. In L4NTrak open **Workshop chat**. In the right sidebar find **Freebuff AI**.
3. Paste the key and select **Save and connect**.
4. Choose a model from the list. `deepseek-v4.1-flash` is selected for you first.
5. Select **Use Freebuff** when the panel is shown in preview mode (or pick **Freebuff cloud AI** in **Settings → AI engine** or in the setup **AI engine** step).

The key is stored only on this computer in `freebuff.json` with owner-only permissions and is never shown in full in the page. Requests go to `https://freebuff.com/api/v1/paid`. Freebuff usage follows your own Freebuff plan. Use **Test connection** to send a short test message and **Remove** to delete the key. Without a key, choose local Ollama, a paired PC or the offline project guide.

## Voice and sound

- **Device customization** in Live hub has **Interface sounds**, a volume slider and **Voice & delivery** (voice, words per minute, pitch, volume, test voice).
- **Listen** buttons on Trak replies speak the answer. **Stop speaking** ends it.
- Linux uses `espeak-ng` (for example `en-us+f3` or `en-us+m3`). Windows and browser access use the voices of your browser.
- To turn off sounds, uncheck **Interface sounds** or drag the volume to zero.

## What is new in 5.1.3

- **Setup wizard completes with legacy number rows.** A migration repairs vehicle specification rows that store a number as text. It removes thousands separators and spaces when the rest is numeric (for example "204,873" becomes 204873). If the text is not numeric, it stays as text and the value type changes to text. Empty values stay blank. Vehicle names, notes and all other records are kept.
- **Clearer record errors.** Record validation errors name the section and the field, for example "Current build · Odometer: Value must be a number." The Android model and Python backend use the same wording.
- **Phone Assistant fits the screen.** The Assistant sidebar is one column at 800 px and below, and its buttons wrap. At 390 px the page width equals the screen width.
- **Android 5.1.3 APK.** The APK is signed with the same `lancer-release` key as 5.1.2 (versionCode 513). Android 5.1.2 updates in place. Android 4.0.0 needs the uninstall and fresh install above.

## Kept from 5.1.2

The Night Run identity, vector Garage art, whole hero car in every theme, plain page headings, flat sidebar, compact accent picker, "Not recorded" data states, real Garage receipt count, App health in Settings, clean Parts inventory empty state and the two-line Live hub Connection card stay in 5.1.3.

## Updates and checksums

- The app checks `releases/latest.json` in this public repository and verifies every part and the full installer checksum before installing.
- Compare a downloaded file with `SHA256SUMS.txt` if you want to check it yourself.
- Android 5.1.3 is included. Android 5.1.2 updates in place. Android 4.0.0 devices are not offered an in-place update because the signing key is different; uninstall the old app (this removes phone data) and install 5.1.3 fresh.

## Limits

- Road directions have no live traffic; offline maps depend on downloaded map packs.
- Freebuff is a cloud service. Without a network connection use local, paired or offline AI.
- Speech voice quality depends on `espeak-ng` on Linux or the browser voices on Windows.
- Physical GPS, phone radio and microphone quality still need checks on real hardware.
