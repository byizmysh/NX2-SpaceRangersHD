# NX2-SpaceRangersHD

An unofficial ARM64 port of [Space Rangers HD: A War Apart](https://store.steampowered.com/app/214730/) for Nintendo Switch 2. The campaign and MatrixGame planetary battles run on the console. The port uses [SpaceRangersHD_FPC](https://github.com/pakompom/SpaceRangersHD_FPC/tree/eab557a7544925639817cb74ff496639aacc560e), libounce and OunceVK.

**[Download version 0.5](https://github.com/byizmysh/NX2-SpaceRangersHD/releases/download/v0.5/NX2-SpaceRangersHD-v0.5.zip)** · [SHA-256](https://github.com/byizmysh/NX2-SpaceRangersHD/releases/download/v0.5/NX2-SpaceRangersHD-v0.5.zip.sha256) · [Release notes](RELEASE.md) · [Updating an existing installation](#updating-an-existing-installation)

The download includes the application and setup tools. **You need the game files from your own Steam installation.** Once you have copied them to the card, you can play without a PC connection.

## Before you start

- **Console** — A Switch 2 with a working homebrew menu that can launch Switch 2 NRO applications built with libounce. Confirm that the menu can browse the card's `switch` folder. This guide assumes you already have that environment.
- **Storage** — The installed game takes about 2.25 GiB. Allow 3 GiB of free space on the card for the game, saves and temporary files. If you stage the installation on a PC, allow another 2.25 GiB there.
- **Game** — A clean copy of Steam app **214730**, build **20648864**. Other builds, the original non-HD edition and modified files have not been tested.
- **Setup tools** — Python 3.9 or later for the automated installer. No additional Python packages are needed. You can also [copy the files manually](#manual-installation).

## Get the release and locate the game

1. Download `NX2-SpaceRangersHD-v0.5.zip` from [Releases](https://github.com/byizmysh/NX2-SpaceRangersHD/releases/tag/v0.5). The automatic GitHub source archives do not include the NRO.
2. To check the download, save the matching `.zip.sha256` file in the same folder. On Linux, run `sha256sum -c NX2-SpaceRangersHD-v0.5.zip.sha256`. In PowerShell, run `Get-FileHash .\NX2-SpaceRangersHD-v0.5.zip -Algorithm SHA256` and compare the hash with the first field in the checksum file.
3. Extract the ZIP to an empty folder outside the Steam library. You should see `prepare.py`, two JSON manifests and `switch/SpaceRangersHD/SpaceRangersHD.nro`.
4. In Steam, open the game's **Properties → Installed Files → Browse**. Locate the folder containing `DATA`, `CFG` and `INSTALL.TXT`. Keep that window open.

## Automatic installation

Open a terminal in the folder where you extracted the release ZIP. The first command checks the Steam installation. The remaining commands create a staging folder called `Ready`, copy the files and verify their SHA-256 hashes. Stop if a command reports an error.

### Windows PowerShell

```powershell
py -3 prepare.py
New-Item -ItemType Directory -Force -Path .\Ready
py -3 prepare.py --language english .\Ready
py -3 prepare.py --verify .\Ready
```

### Linux

```bash
python3 prepare.py
mkdir -p Ready
python3 prepare.py --language english Ready
python3 prepare.py --verify Ready
```

If the installer cannot find Steam, create the `Ready` folder and specify the game directory explicitly. Replace the example path with the folder you found in Steam.

```powershell
py -3 prepare.py --game "D:\SteamLibrary\steamapps\common\Space Rangers HD A War Apart" --language english .\Ready
py -3 prepare.py --verify .\Ready
```

```bash
python3 prepare.py --game "/path/to/Space Rangers HD A War Apart" --language english Ready
python3 prepare.py --verify Ready
```

**Language.** Use `--language russian` for Russian. Omitting the option also selects Russian for a new profile. Existing language settings and saves are preserved.

**Low disk space.** You can use a mounted card's existing root directory in place of `Ready`, for example `E:/` or `/media/user/SD`. Skip the transfer step if you install directly to the card.

The installer checks 36 Steam files and one application. It skips identical files and stops before copying if it finds a version conflict. After a successful check, continue to [transfer and launch](#transfer-and-launch).

## Manual installation

1. Create a folder called `Ready` and copy the extracted `switch` folder into it.
2. Inside `Ready/switch/SpaceRangersHD/`, create two folders alongside the NRO named `game` and `user`.
3. Copy the complete `CFG` and `DATA` directories from the clean Steam installation into `game`. Copy the four text files shown below into the same directory. The [game manifest](steam-214730.json) lists the exact files. Leave Windows executables, DLLs and mods on the PC.
4. Save a plain text file named `user/Lang.txt` with the single line `Lang=english` or `Lang=russian`. Check that your editor has not added a second `.txt` extension.

### Expected layout

```text
Ready/
└── switch/
    └── SpaceRangersHD/
        ├── SpaceRangersHD.nro
        ├── game/
        │   ├── CFG/
        │   │   ├── Main.dat
        │   │   ├── CacheData.dat
        │   │   ├── Rus/
        │   │   └── Eng/
        │   ├── DATA/
        │   │   ├── common.pkg
        │   │   ├── robots.pkg
        │   │   └── … remaining PKG and VDO files
        │   ├── CFG.TXT
        │   ├── INSTALL.TXT
        │   ├── INSTALL_RUSSIAN.TXT
        │   └── INSTALL_ENGLISH.TXT
        └── user/
            └── Lang.txt
```

## Transfer and launch

Close the game before transferring any files. Choose one method.

- **Card reader** — Copy `Ready/switch` to the root of the card. Merge it with the existing `switch` directory. Safely eject the card when copying finishes.
- **FTP** — Start the console's FTP server. On a trusted local network, connect to the displayed address and port. Use binary transfer mode. Upload the contents of `Ready/switch/SpaceRangersHD/` to `/switch/SpaceRangersHD/`. Wait for the queue to finish, check for failed transfers and close the FTP server.

The application path must be `sdmc:/switch/SpaceRangersHD/SpaceRangersHD.nro`. Keep the existing directory name even though the release is called NX2-SpaceRangersHD. Avoid extra `Ready` or `switch/switch` directories. Only the `switch` directory needs to go on the card.

1. Open the homebrew menu and launch **NX2-SpaceRangersHD**. Select a full-memory application mode if your environment offers a choice.
2. Move the pointer with the left stick and press **A** to select a menu item.
3. Open the planetary battle menu and select the training map. Wait for the 3D scene and instructor dialogue, then return to the menu.
4. Start a campaign. Press **+** and save to a new slot. Exit the game, relaunch it and load that slot before relying on the installation for a long campaign.

## Controls

| Input | Action |
|---|---|
| Left stick | Move the cursor. Hold ZL for precision |
| A / B | Left click / right click. Hold A to drag |
| Right stick up or down | Scroll |
| Press the left stick | Toggle the right Joy-Con 2 mouse sensor |
| ZR / R in mouse mode | Left click / right click |
| Press the right stick | Open the on-screen keyboard |
| D-pad | Arrow keys |
| X / Y | Enter / Space |
| + / − | Escape / Tab |
| L / R / ZR in stick mode | Ctrl / Shift / Backspace |

The mouse sensor and on-screen keyboard are experimental. If the sensor is unavailable, use the left stick and A/B.

## Updating an existing installation

1. Close the game. Back up the entire `switch/SpaceRangersHD/user/` directory and the old NRO to your PC.
2. If you have the supported Steam files, replace only `switch/SpaceRangersHD/SpaceRangersHD.nro` with the version in the new ZIP. Leave `game/` and `user/` intact. The optional old `switch/SpaceRangersHD-SDL/SpaceRangersHD-SDL.nro` can be removed. Both old editions used the same profile.
3. To verify a mounted card, run `py -3 prepare.py --verify E:/` or `python3 prepare.py --verify "/path/to/card"` from the extracted release. Verification works without a Steam installation. If the data files differ, prepare a clean copy separately and keep your profile backup.
4. To roll back, restore the previous NRO and, if necessary, the matching profile backup.

## Troubleshooting

| Problem | What to check |
|---|---|
| Application missing from the menu | Check the NRO path, the ZIP you downloaded and your environment's support for Switch 2 homebrew. |
| Checksum mismatch | Check the reported filename, Steam build and installed mods. Back up custom files before restoring a clean installation. |
| `Cannot open` at startup | Check for `game/CFG/Main.dat`, `game/DATA/common.pkg` and `game/DATA/robots.pkg` directly under the application folder. |
| Planetary battle fails to load | Look for `MatrixGame: mounted` with 2,151 entries in `stderr.log` and `MatrixGame first frame presented` in `rangers-fpc.log`. |
| Save fails | Check free space and write access. Back up all of `user/Save/`, including any `.tmp` and `.bak*` files, before trying again. |
| Wrong language | Change the language in settings or edit `user/Lang.txt` while the game is closed. |

**Before restarting after a failure**, copy `stderr.log`, `stdout.log`, `rangers-fpc.log` and any `rangers-fpc.log.1` from `switch/SpaceRangersHD/user/`. Include the release version, the last action you took, handheld or docked mode and relevant log lines in your report. Remove personal data. Keep Steam assets and save files private.

## Compatibility and development

An earlier console build reached the main menu, created a campaign and ran the training battle. The revised save path has been tested on a PC, including a manual save with a Russian title and repeated quick saves. Console save reliability, extended play, sleep and resume, docked play and audio output still need device testing.

[Build instructions](BUILD.md) · [Third-party notices](licenses/NOTICE.md)

## Authors and libraries

- **[pakompom](https://github.com/pakompom)** created the original [Free Pascal port](https://github.com/pakompom/SpaceRangersHD_FPC/tree/eab557a7544925639817cb74ff496639aacc560e) that this Switch 2 version builds on.
- **Dmitri Gusarov** led the design and development of [Space Rangers 2](https://www.mobygames.com/game/19891/space-rangers-2-dominators/credits/windows/) at Elemental Games. Yury Nesterenko wrote the script. Ivan Magazinnikov and Anton Mikhailov led quest writing.
- **SNK Games, Elemental Games and Katauri Interactive** developed [Space Rangers HD](https://store.steampowered.com/app/214730/). Bogdan Lvov directed the HD artwork, Yuri Dzhul designed planetary maps, and Nikita Maloletkov and Denis Liganov created music and sound. [Full game credits](https://www.mobygames.com/game/94269/space-rangers-hd-a-war-apart/credits/windows/)
- **[byizmysh](https://github.com/byizmysh)** adapted the port for Switch 2 and built the installer.

### Libraries

| Library | License |
| --- | --- |
| [libounce](https://github.com/ouncebrew/libounce) (includes [libnx](https://github.com/switchbrew/libnx) code) | [ISC](licenses/libounce-ISC.txt) · [libnx ISC](licenses/libnx-ISC.txt) |
| [OunceVK / Mesa](https://github.com/ouncebrew/ouncevk/tree/97d70925dcd8ccab07f308e9dfd0ee5812e4a01c) | [MIT and component licenses](licenses/mesa-license.rst) |
| [mimalloc](https://github.com/microsoft/mimalloc) · [OKGF](https://github.com/pakompom/okgf) | [MIT](licenses/mimalloc-MIT.txt) · [MIT](licenses/OKGF.txt) |
| [SDL2](https://github.com/libsdl-org/SDL/tree/release-2.28.5) · [Sokol](https://github.com/floooh/sokol) | [zlib](licenses/SDL2.txt) · [zlib](licenses/Sokol.txt) |
| [MatrixGame](https://github.com/pakompom/MatrixGame) · [Xvid](https://downloads.xvid.com/downloads/xvidcore-1.3.7.tar.bz2) | [GPL-2.0-or-later](licenses/MatrixGame.txt) · [GPL-2.0-or-later](licenses/Xvid.txt) |
| [libogg](https://github.com/xiph/ogg/tree/v1.3.4) · [libvorbis](https://github.com/xiph/vorbis/tree/v1.3.7) | [BSD-3-Clause](licenses/libogg.txt) · [BSD-3-Clause](licenses/libvorbis.txt) |
| [libjpeg-turbo](https://github.com/libjpeg-turbo/libjpeg-turbo/tree/2.1.2) | [IJG, BSD-3-Clause and zlib](licenses/libjpeg-turbo.md) |
| [libpng](https://github.com/pnggroup/libpng/tree/v1.6.48) | [PNG Reference Library License v2](licenses/libpng.txt) |
| [zlib](https://github.com/madler/zlib/tree/v1.3.1) · [paszlib](https://github.com/pakompom/fpc_sr/tree/0a7d3cea8ac9aa9ac69fa18b6ee91cd7e36bb0ff/packages/paszlib) | [zlib](licenses/zlib.txt) · [zlib](licenses/paszlib.txt) |
| [Free Pascal RTL](https://github.com/pakompom/fpc_sr/tree/0a7d3cea8ac9aa9ac69fa18b6ee91cd7e36bb0ff/rtl) | [LGPL](licenses/FPC-LGPL.txt) with [linking exception](licenses/FPC-runtime.txt) |
| [newlib](https://github.com/devkitPro/newlib/tree/57bd8e1ade3cf46d2e61a72516ac8bfaf8fdfd62) | [Component licenses](licenses/newlib.txt) |
| [GCC runtime libraries](https://github.com/gcc-mirror/gcc/tree/releases/gcc-15.2.0) | [GPLv3](licenses/GCC-GPL-3.0.txt) with [runtime exception](licenses/GCC-runtime-exception.txt) |
