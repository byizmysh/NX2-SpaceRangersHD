# Third-party notices

[Authors](../README.md#authors) lists the programmers and upstream teams. [Licensing](../LICENSING.md) explains the scope of the GPL grant for the original NX2 contributions. The terms below continue to apply to the respective components.

## Game and port

This independent project uses the reconstructed Delphi source for **Space Rangers HD: A War Apart**. It is unaffiliated with SNK Games, Elemental Games, Katauri Interactive and publisher Fulqrum Publishing.

© 2013 Fulqrum Publishing Ltd. All rights reserved.

© 2024 СНК-Games.

- [SpaceRangersHD_decomp at cd488c5](https://github.com/pakompom/SpaceRangersHD_decomp/tree/cd488c5be075beec9e97e54c2dd92a7ff8e5b1a7) recovered the October 6, 2026 prerelease. Its [rights notice](https://github.com/pakompom/SpaceRangersHD_decomp/blob/cd488c5be075beec9e97e54c2dd92a7ff8e5b1a7/NOTICE.md) excludes the recovered code from the tooling license.
- [SpaceRangersHD_FPC at eab557a](https://github.com/pakompom/SpaceRangersHD_FPC/tree/eab557a7544925639817cb74ff496639aacc560e) supplies the base port. Its [MIT license](FPC-port-MIT.txt) covers its own changes. See the [upstream credits](https://github.com/pakompom/SpaceRangersHD_FPC/blob/eab557a7544925639817cb74ff496639aacc560e/NOTICE.md).
- The base port incorporates selected fixes from [giantplaceholder](https://github.com/giantplaceholder/spacerangershd-fpc-fixes) under [MIT](spacerangershd-fpc-fixes.txt) and [rushellxyz](https://github.com/rushellxyz/SpaceRangersHD_FPC) under the [FPC port's MIT terms](FPC-port-MIT.txt).
- The Pascal compatibility code follows the source and script interface of [KIaxons' Utility Functions Pack 2.2.1](https://github.com/KIaxons/Utility-Functions-Pack/tree/b24d0fd) and the behavior and script interface of ExpAutoSearch by uhanich, 100kg and Klaxons. The Windows DLLs are excluded from the package.
- [OKGF](https://github.com/pakompom/okgf) provides image processing under [MIT](OKGF.txt).
- The hosted [MatrixGame](https://github.com/pakompom/MatrixGame) engine for planetary battles descends from [murgesku/MatrixGame](https://github.com/murgesku/MatrixGame). The [engine sources](https://github.com/pakompom/SpaceRangersHD_FPC/tree/eab557a7544925639817cb74ff496639aacc560e/native/matrix) are distributed under [GPL version 2 or later](MatrixGame.txt). Copyright © 2012 Elemental Games, Katauri Interactive, CHK-Games.

## Switch 2, graphics and sound

| Component | Source and notices |
| --- | --- |
| [libounce](https://github.com/ouncebrew/libounce) | [ISC](libounce-ISC.txt), inherited [libnx ISC](libnx-ISC.txt) and [mimalloc MIT](mimalloc-MIT.txt) |
| [OunceVK and Mesa 26.2.2](https://github.com/ouncebrew/ouncevk/tree/97d70925dcd8ccab07f308e9dfd0ee5812e4a01c) | [Mesa overview](mesa-license.rst), [graphics notices](Mesa-components.txt), [zlib](zlib-license.txt) and [upstream license directory](https://github.com/ouncebrew/ouncevk/tree/97d70925dcd8ccab07f308e9dfd0ee5812e4a01c/licenses) |
| [Sokol graphics](https://github.com/floooh/sokol/blob/6658226af31cb10cc5857b188a10925a30409350/sokol_gfx.h) | [zlib](Sokol.txt). The [modified header](https://github.com/pakompom/SpaceRangersHD_FPC/blob/eab557a7544925639817cb74ff496639aacc560e/vendor/sokol/sokol_gfx.h) lists the changes at the top. |
| [SDL 2.28.5](https://github.com/libsdl-org/SDL/tree/release-2.28.5) | [zlib](SDL2.txt) and the [devkitPro Switch port](https://github.com/devkitPro/pacman-packages/tree/bcdff7a0b99aaca1f5da04a09eb96a74d042163a/switch/SDL2) |
| [libogg 1.3.4](https://github.com/xiph/ogg/tree/v1.3.4) and [libvorbis 1.3.7](https://github.com/xiph/vorbis/tree/v1.3.7) | [Ogg](libogg.txt), [Vorbis](libvorbis.txt) and [LPC routine notices](libvorbis-lpc.txt) |
| [Xvid 1.3.7](https://downloads.xvid.com/downloads/xvidcore-1.3.7.tar.bz2) | [GPL version 2 or later](Xvid.txt) |

## Images and compression

This software is based in part on the work of the Independent JPEG Group.

- [libjpeg-turbo 2.1.2](https://github.com/libjpeg-turbo/libjpeg-turbo/tree/2.1.2) includes the [IJG notice](README.ijg), [libjpeg-turbo licenses](libjpeg-turbo.md) and [Arm Neon notice](libjpeg-turbo-neon.txt).
- [libpng 1.6.48](https://github.com/pnggroup/libpng/tree/v1.6.48) uses the [PNG Reference Library License](libpng.txt).
- [zlib 1.3.1](https://github.com/madler/zlib/tree/v1.3.1) and [paszlib](https://github.com/pakompom/fpc_sr/tree/0a7d3cea8ac9aa9ac69fa18b6ee91cd7e36bb0ff/packages/paszlib) retain the [zlib notice](zlib.txt) and [Pascal package terms](paszlib.txt).

## Runtime and build environment

- [Free Pascal 3.3.1 and the Switch target](https://github.com/pakompom/fpc_sr/blob/0a7d3cea8ac9aa9ac69fa18b6ee91cd7e36bb0ff/PORT.md) provide the compiler and runtime. See the [LGPL](FPC-LGPL.txt), [runtime linking exception](FPC-runtime.txt) and [Unicode and math notices](FPC-supplement.txt).
- The devkitA64 toolchain supplies [newlib 4.6.0](https://github.com/devkitPro/newlib/tree/57bd8e1ade3cf46d2e61a72516ac8bfaf8fdfd62) with its [component notices](newlib.txt). They cover multiple target architectures.
- [GCC 15.2.0](https://github.com/gcc-mirror/gcc/tree/releases/gcc-15.2.0) provides the GCC and C++ runtime libraries. See [GPL version 3](GCC-GPL-3.0.txt) and the [GCC Runtime Library Exception](GCC-runtime-exception.txt) for files carrying that exception.

See the [build guide](../BUILD.md) and [link report](../build/verification.txt) for the source inputs and linked archives.
