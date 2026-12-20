#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Check the binaries from a patched FPC checkout. Run inside the extracted port."""
import hashlib
import os
from pathlib import Path
import struct
import subprocess

def check(ok, what):
    if not ok:
        raise SystemExit('FAIL ' + what)

def tool(name, *args):
    return subprocess.check_output(['aarch64-none-elf-' + name, *args], text=True,
                                    env=dict(os.environ, LC_ALL='C'))

variant='release-matrix'
folder = Path('.local/switch-aarch64') / variant / 'bin'
elf = folder/'Rangers.elf'
nro = (folder/'Rangers.nro').read_bytes()
u32 = lambda i: struct.unpack_from('<I', nro, i)[0]
end = u32(24)
check(nro[16:20] == b'NRO0' and nro[u32(4):u32(4)+4] == b'MOD0','NRO0/MOD0')
offset = 0
for i in [32,40,48]:
    size = u32(i+4)
    check(u32(i)==offset and size>0 and size%4096==0,'NRO segment')
    offset += size
check(offset==end and nro[end:end+4]==b'ASET','ASET boundary')
raw=elf.read_bytes()
phoff=struct.unpack_from('<Q',raw,32)[0]
stride,count=struct.unpack_from('<HH',raw,54)
segments=[struct.unpack_from('<II6Q',raw,phoff+i*stride) for i in range(count)]
loads=[ph for ph in segments if ph[0]==1]
check(len(loads)==3,'ELF load count')
for i,(_,flags,src,addr,_,length,memsz,_) in enumerate(loads):
    dst,span=struct.unpack_from('<II',nro,32+8*i)
    check(addr==dst and flags==(5,4,6)[i] and 0<length<=span,'ELF load layout')
    # elf2nro installs the NRO header in the reserved executable prefix.
    skip=128 if i==0 else 0
    if i==0:
        check(raw[src:src+16]==nro[:16],'entry point and MOD0 offset')
    check(raw[src+skip:src+length]==nro[dst+skip:dst+length],'ELF load bytes')
    check(not any(nro[dst+length:dst+span]),'NRO padding')
    check(memsz<=span+(u32(56) if i==2 else 0),'NRO memory extent')
io,il,no,nl,ro,rl = struct.unpack_from('<6Q',nro,end+8)
check(io==56 and il>0 and nro[end+io:end+io+2]==b'\xff\xd8','JPEG')
check(no==io+il and nl==16384 and end+no+nl==len(nro) and rl==0,'NACP layout')
check(nro[end+no:]==(folder/'Rangers.nacp').read_bytes(),'NACP bytes')
title=nro[end+no:end+no+512].split(b'\0')[0].decode()
check(title == 'NX2-SpaceRangersHD','title')
check(nro[end+no+0x3060:end+no+0x3070].split(b'\0')[0]==b'0.5','NACP version')
check(nro[end+io:end+io+il] == (Path(__file__).parent/'icon.jpg').read_bytes(),'custom icon')
header=tool('readelf','-h',elf)
check('ELF64' in header and 'AArch64' in header and 'DYN' in header,'ELF64 PIE')
check('NEEDED' not in tool('readelf','-d',elf),'static dependencies')
check(not tool('nm','-u',elf).strip(),'undefined symbols')
build_id=nro[64:84].hex()
check('Build ID: '+build_id in tool('readelf','-n',elf),'ELF to NRO build ID')
symbols={line.split()[-1] for line in tool('nm',elf).splitlines() if line.strip()}
for sym in ['PASCALMAIN','fpc_nx_run','sr_mouse_motion','hidGetNmouseStatesWithDelta',
            'heapGetFreeSize','SDL_OpenAudioDevice','auduOpenAudioRendererManager',
            'ov_open_callbacks','SDL_CreateRenderer','eglInitialize']:
    check(sym in symbols,sym)
for sym in ['matrix_run','matrix_session_draw','sr_gpu_open','sr_commit_save']:
    check(sym in symbols,sym)
libs={Path(l[5:]).name for l in (folder/'Rangers.map').read_text().splitlines()
      if l.startswith('LOAD ') and l.endswith('.a')}
check({'libounce.a','libouncevk-gl.a','libSDL2.a'}<=libs and 'libnx.a' not in libs,'Switch 2 libraries')
print(title, len(nro), 'bytes', 'build ID', build_id)
print('SHA256',hashlib.sha256(nro).hexdigest())
print('PASS  ELF64 AArch64 PIE, static link, load bytes, BSS, NRO segments, MOD0, ASET, icon.jpg, NACP 0.5, save handler')
print('Archives', ' '.join(sorted(libs)))
