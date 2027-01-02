# L4NTrak 5.1.3 "Night Run" — Feature and Test Report

Date: 2027-01-02. Build: 5.1.3. Platforms in this release: Windows x64, Linux Mint/Debian and Android 5.1.3.

## Summary

5.1.3 fixes the Android setup blocker and the remaining phone layout issue, and keeps all 5.1.2, 5.1.1 and 5.1.0 work: every feature, route, data structure, theme (dark, light, AMOLED, high contrast), offline asset, security header and update-feed contract. A migration now repairs legacy vehicle specification rows that store a number as text. It is additive and keeps the vehicle name, notes and all other records. Rollback to 5.1.2 is safe.

Published at <https://github.com/Modzwastaken/l4ntrak-downloads/releases/tag/v5.1.3> by the repository's `publish-release.yml` workflow, which verifies the update feed, rebuilds all installers from the parts, uploads them, and compares anonymous downloads byte for byte.

## Android 5.1.3 build

- Built from the 5.1.3 source with JDK 17 (Temurin 17.0.21.1), Android SDK platform 35 and build-tools 35.0.0. Version `5.1.3` (`versionCode` 513). The WebView allowlist, MIME types, `L4NTrak/5.1.3` User-Agent strings and version fields are updated.
- Same release key as 5.1.2: alias `lancer-release`, RSA 4096-bit, PKCS#12. Certificate DN `CN=L4NTrak Release, OU=Android, O=L4NTrak, C=US`. Certificate SHA-256 `BA:28:B3:34:53:BC:1F:65:D1:69:A1:2C:CF:3F:CE:33:BA:1E:AC:09:22:DB:49:A4:C4:CA:CD:28:3D:E9:B8:F0`. No new key was made. The keystore and its password stay in the private workspace `android_signing/` folder, outside both Git repositories, all release assets, bundles and logs.
- APK: `L4NTrak_5.1.3_Android.apk`, 89,927,990 bytes, SHA-256 `52ce3db6c8209b93b7b6ca74998f8f38dccd1b1192419606bbeaf9fcfe4aca6a`. The public feed stores it in 22 parts of 4 MiB.
- Signature and package checks: `apksigner verify --verbose --print-certs` reports one signer and APK Signature Scheme v2 and v3. The certificate SHA-256 matches the key above. `zipalign -c -P 16 4` passes. `aapt2 dump badging` shows package `local.lancer.project`, versionCode `513`, versionName `5.1.3`, minSdk 26, targetSdk 35. `check_webview_package.py` confirms all 50 entry scripts exist in the APK and compiled dex. All 75 files under `assets/www` are byte-identical to `src/L4NTrak/app/static`. Ten native libraries are packaged. Zip integrity and entry checks pass.
- Permissions: identical to Android 4.0.0 and 5.1.2. The APK declares `RECORD_AUDIO`, `INTERNET`, `ACCESS_WIFI_STATE`, `CHANGE_WIFI_MULTICAST_STATE`, `ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION`, `REQUEST_INSTALL_PACKAGES`, `BLUETOOTH` (maxSdk 30), `BLUETOOTH_CONNECT`, `BLUETOOTH_ADMIN` (maxSdk 30), `BLUETOOTH_SCAN` and `BLUETOOTH_ADVERTISE`. No permission was added or removed. `android.permission.INTERNET` is present and is used by maps, cameras, update checks, cloud AI and device sync.
- Upgrade path: Android 5.1.2 can update in place to 5.1.3 because both use the same `lancer-release` key. Android 4.0.0 cannot update in place because its signing certificate is different. Android 4.0.0 users must uninstall the old app, which removes all local phone data (projects, photos, receipts, local accounts and settings), then install 5.1.3 fresh. `latest.json` notes, release notes, README and Quick Start state this clearly.
- Android checks: the Android bridge workflow (`tools/android_test/tests/android_ui.mjs`, adapted for 5.1.2) passes all functional steps at 390 × 844: persistence and restart, zero quote, chat, saved calculations, 3D/Aero and GLB export, map modes, wireless fleet import, backup adapter and retained roadmap. `PHONE_OVERFLOW_SUMMARY []` at 390 × 844: Assistant no longer overflows horizontally (`#check-evidence` right edge is inside the 390 px screen and the document width is 390 px). A focused UI check loads a legacy profile with the vehicle spec row Odometer `"204,873"` and `value_type: "number"` and setup incomplete. It taps **Finish setup**, then confirms setup completes, the row is repaired to `204873` with `value_type: "number"`, and the field label, evidence and other records are kept. A real-phone install was not possible in this workspace.

## What changed in 5.1.3

1. **Legacy auto-number rows no longer block setup or validation.** `repairAutoValues` in `project-core.js` runs in `L4NCore.upgrade`, in the Android `GarageModel` constructor and in `validateDocument`. The Python backend runs the same repair in the 5.1.3 upgrade step and before validating restored backups. For a row with `value_type: "number"` and a non-numeric value: a string such as `"204,873"` or `"204 873"` becomes the number `204873` when the rest is numeric after removing commas and spaces; other text stays as the same text and `value_type` changes to `"text"`; an empty string becomes `null`. Other records, notes and evidence are kept.
2. **Record validation errors name the section and field.** Examples: `Current build · Odometer: Value must be a number.`, `Current build · Last reported timing belt: Value must be a date.`, `Build plan · Work package: Work package is required.`, `Places, routes & map notes · GeoJSON geometry: Use valid GeoJSON geometry.` The Android model (`android-model.js`) and Python backend (`model.py`) use the same wording, including row-level checks for maps, parts, cameras, fuel and calculations.
3. **Phone Assistant overflow fixed.** `v7.css` sets `.chat-side` to one column at 800 px and below and lets sidebar buttons wrap. At 390 px `#check-evidence` ends at 205 px, the document width is 390 px and the horizontal overflow is gone.
4. **Android 5.1.3 APK.** The APK is built from the 5.1.3 source, signed with the existing `lancer-release` keystore and published on v5.1.3. Android 4.0.0 needs the uninstall and fresh install warning above; Android 5.1.2 updates in place.

### Verification for 5.1.3

- `node tests/check_setup_repair.mjs`: 3 checks pass. They cover the Android setup completion path with a legacy Odometer `"204,873"` number row, the named JavaScript validation errors, and the Python migration plus named validation errors.
- `node tests/check_ui.mjs`: 32 checks pass (version strings updated to 5.1.3).
- `node --check` on changed JS files and `python3 -m py_compile` on changed Python files pass.
- Android bridge workflow `tools/android_test/tests/android_ui.mjs` passes with no phone overflow at 390 × 844. Focused UI check `tools/android_test/tests/setup_repair_ui.mjs` passes: Finish setup completes and repairs the legacy row.
- APK checks: signature v2 and v3, one signer, certificate SHA-256 `ba28b33453bc1f65d169a12ccf3fce33ba1eac0922db49a4c4cacd283de9b8f0`, zipalign pass, versionCode 513, versionName 5.1.3, 12 unchanged permissions, 50 entry scripts, 75 web assets byte-identical, 10 native libraries, no keystore or password entries.
- Release checks: `packaging/verify_release.py` assembles the Windows, Linux and Android assets from the feed parts, checks every size and SHA-256, and the publish workflow compares anonymous release downloads byte for byte.
- Secret scan over source, release parts, manifest and `repo`: no keystore, password, token or private signing material.

## Files and checks

Installer SHA-256 values are in [releases/latest.json](releases/latest.json). Screenshots of the 5.1.3 screens (dark, light, AMOLED, high contrast, phone and setup) are in [releases/5.1.3/screenshots](releases/5.1.3/screenshots).

Releases are verified and published by `.github/workflows/publish-release.yml`. People using L4NTrak do not need a GitHub account.

## Open items

- Android device checks: installing on a real Android phone, the uninstall/install flow from 4.0.0, the in-place update from 5.1.2, runtime permission prompts and the in-app update path still need a physical device. No emulator was available here.
- Permission expectation: the earlier request asked to confirm "the only permission is still the internal one with no INTERNET permission". This is not true for 4.0.0, 5.1.2 or 5.1.3: all declare 12 permissions including `android.permission.INTERNET`. Permissions were kept unchanged so existing features keep working.
- Keystore backup: the keystore and password are still in the private workspace `android_signing/` folder outside Git. Cole must copy them to private offline storage. If that copy is lost, future Android updates cannot keep the same signing key.
- Windows, real-device GPS, Bluetooth and phone microphone checks still need physical hardware.
