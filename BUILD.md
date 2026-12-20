# Building NX2-SpaceRangetsHD 0.5

This repository ships a patch against pinned upstream sources. You can build the application without game data. Running the game and testing its data archives require your own Steam files.

## Source and dependencies

| Component | Purpose |
|---|---|
| [SpaceRangersHD_FPC at eab557a](https://github.com/pakompom/SpaceRangersHD_FPC/tree/eab557a7544925639817cb74ff496639aacc560e) | Base game port and hosted MatrixGame code |
| [fpc_sr at 0a7d3ce](https://github.com/pakompom/fpc_sr/tree/0a7d3cea8ac9aa9ac69fa18b6ee91cd7e36bb0ff) | Free Pascal 3.3.1 with the Switch target |
| [libounce](https://github.com/ouncebrew/libounce) and [OunceVK](https://github.com/ouncebrew/ouncevk) | Startup, storage, HID, EGL and GPU access |
| SDL 2.28.5, Sokol and MatrixGame | Window, input, audio, rendering and planetary battles |
| Ogg, Vorbis, Xvid 1.3.7, libjpeg-turbo, libpng, zlib and paszlib | Media codecs and archives |

[rebuild.sh](build/rebuild.sh) contains the full upstream commit IDs, download URLs and SHA-256 checksums. See [third-party notices](licenses/NOTICE.md) for attribution and licensing.

## Requirements

Use a Linux x86-64 build host with Python 3.12 or later, GCC and G++ with C++20 support, Clang and LLVM, GNU Make, CMake, Ninja, curl, tar, bsdtar, patch, sha256sum and zlib development headers. The tested host used Clang 22.1.8 and devkitA64 GCC 15.2.0.

Install a devkitPro toolchain with libounce and the Switch 2 port libraries. The tested environment used the devkitPro directory from nx2-relink-0.1.12. The build does not invoke its relinker. Check [sdk.sh](build/sdk.sh) for the full file list. The SDK root must contain these paths among others.

```text
devkitA64/bin/aarch64-none-elf-gcc
tools/bin/elf2nro
tools/bin/nacptool
libounce/switch.specs
libounce/cmake/Switch2.cmake
libounce/lib/libounce.a
portlibs/switch2/lib/libouncevk-gl.a
portlibs/switch/include/SDL2/
```

## Build

Start in the repository root. Set `sdk` to the actual devkitPro directory. Use a fresh build directory whose full path has no spaces. Run the following commands in the same shell.

```bash
repo="$PWD"
sdk="/path/to/devkitpro"
mkdir ../nx2-srhd-build
cd ../nx2-srhd-build
bash "$repo/build/rebuild.sh" "$sdk"
```

The script verifies downloaded archives, extracts the Free Pascal 3.2.2 bootstrap compiler locally, applies [the Switch 2 patch](build/switch2.patch) and copies the launcher artwork. It copies required SDK libraries into the build directory and links the devkitA64 and tools directories. It leaves the system compiler and SDK unchanged.

The save tests deliberately trigger ENOENT and ENOSPC. The successful run ends with an ELF and NRO verification report.

Find the application in `port/.local/switch-aarch64/release-matrix/bin/Rangers.nro`. Name it `SpaceRangersHD.nro` when installing manually. Keep the matching `Rangers.elf` and `Rangers.map` for crash diagnostics. These files are specific to one build.

## Verify the build

The first command below sets the toolchain paths for this shell. The second verifies ARM64, static linkage, NRO segments, the launch icon, the title, version 0.5 and the save handler. It also checks the build ID against the ELF file.

```bash
. "$repo/build/env.sh"
(cd port && python3 "$repo/build/verify.py") > current-build.txt
cat current-build.txt
```

To test an installation, replace `/path/to/Ready` with the directory containing `switch/SpaceRangersHD/game`.

```bash
bash "$repo/build/check-data.sh" "$PWD/port" "/path/to/Ready"
```

The tests use a temporary profile, simulate a failed status check on the mounted robot archive and read all 20 PKG archives. The published results are in [verification.txt](build/verification.txt) and [data-check.txt](build/data-check.txt). These host checks do not replace a console play test.

## Package the application

Run this from the build directory after producing `current-build.txt` above.

```bash
python3 "$repo/build/package.py" \
  port/.local/switch-aarch64/release-matrix/bin/Rangers.nro \
  ./dist --report current-build.txt
```

The output is `dist/NX2-SpaceRangetsHD-v0.5.zip` and its `.zip.sha256` file. The packager uses an explicit list of files. It checks the NRO header, build ID, checksum, icon and version. The report and NRO manifest inside the ZIP reflect your build. A fresh build can have a different ELF build ID and SHA-256 even with identical game code. Omit `--report` only when packaging the exact binary matching the repository manifest.

To verify a release archive on Linux, open its output folder and run

```bash
sha256sum -c NX2-SpaceRangetsHD-v0.5.zip.sha256
```

Keep Steam content, saves, device logs and private settings out of source control and release uploads.
