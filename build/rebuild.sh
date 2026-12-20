#!/bin/bash
# SPDX-License-Identifier: GPL-2.0-or-later
# Linux x86_64. Run from an empty directory with no spaces in the path.
set -euo pipefail
HERE=$(cd -- "$(dirname -- "$0")" && pwd)
SDK=$(realpath "${1:-${DEVKITPRO:-$HOME/.local/opt/nx2-relink-0.1.12/devkitpro}}")
if [[ ! -f "$SDK/libounce/switch.specs" || ! -f "$SDK/portlibs/switch2/lib/libouncevk-gl.a" ]]; then
    echo 'Specify a devkitPro root containing libounce and OunceVK.' >&2; exit 1
fi
if [[ -e port || -e devkitpro || -e bootstrap || $PWD = *" "* ]]; then
    echo 'Use a new build directory with no spaces in its path.' >&2; exit 1
fi
fetch() {
    local file="$1" hash="$2" url="$3"
    if [[ ! -e "$file" ]]; then
        curl --fail --location --retry 2 -o "$file.part" "$url"
        mv "$file.part" "$file"
    fi
    printf '%s  %s\n' "$hash" "$file" | sha256sum --check
}
fetch base.tar.gz 576fb24f54dc5a96e2a162e0f3fe9a18e9eb921adf8d01b330a7c72c565f9a8c \
    https://codeload.github.com/pakompom/SpaceRangersHD_FPC/tar.gz/eab557a7544925639817cb74ff496639aacc560e
fetch fpc-new.tar.gz 97b2c92cafcb10500d75848093b3f11dd33bc1b7dd37822d8a382f426cd894fe \
    https://codeload.github.com/pakompom/fpc_sr/tar.gz/0a7d3cea8ac9aa9ac69fa18b6ee91cd7e36bb0ff
fetch fp.deb c3fdf81dcd3dbc32dd1ae1b7f15a48fe4ba553342be67ea53459227e72f0d379 \
    'https://deb.debian.org/debian/pool/main/f/fpc/fp-compiler-3.2.2_3.2.2+dfsg-46_amd64.deb'
fetch xvidcore-1.3.7.tar.bz2 aeeaae952d4db395249839a3bd03841d6844843f5a4f84c271ff88f7aa1acff7 \
    https://downloads.xvid.com/downloads/xvidcore-1.3.7.tar.bz2
mkdir port bootstrap
tar xzf base.tar.gz --strip-components=1 -C port
tar xzf fpc-new.tar.gz --strip-components=1 -C port/vendor/fpc --exclude='*/tests' --exclude='*/utils/*/tests'
bsdtar -xOf fp.deb data.tar.xz | bsdtar -xf - -C bootstrap --include '*/ppcx64'
mkdir -p port/.local/downloads
cp xvidcore-1.3.7.tar.bz2 port/.local/downloads/
patch -d port -p1 < "$HERE/switch2.patch"
cp "$HERE/icon.jpg" port/platform/switch/icon.jpg
bash "$HERE/sdk.sh" "$SDK"
. "$HERE/env.sh"
plat=port/native/matrix/MatrixLib/Platform
g++ -D__SWITCH2__ -std=c++20 -pthread -O2 "$HERE/file-test.cpp" "$plat"/src/{File,Text}.cpp -I"$plat/include" -o file-test
./file-test
gcc -std=c11 -I"$HERE/mock" -Iport/platform/switch "$HERE/test-pointer.c" -o test-pointer
./test-pointer
gcc -O2 -Wall -Wextra -Werror port/platform/switch/save.c "$HERE/test-save.c" -Wl,--wrap=rename,--wrap=write -o test-save
./test-save
cd port
python3 tools/build.py --target=switch --release
python3 "$HERE/verify.py"
