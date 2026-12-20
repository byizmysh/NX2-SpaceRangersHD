# Licensing NX2-SpaceRangersHD

## Original NX2 work

Copyright © 2026 byizmysh

**SPDX-License-Identifier: GPL-2.0-or-later**

You may use, copy, modify and redistribute the original work contributed by byizmysh to NX2-SpaceRangersHD under the [GNU General Public License](LICENSE), version 2 or, at your option, any later version published by the Free Software Foundation. This work comes without warranty, including any implied warranty of merchantability or fitness for a particular purpose.

This grant covers the original Switch 2 additions in [switch2.patch](build/switch2.patch), the installer, build and test tools, manifests, documentation and [launcher artwork](ICON.md), to the extent that byizmysh holds the rights. It includes the original NX2 contributions in [version 0.5](https://github.com/byizmysh/NX2-SpaceRangersHD/tree/v0.5). Any permissions previously granted under MIT remain available for the material covered by those grants.

## What comes from other projects

| Material | Terms and source |
| --- | --- |
| SpaceRangersHD_FPC custom changes and adapted fixes | The [upstream MIT grant](licenses/FPC-port-MIT.txt) and [giantplaceholder's notice](licenses/spacerangershd-fpc-fixes.txt) remain in effect. |
| Original game, recovered Delphi code, artwork, audio, scripts and Steam data | The original owners retain their rights. See the [reconstruction project's notice](https://github.com/pakompom/SpaceRangersHD_decomp/blob/cd488c5be075beec9e97e54c2dd92a7ff8e5b1a7/NOTICE.md). Players supply their own game files. |
| MatrixGame and Xvid 1.3.7 | [MatrixGame](licenses/MatrixGame.txt) and [Xvid](licenses/Xvid.txt) are licensed under GPL version 2 or later. |
| Runtime libraries, graphics, codecs and development tools | The individual grants, copyright notices and runtime exceptions are listed in [third-party notices](licenses/NOTICE.md). |

The patch contains context from upstream files. The grant for NX2 additions leaves those lines and all other third-party material under their existing terms. The root license alone does not grant permission to redistribute the entire linked application, the recovered game or the game's assets.

## Source and attribution

The [build guide](BUILD.md) identifies the source revisions and toolchain. The [build script](build/rebuild.sh) verifies the upstream downloads and applies the patch. The [link report](build/verification.txt) identifies the libraries used by the 0.5 binary. See [Authors](README.md#authors) for programming credits.

When sharing a modified version, identify your changes and their dates, retain the applicable notices and provide the corresponding source as required by the licenses. Check the rights for every component before distributing a combined build.
