# Owner publication step

The public repository Modzwastaken/l4ntrak-downloads uses default branch main.
`releases/latest.json` and every listed `.part` file are the update feed; the app verifies each part and
the full installer checksum. Release folders also keep the quick start, feature/test report and
screenshots for direct reading.

The workflow in `.github/workflows/publish-release.yml` runs when `releases/latest.json` (or the
workflow or verifier) changes on main, or by manual dispatch. It verifies and assembles every platform
present in the feed (Windows and Linux are required; Android is optional), builds SHA-256 checksums and
release notes, publishes the GitHub Release for the tag `v<version>`, then downloads each asset signed
out and compares it byte for byte.

Release 5.1.3 has `windows`, `linux` and `android` assets. The Android APK is signed with the same
`lancer-release` key as 5.1.2; the keystore and password stay outside both Git repositories and all release
artifacts. Android 5.1.2 updates in place to 5.1.3. Android 4.0.0 stays on its own tag and cannot update
in place; its users must uninstall the old app (this removes local phone data) and install 5.1.3 fresh.
Only the owner publishing the app needs GitHub sign-in; people using L4NTrak do not.
