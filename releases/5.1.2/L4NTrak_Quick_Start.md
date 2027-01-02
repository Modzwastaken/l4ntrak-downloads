# L4NTrak 5.1.2 "Night Run" — Quick Start

L4NTrak is a local multi-vehicle garage app: vehicle records, build plans, receipts, budgets, evidence, maps with guidance, Workshop chat with AI, music controls and encrypted local-device sync.

Version 5.1.2 is a desktop release for **Windows x64** and **Linux Mint/Debian**. There is no Android APK in this release. Android 4.0.0 stays available and remains the latest mobile build.

## Files in this release

| File | Use |
| --- | --- |
| `L4NTrak_5.1.2_Windows_x64.zip` | Windows 10/11 x64 portable edition |
| `L4NTrak_5.1.2_all.deb` | Linux Mint/Debian package (`lancer-garage`) |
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

Install over the existing app to keep your data. Export an account ZIP or project backup before a major update.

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

## New look in 5.1.2

- **Night Run** identity: graphite cockpit surfaces, one warm amber accent, soft glass panels, subtle grain and a separately designed light theme. Bundled Inter, Space Grotesk and Saira Condensed fonts work offline.
- Hybrid artwork, bundled offline: painted Night Run scenes for the night-road hero, the garage bay and the photos empty state, layered over original vector scenes. Vector icons, the Trak avatar with idle, listening, thinking, speaking and muted states, frames and the other empty-state scenes stay sharp at any size. A dark map style matches the theme.
- **About this page** is a small pill on each page. Live project context in Workshop chat is a row of compact chips.

## Updates and checksums

- The app checks `releases/latest.json` in this public repository and verifies every part and the full installer checksum before installing.
- Compare a downloaded file with `SHA256SUMS.txt` if you want to check it yourself.
- Android 4.0.0 devices are not offered 5.1.2 because this release has no Android package.

## Limits

- Road directions have no live traffic; offline maps depend on downloaded map packs.
- Freebuff is a cloud service. Without a network connection use local, paired or offline AI.
- Speech voice quality depends on `espeak-ng` on Linux or the browser voices on Windows.
- Physical GPS, phone radio and microphone quality still need checks on real hardware.
