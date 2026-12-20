#!/bin/bash
# SPDX-License-Identifier: GPL-2.0-or-later
set -eu
D="${1:?devkitPro root required}"
mkdir -p devkitpro
cd devkitpro
for part in devkitA64 tools; do
  if [[ ! -e $part ]]; then ln -s "$D/$part" "$part"; fi
done
mkdir -p libounce/lib portlibs/switch{,2}/lib
cp -a "$D"/{cmake,devkita64.sh,switch2vars.sh,licenses} .
cp -a "$D"/libounce/{cmake,include,licenses,switch*.mk,switch*.specs,switch*.ld,switch2_rules,default_icon.jpg} libounce/
cp -a "$D"/libounce/lib/{libounce.a,libnx.a,libounce_core.a,libounce_malloc.a} libounce/lib/
cp -a "$D"/portlibs/switch2/{include,bin,share} portlibs/switch2/
cp -a "$D"/portlibs/switch2/lib/{*.a,pkgconfig} portlibs/switch2/lib/
cp -a "$D"/portlibs/switch/bin portlibs/switch/
mkdir -p portlibs/switch/include
cp -a "$D"/portlibs/switch/include/{SDL2,jconfig.h,jerror.h,jmorecfg.h,jpeglib.h,turbojpeg.h,libpng16,png*.h,ogg,vorbis,zconf.h,zlib.h} portlibs/switch/include/
cp -a "$D"/portlibs/switch/lib/{libSDL2.a,libSDL2main.a,libjpeg.a,libpng.a,libpng16.a,libogg.a,libvorbis.a,libvorbisfile.a,libvorbisenc.a,libz.a,pkgconfig} portlibs/switch/lib/
