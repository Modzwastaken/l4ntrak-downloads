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

Release 5.1.1 is desktop only: the feed has `windows` and `linux` assets and no `android` asset.
Android 4.0.0 stays on its own tag. Only the owner publishing the app needs GitHub sign-in; people using
L4NTrak do not.
