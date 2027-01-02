# L4NTrak 5.1.2 "Night Run" — Quick Start

L4NTrak is a local multi-vehicle garage app: vehicle records, build plans, receipts, budgets, evidence, maps with guidance, Workshop chat with AI, music controls and encrypted local-device sync.

Version 5.1.2 is available for **Windows x64**, **Linux Mint/Debian** and **Android**. The Android APK uses a **new signing key**. Android 4.0.0 installs **cannot update in place**: uninstall the old app, install the 5.1.2 APK fresh, and note that the uninstall removes local data on the phone.

## Files in this release

| File | Use |
| --- | --- |
| `L4NTrak_5.1.2_Windows_x64.zip` | Windows 10/11 x64 portable edition |
| `L4NTrak_5.1.2_all.deb` | Linux Mint/Debian package (`lancer-garage`) |
| `L4NTrak_5.1.2_Android.apk` | Android 8.0+ phone app (new key; fresh install required) |
| `L4NTrak_5.1.2_Update_Manifest.json` | Public update feed copy with SHA-256 values |
| `SHA256SUMS.txt` | Checksums for every release file |
| `L4NTrak_Quick_Start.md` | This guide |
| `L4NTrak_Feature_and_Test_Report.md` | What changed and what was checked |
| `screenshots/` | 5.1.2 screens at desktop and phone sizes, dark, light, AMOLED, high contrast and setup |

## Install or upgrade

### Windows 10/11 x64 (portable)

1. Extract the entire ZIP to a new folder.
2. Quit the old L4NTrak host first if it is open.
3. Double-click **Start L4NTrak.cmd**. The interface opens in your default browser.
4. Records stay in `%LOCALAPPDATA%\L4NTrak`. Use **Quit** in the app to stop the local host.

### Linux Mint/Debian

1. Open the DEB with your package installer, or run `sudo apt install ./L4NTrak_5.1.2_all.deb`.
2. It upgrades `lancer-garage` and keeps your data. `espeak-ng` is included as a dependency for spoken answers.
3. Start **L4NTrak** from the application menu.

### Android 5.1.2 (fresh install required)

> **Uninstall the old Android 4.0.0 app first.** Android 5.1.2 is signed with a new key (alias `lancer-release`). Android does not allow an in-place update when the signing certificate changes.
>
> **The uninstall removes local data on the phone:** projects, photos, receipts, local accounts and settings. Export a backup or sync your data first if you need it. Data on your PC is not touched.

1. Export any phone-only data you need (Transfer & backup) before you start.
2. Uninstall the old **L4NTrak 4.0.0** app from the phone. This removes its local data.
3. Copy `L4NTrak_5.1.2_Android.apk` to the phone and open it. Allow install from this file source when asked.
4. Open the app and set up or sign in with your account again. Import a backup, or pair and sync from your PC.
5. New certificate SHA-256: `BA:28:B3:34:53:BC:1F:65:D1:69:A1:2C:CF:3F:CE:33:BA:1E:AC:09:22:DB:49:A4:C4:CA:CD:28:3D:E9:B8:F0`.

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

## What is new in 5.1.2

- **Night Run** identity: graphite cockpit surfaces, one warm amber accent, soft glass panels, subtle grain and a separately designed light theme. Bundled Inter, Space Grotesk and Saira Condensed fonts work offline.
- Vector artwork, bundled offline: the night-road hero, garage bay, empty bay, photos empty state and other scenes are original Night Run vector art. The old WebP files stay on disk only. Vector icons, the Trak avatar with idle, listening, thinking, speaking and muted states, frames and the other empty-state scenes stay sharp at any size. A dark map style matches the theme.
- Plain page headings, a flat sidebar, full-width Maps, a compact Live hub, the vector Garage cards, plain Recent changes labels and the phone chat clearance from 5.1.0 and 5.1.1 stay in 5.1.2.

## Updates and checksums

- The app checks `releases/latest.json` in this public repository and verifies every part and the full installer checksum before installing.
- Compare a downloaded file with `SHA256SUMS.txt` if you want to check it yourself.
- Android 5.1.2 is included. Android 4.0.0 devices are not offered an in-place update because the signing key changed; uninstall the old app (this removes phone data) and install 5.1.2 fresh.

## Limits

- Road directions have no live traffic; offline maps depend on downloaded map packs.
- Freebuff is a cloud service. Without a network connection use local, paired or offline AI.
- Speech voice quality depends on `espeak-ng` on Linux or the browser voices on Windows.
- Physical GPS, phone radio and microphone quality still need checks on real hardware.
