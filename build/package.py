#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Package a verified version 0.5 NRO. No source game folder or profile is used."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "NX2-SpaceRangersHD-v0.5"
APP = "SpaceRangersHD.nro"
DOCS = "README.md RELEASE.md BUILD.md ICON.md LICENSE LICENSING.md prepare.py steam-214730.json nro.json".split()
BUILD = """package.py icon.jpg rebuild.sh sdk.sh env.sh verify.py verification.txt
switch2.patch test-save.c test-sdmc.cpp test-pointer.c test-packages.cpp file-test.cpp
mock/switch.h mock/switch2/services/nmouse.h check-data.sh data-check.txt""".split()
NOTICES = """FPC-LGPL.txt FPC-port-MIT.txt FPC-runtime.txt MatrixGame.txt NOTICE.md OKGF.txt
README.ijg SDL2.txt Sokol.txt Xvid.txt libjpeg-turbo.md libnx-ISC.txt libogg.txt libounce-ISC.txt
libpng.txt libvorbis.txt mesa-license.rst mimalloc-MIT.txt paszlib.txt spacerangershd-fpc-fixes.txt
zlib-license.txt zlib.txt FPC-supplement.txt GCC-GPL-3.0.txt GCC-runtime-exception.txt
libjpeg-turbo-neon.txt libvorbis-lpc.txt Mesa-components.txt newlib.txt""".split()

def require(ok, msg):
    if not ok:
        raise SystemExit(msg)

def checked(path, payload):
    data = path.read_bytes()
    meta = json.loads(payload["nro.json"])[APP]
    sha = hashlib.sha256(data).hexdigest()
    require([len(data),sha] == meta, "NRO checksum or size mismatch")
    report = payload['build/verification.txt'].decode('utf-8')
    require(sha in report and data[64:84].hex() in report, "Wrong ELF report")
    pos = struct.unpack_from("<I",data,24)[0]
    require(data[16:20] == b"NRO0" and data[pos:pos+4] == b"ASET", "Invalid NRO")
    io, il, no, nl = struct.unpack_from("<4Q",data,pos+8)
    require(data[pos+io:pos+io+il] == (ROOT / "build/icon.jpg").read_bytes(), "Invalid icon")
    nacp = data[pos+no:pos+no+nl]
    titles = [nacp[i:i+512].split(b"\0",1)[0] for i in range(0,0x3000,0x300)]
    require(titles[0] and all(t == b"NX2-SpaceRangersHD" for t in titles if t), "Wrong NACP title")
    require(nl == 16384 and nacp[0x3060:0x3070].split(b"\0")[0] == b"0.5", "Wrong NACP version")
    return data

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nro",type=Path)
    parser.add_argument("output",type=Path)
    parser.add_argument("--report",type=Path,help="Use verify.py output for a different local build")
    args = parser.parse_args()
    files = DOCS + ["build/"+n for n in BUILD] + ["licenses/"+n for n in NOTICES]
    payload = {n:(ROOT/n).read_bytes() for n in files}
    if args.report:
        digest = hashlib.sha256(args.nro.read_bytes()).hexdigest()
        payload["build/verification.txt"] = args.report.read_bytes()
        require(b"PASS  ELF64 AArch64 PIE" in payload["build/verification.txt"],"Missing ELF checks")
        payload["nro.json"] = (json.dumps({APP:[args.nro.stat().st_size,digest]},indent=2)+"\n").encode()
    payload["switch/SpaceRangersHD/"+APP] = checked(args.nro, payload)
    args.output.mkdir(parents=True,exist_ok=True)
    target = args.output/(NAME+".zip")
    tmp = target.with_suffix(".zip.tmp")
    with zipfile.ZipFile(tmp,"w") as archive:
        for name, data in sorted(payload.items()):
            info = zipfile.ZipInfo(name,(2026,12,20,0,0,0))
            info.create_system = 3
            info.external_attr = (0o100755 if name.endswith((".py",".sh")) else 0o100644)<<16
            archive.writestr(info,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=7)
    with zipfile.ZipFile(tmp) as archive:
        require(archive.testzip() is None and set(archive.namelist()) == set(payload),"Bad archive")
        for name, data in payload.items():
            require(archive.read(name) == data, "Mismatch " + name)
    tmp.replace(target)
    h = hashlib.sha256(target.read_bytes()).hexdigest()
    target.with_suffix(".zip.sha256").write_bytes((h+"  "+target.name+"\n").encode())
    print(target.name,len(payload),"files",h)

if __name__ == "__main__":
    main()
