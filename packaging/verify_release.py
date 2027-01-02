#!/usr/bin/env python3
"""Assemble the exact, checksum-verified installers from the public update feed."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil

PLATFORM_LABELS = {'android': 'Android', 'linux': 'Linux Mint/Debian', 'windows': 'Windows x64'}
REQUIRED_DOCS = ('L4NTrak_Feature_and_Test_Report.md', 'L4NTrak_Quick_Start.md')


def prepare(root, output):
    manifest = json.loads((root / 'releases/latest.json').read_text())
    version = manifest['version']
    if not re.fullmatch(r'\d+\.\d+\.\d+', version):
        raise ValueError('Invalid release version')
    if (root / 'VERSION').read_text().strip() != version:
        raise ValueError('Source version and update feed disagree')
    assets = manifest.get('assets')
    if not isinstance(assets, dict) or not {'windows', 'linux'} <= set(assets):
        raise ValueError('Desktop releases need windows and linux assets')
    unknown = set(assets) - set(PLATFORM_LABELS)
    if unknown:
        raise ValueError('Unknown platform in manifest: ' + ', '.join(sorted(unknown)))
    release_dir = root / 'releases' / version
    output.mkdir(parents=True, exist_ok=True)

    def source(path):
        candidate = (root / path).resolve()
        if not candidate.is_relative_to(release_dir.resolve()) or not candidate.is_file():
            raise ValueError('Asset path is outside its release directory')
        return candidate

    for platform in ('android', 'linux', 'windows'):
        if platform not in assets:
            continue
        asset = assets[platform]
        target = output / Path(asset['path']).name
        with target.open('wb') as stream:
            if asset.get('parts'):
                for part in asset['parts']:
                    data = source(part['path']).read_bytes()
                    if len(data) != part['size'] or hashlib.sha256(data).hexdigest() != part['sha256']:
                        raise ValueError('Installer part failed verification')
                    stream.write(data)
            else:
                stream.write(source(asset['path']).read_bytes())
        data = target.read_bytes()
        if len(data) != asset['size'] or hashlib.sha256(data).hexdigest() != asset['sha256']:
            raise ValueError('Assembled installer failed verification')
    for name in REQUIRED_DOCS:
        shutil.copyfile(release_dir / name, output / name)
    screenshots = release_dir / 'screenshots'
    if screenshots.is_dir():
        target_dir = output / 'screenshots'
        if target_dir.exists():
            shutil.rmtree(target_dir)
        shutil.copytree(screenshots, target_dir)
    shutil.copyfile(root / 'releases/latest.json', output / f'L4NTrak_{version}_Update_Manifest.json')
    files = sorted(path for path in output.iterdir() if path.is_file())
    (output / 'SHA256SUMS.txt').write_text(''.join(
        f'{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n' for path in files
        if path.name not in ('SHA256SUMS.txt', 'release-notes.md')
    ))
    present = [p for p in ('android', 'windows', 'linux') if p in assets]
    platforms = [PLATFORM_LABELS[p] for p in present]
    included = ['update manifest', 'SHA-256 checksums', 'quick start', 'feature and test report', 'screenshots']
    tail = ('' if 'android' in assets else
            ' Android was not built for this release; Android 4.0.0 remains the newest Android build.')
    if 'android' in assets:
        intro = (f'L4NTrak {version} for {", ".join(platforms)}. Android {version} is signed with the L4NTrak release key. '
                 f'Android 4.0.0 installs cannot update in place because their signing key is different. Uninstall the old app first: the uninstall removes local data on the phone. '
                 f'Install the {version} APK fresh. Android 5.1.2 and newer install over the existing app to keep data. Desktop packages install over the existing app to retain data.')
    else:
        intro = f'L4NTrak {version} for {", ".join(platforms)}. Install over the existing app to retain its data.'
    (output / 'release-notes.md').write_text(
        intro + '\n\n'
        + manifest['notes'] + '\n\n'
        + 'Includes ' + ', '.join(included) + '. '
        + "Source and downloads retain this repository's public visibility. "
        + 'Physical GPS, phone radio, microphone/voice quality and local AI inference still require device checks.'
        + tail + '\n'
    )
    return version


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    print(prepare(args.root.resolve(), args.output_dir.resolve()))
