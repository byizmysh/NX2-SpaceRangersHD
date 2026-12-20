#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Prepare your own Steam copy of Space Rangers HD for Switch 2. Requires Python 3.9 or later."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import re
import tempfile

HERE = Path(__file__).resolve().parent
NAME = 'Space Rangers HD A War Apart'
BASE = Path('switch/SpaceRangersHD')
BLOCK = 2 ** 20


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(BLOCK), b''):
            h.update(chunk)
    return h.hexdigest()


def steam_path():
    roots = [Path.home()/p for p in ('.local/share/Steam', '.steam/steam',
             '.var/app/com.valvesoftware.Steam/.local/share/Steam','Library/Application Support/Steam')]
    if sys.platform == 'win32':
        for env in ('ProgramFiles(x86)','ProgramFiles'):
            if os.environ.get(env):
                roots.append(Path(os.environ[env]) / 'Steam')
    for root in list(roots):
        config=root/'steamapps/libraryfolders.vdf'
        if config.is_file():
            for value in re.findall(r'"path"\s*"([^"]+)"',config.read_text(encoding="utf-8",errors="replace")):
                roots.append(Path(value.replace(chr(92)*2,chr(92))))
    for root in roots:
        path = root / 'steamapps/common' / NAME
        if (path / 'DATA/common.pkg').is_file():
            return path
    raise ValueError('Steam installation not found. Use --game "/path/to/game" to select the folder containing DATA and CFG.')


def check_path(root, rel):
    if rel.is_absolute() or '..' in rel.parts or not rel.parts:
        raise ValueError(f'Invalid path {rel}')
    path = root
    for part in rel.parts:
        path /= part
        if path.is_symlink():
            raise ValueError(f'Destination contains a symbolic link at {path}')
    return path


def copy_checked(source, target, expected):
    target.parent.mkdir(parents=True, exist_ok=True)
    name = None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, prefix='.sr-', delete=False) as tmp:
            name = Path(tmp.name)
            with source.open('rb') as f:
                shutil.copyfileobj(f, tmp, BLOCK)
            tmp.flush()
            os.fsync(tmp.fileno())
        if digest(Path(name)) != expected:
            raise OSError(f'Checksum mismatch after copying {target.name}')
        if target.exists() or target.is_symlink():
            raise OSError(f'A file already exists at {target}')
        name.rename(target)
    finally:
        if name is not None:
            name.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', nargs='?', type=Path, help='Existing staging directory or SD card root')
    parser.add_argument('--game', type=Path, help='Steam game directory containing DATA and CFG')
    parser.add_argument('--verify', action='store_true', help='Verify an installation without writing files or requiring Steam')
    parser.add_argument('--language', choices=['russian','english'], default='russian',
                        help='Initial language for a new profile (default Russian)')
    a = parser.parse_args()
    if a.verify and not a.destination:
        parser.error('--verify requires the directory containing switch/')
    dest = a.destination.expanduser().resolve(strict=True) if a.destination else None
    if dest and not dest.is_dir():
        raise ValueError('The destination must be a directory')
    src = None if a.verify else (a.game or steam_path()).expanduser().resolve(strict=True)
    if src and dest and (dest == src or src in dest.parents):
        raise ValueError('Choose a directory outside the Steam installation')
    manifest = json.loads((HERE / 'steam-214730.json').read_text(encoding='utf-8'))
    plan = []
    for item, (size, sha) in manifest['files'].items():
        rel = Path(item)
        if rel.is_absolute() or '..' in rel.parts or not rel.parts:
            raise ValueError(f'Invalid manifest entry {item}')
        plan.append((src / rel if src else None, BASE / 'game' / rel, size, sha))
    rel = BASE / 'SpaceRangersHD.nro'
    file = HERE / rel
    size, sha = json.loads((HERE / 'nro.json').read_text(encoding='utf-8'))[rel.name]
    if not a.verify and not file.is_file():
        raise ValueError('Extract the release ZIP that includes switch/SpaceRangersHD/SpaceRangersHD.nro.')
    plan.append((file, rel, size, sha))
    print(f"Steam 214730, build {manifest['build']}. Checking SHA-256 for {len(plan)} files...",flush=True)
    todo, errors = [], []
    for source, rel, size, sha in plan:
        target = check_path(dest, rel) if dest else None
        if target and target.exists():
            if not target.is_file() or target.stat().st_size != size or digest(target) != sha:
                errors.append(f'A different file already exists at {target}')
            continue
        if a.verify:
            errors.append(f'Missing file {target}')
            continue
        if not source.is_file() or source.stat().st_size != size or digest(source) != sha:
            errors.append(f'Missing file or unexpected version at {source}')
        elif dest:
            todo.append((source, target, size, sha))
    if errors:
        raise ValueError('\n'.join(errors) + '\nNo files were written. Use an empty destination and unmodified files from the supported Steam build.')
    total = sum(v[2] for v in plan)
    if not dest or a.verify:
        print(f'Verified {total:,} bytes. No files were written.')
        return
    lang = check_path(dest, BASE / 'user/Lang.txt')
    if lang.exists() and not lang.is_file():
        raise ValueError('Expected a language file at ' + str(lang))
    required = sum(v[2] for v in todo)
    if todo and shutil.disk_usage(dest).free < required + 8*BLOCK:
        raise OSError(f'Insufficient space. The new files require {required:,} bytes and 8 MiB of free space.')
    # Publish the application only after checking the data. A retry skips identical files.
    for i, (source, target, size, sha) in enumerate(todo,1):
        print(f'[{i}/{len(todo)}] {target.relative_to(dest)}',flush=True)
        copy_checked(source, target, sha)
    if not lang.exists():
        lang.parent.mkdir(parents=True, exist_ok=True)
        with lang.open('x',encoding='ascii',newline='\n') as f:
            f.write('Lang=' + a.language + '\n')
    print(f'Ready. Launch {dest / BASE / "SpaceRangersHD.nro"}')
    print(f'Copied {len(todo)} files. Existing saves and language settings were preserved.')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        sys.exit(f'Setup stopped. {exc}')
