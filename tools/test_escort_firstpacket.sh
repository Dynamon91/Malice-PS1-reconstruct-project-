#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
R=${1:-build};P="$PWD";C=$(realpath "$CORE");B=$(realpath "$R")
gcc -O2 -I.toolchain tests/first_bloom_harness.c -ldl -o build/psx_first_bloom
NM="$SDK/bin/mipsel-none-elf-nm"
OFF=$("$NM" "$B/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
param=$("$NM" -S "$B/malice-calibration.elf"|python -c 'import sys,re;d={};[(d.update({a[3]:(int(a[0],16)&0xffffffff,int(a[1],16))})) for l in sys.stdin if len(a:=l.split())==4 and a[3] in ("db","next","active")];s=open("src/calibration.c").read();cap=int(re.search(r"#define PACKET_LEN \((\d+)\*1024\)",s).group(1))*1024;print("%x,%x,%x,%x,%d"%(d["db"][0],d["next"][0],d["active"][0],d["db"][1],cap))')
for f in exe cue;do
 T="$B/escortfirstpacket-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_first_bloom" "$C" "$B/malice-calibration.$f" "$OFF" escortfirstpacket "$param" >trace.log 2>&1; cp build/escortpacket-*.ppm .)
 grep -E '^PACKETSUMMARY|^PACKETTOTAL' "$T/trace.log"
done
