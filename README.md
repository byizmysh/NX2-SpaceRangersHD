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

## License

[GNU GPL v2 or later](LICENSE) (`GPL-2.0-or-later`) covers the original NX2 contributions, including the Switch 2 changes, installer, tests and documentation. The [upstream MIT grant](licenses/FPC-port-MIT.txt) and other third-party licenses remain in effect. The original game, recovered code and Steam data remain subject to their own terms. See [what the license covers](LICENSING.md).

## Authors

This unofficial port builds on the work of the following programmers and projects. The game developers and publisher are independent of NX2.

| Contribution | Authors |
| --- | --- |
| [NX2-SpaceRangersHD](https://github.com/byizmysh/NX2-SpaceRangersHD) for Switch 2, installer and release tools | [byizmysh](https://github.com/byizmysh), with assistance from OpenAI Codex |
| [Space Rangers 2 programming](https://www.mobygames.com/game/19891/space-rangers-2-dominators/credits/windows/) | Alexey Dubovoy, Dmitri Gusarov, Alexander Parshin and Alexander Sieberg of Elemental Games |
| [Reboot programming](https://www.mobygames.com/game/94269/space-rangers-hd-a-war-apart/credits/windows/) | CheatRanger, Alexey Dubovoy and Viktor Vasilyev (Gummy Bear) |
| [HD programming](https://www.mobygames.com/game/94269/space-rangers-hd-a-war-apart/credits/windows/) | Alexey Bondarchuk, Sergey Berezhnoy, Dmitry Ivanushkin, Ivan Pashenko and Konstantin Savenkov. The game credits include SNK Games, Elemental Games and Katauri Interactive. |
| [Delphi source recovery](https://github.com/pakompom/SpaceRangersHD_decomp/tree/cd488c5be075beec9e97e54c2dd92a7ff8e5b1a7), [Free Pascal port](https://github.com/pakompom/SpaceRangersHD_FPC/tree/eab557a7544925639817cb74ff496639aacc560e), [Switch compiler target](https://github.com/pakompom/fpc_sr/blob/0a7d3cea8ac9aa9ac69fa18b6ee91cd7e36bb0ff/PORT.md) and [OKGF](https://github.com/pakompom/okgf) | [pakompom](https://github.com/pakompom) and the Space Rangers HD FPC and OKGF contributors. Dmitrii ([YOZH3G](https://github.com/YOZH3G)) contributed the upstream iOS build. |
| Fixes incorporated by the FPC port | [giantplaceholder](https://github.com/giantplaceholder/spacerangershd-fpc-fixes) and [rushellxyz](https://github.com/rushellxyz/SpaceRangersHD_FPC) |
| [MatrixGame](https://github.com/pakompom/MatrixGame) planetary battles | Elemental Games, Katauri Interactive and CHK-Games. The [engine history](https://github.com/pakompom/MatrixGame/graphs/contributors) credits Sergei Osminin (murgesku), vladislavrv (Vlad Reutski), [Vladyslav Reutskyi](https://github.com/pakompom/MatrixGame/commit/b14ac46796a61f8d34cc8eed04c18204e216f275), exweilt, Uladzislau Nikalayevich (TheNormalnij) and pakompom. |
| Script compatibility references | [KIaxons](https://github.com/KIaxons/Utility-Functions-Pack) for Utility Functions Pack. uhanich, 100kg and Klaxons for ExpAutoSearch. |
| [libounce](https://github.com/ouncebrew/libounce) and [libnx](https://github.com/switchbrew/libnx) | Eren Doğan (kurumuz), TheAJLive, souldbminerr, yellows8, fincs, SciresM and the contributors listed below |
| [OunceVK](https://github.com/ouncebrew/ouncevk/tree/97d70925dcd8ccab07f308e9dfd0ee5812e4a01c) and Mesa | Eren Doğan (kurumuz), Craig Carnell (cscd98), wowilookgood, Eric Engestrom (1ace) and the Mesa, NVK, NAK, Zink and EGL teams |
| [Sokol](https://github.com/floooh/sokol) and [SDL2](https://github.com/libsdl-org/SDL/tree/release-2.28.5) | Andre Weissflog (floooh), Sam Lantinga and their respective contributors. Cpasjuste, fincs and Dave Murphy (WinterMute) contributed to the devkitPro SDL2 port. |
| Memory allocation and toolchain | Daan Leijen and Microsoft for [mimalloc](https://github.com/microsoft/mimalloc), the Free Pascal Development Team, devkitPro, GCC, newlib and LLVM contributors |

The lists below credit people named in source headers, project histories and release credits. They include upstream work on other platforms. Some libraries credit a team collectively, and build records cannot identify the author of every linked routine. The [notice index](licenses/NOTICE.md) gives the source versions and copyright notices.

<details>
<summary>Audio, video, images and compression</summary>

- [Ogg](https://github.com/xiph/ogg/blob/v1.3.4/AUTHORS) and [Vorbis](https://github.com/xiph/vorbis/blob/v1.3.7/AUTHORS) credit Monty, Greg Maxwell, Ralph Giles, Cristian Adam, Tim Terriberry and the Xiph.Org Foundation. Jutta Degener and Carsten Bormann wrote routines used in [Vorbis LPC](licenses/libvorbis-lpc.txt).
- The [Xvid 1.3.7](https://downloads.xvid.com/downloads/xvidcore-1.3.7.tar.bz2) core credits Christoph Lampert, Michael Militzer, Peter Ross, Edouard Gomez, Radoslaw Czyz, Pascal Massimino (Skal), Benjamin Herrenschmidt, Christoph Kuehnel, Daniel Smith, Dirk Knop, Guillaume Morin, MinChen and Christoph Nägeli. Source notices also credit Benjamin Lambert, Michael Niedermayer, Johannes Reinhardt, Michel Lespinasse, Aaron Holtzman and Xvid Solutions GmbH.
- The [Independent JPEG Group](licenses/README.ijg) credits Thomas G. Lane, Guido Vollbeding, Philip Gladstone, Bill Allombert, Jim Boucher, Lee Crocker, Bob Friesenhahn, Ben Jackson, Julian Minguillon, Luis Ortiz, George Phillips, Davide Rossi and Ge' Weijers.
- [libjpeg-turbo](https://github.com/libjpeg-turbo/libjpeg-turbo/tree/2.1.2) includes work by D. R. Commander, Viktor Szathmáry, MIYASAKA Masaru, Pierre Ossman, Matthieu Darbois, Matthias Räncker, Siarhei Siamashka, Ragesh Radhakrishnan and contributors from Arm, Google, Linaro and Nokia.
- The [PNG Reference Library](https://github.com/pnggroup/libpng/blob/v1.6.48/AUTHORS) credits Adam Richter, Andreas Dilger, Chris Blume, Cosmin Truta, Dan Field, Dave Martindale, Eric S. Raymond, Gilles Vollant, Glenn Randers-Pehrson, Greg Roelofs, GuXiWei, Guy Eric Schalnat, James Yu, JinBo, John Bowler, Kevin Bracey, Leon Scroggins III, Lucas Chollet, Magnus Holmgren, Mandar Sahastrabuddhe, Mans Rullgard, Matt Sarett, Mike Klein, Pascal Massimino, Paul Schmidt, Philippe Antoine, Qiang Zhou, Richard Townsend, Sam Bushell, Sami Boukortt, Samuel Williams, Simon-Pierre Cadieux, Tim Wegner, Tom Lane, Tom Tanner, Vadim Barkov, Wan-Teh Chang, Willem van Schaik, ZhangLixia, Zhijie Liang and Zixu Wang. Its notices also name Group 42, Apple, Arm, Google and Loongson Technology.
- [zlib](licenses/zlib.txt) credits Jean-loup Gailly and Mark Adler. [paszlib](licenses/paszlib.txt) credits Jacques Nomssi Nzali, with contributions to the package from Gilles Vollant, Daniel Mantione and the Free Pascal team.

</details>

<details>
<summary>Switch libraries and graphics drivers</summary>

[libounce and inherited libnx history](https://github.com/ouncebrew/libounce/graphs/contributors) and SDK headers credit 3096, 3Daniel, AcK77, Adubbz, andoma, aveao, averne, Behemoth, cathery, Cpasjuste, CrossVR, cscd98, CTCaer, DarkMatterCore, encounter, endrift, exelix, exelix11, f-gillmann, fincs, friedkeenan, gdkchan, german77, Ghabry, hexkyz, HookedBehemoth, Hydr8gon, IrneRacoonovich, ITotalJustice, jaames, jakibaki, jarulo, joel16, kbhomes, Kevoot, klockee, kurumuz, leo60228, liamadvance, liamwhite, Lightos1, lioncash, masagrator, mdbell, mologie, Morph1984, mtheall, natinusala, ndeadly, nnsee, notaz, ogniK5377, p-sam, PalindromicBreadLoaf, pixel-stuck, plutoo, plutooo, Polytoo, profi200, rajkosto, RamboGlaz, Random06457, Rix565, roblabla, rsn8887, SamoZ256, SciresM, shadowninja108, shchmue, shibboleet, shibbs, shinyquagsire23, SocraticBliss, souldbminerr, Stary2001, StuntHacks, tatehaga, tesnos6921, TheAJLive, Thealexbarney, thedax, ThisALV, Thog, Thomas Guillemard, Tim Gates, TotalJustice, TurtleP, TuxSH, WerWolv, WinterMute, wowilookgood, XITRIX, XorTroll, XProger, yellows8, Yordrar, ZachyCatGames and zhuowei.

[OunceVK](https://github.com/ouncebrew/ouncevk/graphs/contributors) builds on [Mesa](https://gitlab.freedesktop.org/mesa/mesa). EGL, Zink, NVK and NAK source headers credit Brian Paul, Chia-I Wu, Kyle Brenneman, Marek Olšák, Hoe Hao Cheng, Mike Blumenkrantz, Mel Henning and Autumn Ashton, alongside the OunceVK and Mesa teams. See the [component notices](licenses/Mesa-components.txt) for copyright holders and the [pinned source tree](https://github.com/ouncebrew/ouncevk/tree/97d70925dcd8ccab07f308e9dfd0ee5812e4a01c/src) for individual file histories.

The tested SDK came from [Olmectron's nx2-relink](https://github.com/Olmectron/nx2-relink) distribution. The build uses the devkitPro toolchain directly.

</details>

<details>
<summary>Sokol and SDL contributors</summary>

The [sokol_gfx.h history](https://github.com/floooh/sokol/commits/6658226af31cb10cc5857b188a10925a30409350/sokol_gfx.h) credits Alberto Fustinoni (AnthroHeader), Amer Koleci (amerkoleci), Andre Weissflog (floooh), Anthony-Umfer, Anton Semenov (allcreater), Borislav Stanimirov (iboB), Bruce Mitchener (waywardmonkeys), Cedric Hutchings (cedric-h), Christian Nieves (squk), Daniel Hooper (danielchasehooper), Daniel Ludwig (code-disaster), datalus, Dirk Stolle (striezel), Eduardo Bart (edubart), etherbound-dev, Garett Bass, ikrima, jakubtomsu, James Van-As (staminajim), Javier Edo, jdah, Julianiolo, kcbanner, Larpon, Luigi Rosso (luigi-rosso), luzpaz, Manuel Floruß (Manuzor), Martin Cohen (martincohen), Michael Palomas (mpalomas), Mohammed Alfayez (AlfayezDev), munrocket, nathan, nihiL7331, nmr8acme, Oliver Collyer (oviano), Rahul Sinha (rahulsenna), RandyGaul, Reuben Dunnington (rdunnington), Sebastien de Graffenried (Seb-degraff), septag, Sergey Romanenko (purpln), spaceface (spaceface777), Stian H. Johannesen (stianhj), Thomas Stehle (DctrNoob), Tim Gates, Tim Čas (darkuranium), Tom Hulton-Harrop (pr0g), Tomáš Andrle (tomasandrle), toyboot4e, Valentyn Ivanov, Wael El Oraiby (eloraiby) and Zephyr Lykos (mochaaP).

[SDL 2.28.5](https://github.com/libsdl-org/SDL/blob/release-2.28.5/CREDITS.txt) acknowledges Sam Lantinga, Ryan Gordon, Gabriel Jacobo, Philipp Wiesemann, Andreas Schiffler, Mike Sartain, Alfred Reynolds, Jørgen Tjernø, Pierre-Loup Griffais, Julian Winter, Sheena Smith, Paul Hunkin, Eli Gottlieb, Jim Grandpre, Edgar “bobbens” Simo, Aaron Wishnick, Holmes Futrell, Jon Atkins, Cliff Matthews and Loki Software. These credits include testing, documentation and platform work. The SDL sources also name Adrien Descamps, Christopher Tate, Owen Smith and Valve.

</details>

<details>
<summary>Free Pascal and native runtimes</summary>

- The [Free Pascal runtime](https://github.com/pakompom/fpc_sr/tree/0a7d3cea8ac9aa9ac69fa18b6ee91cd7e36bb0ff/rtl) credits Florian Klämpfl, Michael Van Canneyt, Peter Vreman, Jonas Maebe, Marco van de Voort, Sven Barth, Giulio Bernardi, Carl-Eric Codere, Tomas Hajny, Paul Ishenin, Maciej Izak, Max Nazhalov, Micha Nelissen, Jean Philippe Odent, Inoussa Ouedraogo, Olle Raab, Thomas Schatzl, Gertjan Schouten and the Free Pascal Development Team. Math routines and tables include credits to Wolfgang Ehrhardt, Rich Felker, the musl contributors, Sun Microsystems and Fred Fish.
- [devkitPro](https://github.com/devkitPro), the [GCC developers](https://gcc.gnu.org/onlinedocs/gcc/Contributors.html), the Free Software Foundation, the [LLVM project](https://github.com/llvm/llvm-project) and the [newlib contributors](licenses/newlib.txt) provide the toolchain and native runtime. The newlib file lists individual authors and organizations by component and target.
- Across its supported targets, newlib credits David M. Gay, Hans-Peter Nilsson, Stephane Carrez, Christopher G. Demetriou, Alexey Zelkin, Andrey A. Chernov, S. L. Moshier, Todd C. Miller, DJ Delorie, Xavier Leroy, Henry Spencer, Mike Barcroft, Konstantin Chuguev, Artem Bityuckiy, Alex Tatmanjants, M. Warner Losh, Daniel Eischen, Jon Beniston, Ed Schouten, John Baldwin, Jeffrey Roberson, Michael R. Neilly, Dimitar Dimitrov, Andrew Turner, David Schultz, Peter Wemm and Steven G. Kargl.

</details>
