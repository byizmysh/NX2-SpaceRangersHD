#!/bin/bash
# SPDX-License-Identifier: GPL-2.0-or-later
# Linux. Build two stand-alone tests from the patched MatrixGame source.
set -euo pipefail
if [[ $# != 2 ]]; then
    echo 'Usage: bash check-data.sh /path/to/patched/port /path/to/folder/containing/switch' >&2
    exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
port=$(realpath -e -- "$1")
src="$port/native/matrix/MatrixLib"
game=$(realpath -e -- "$2/switch/SpaceRangersHD/game")
[[ -f "$game/DATA/robots.pkg" && -f "$src/Base/CFile.cpp" ]] || exit 2
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cd "$tmp"
mkdir -p 'sdmc:/switch/SpaceRangersHD/user'
ln -s -- "$game" 'sdmc:/switch/SpaceRangersHD/game'
cxx=(g++ -std=c++20 -O1 -D__SWITCH2__=1 -DMATRIX_HOSTED -DASSERT_OFF -DNOMINMAX
     -I"$src/Base" -I"$src/Platform/include" -I"$port/vendor/sokol" -pthread)
"${cxx[@]}" -c "$src/Base"/{CFile,CException,Pack,Tracer}.cpp "$src/Platform/src"/{File,Text}.cpp
"${cxx[@]}" "$here/test-sdmc.cpp" ./*.o -lz -o test-sdmc
"${cxx[@]}" "$here/test-packages.cpp" ./*.o -lz -o test-packages
./test-sdmc
./test-packages "$game"/DATA/*.pkg
