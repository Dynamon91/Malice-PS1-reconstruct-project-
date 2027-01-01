#!/usr/bin/env bash
# Additive native third-relief controller/orbit probe.
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
R=${1:-build};P="$PWD";C=$(realpath "$CORE");B=$(realpath "$R")
mkdir -p build
python - <<'PYCODE'
from pathlib import Path
src=Path('tests/psx_harness.c').read_text()
needle='  printf("PASS MOONCORRIDOR actual route, 768 orbit updates and three benchmarks\\n");'
assert src.count(needle)==1
addition='\n  // The same real controller route continues to the third relief.\n  keys=1u<<RETRO_DEVICE_ID_JOYPAD_RIGHT;TICKS(21);keys=0;TICKS(3);assert(t->x==-1070&&t->z==2370&&t->moonzone==4&&t->yaw==1024&&(t->moonplatformmask&1));\n  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(60);keys=0;TICKS(3);assert(t->x==-650&&t->y==0);\n  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(14);assert(t->y<0);keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(10);keys=0;TICKS(3);assert(t->x==-420&&t->y==-35&&t->moonplatformlands==1&&(t->moonplatformmask&2));\n  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(50);keys=0;TICKS(2);assert(t->x==-70&&t->y==-35);\n  keys=(1u<<RETRO_DEVICE_ID_JOYPAD_UP)|(1u<<RETRO_DEVICE_ID_JOYPAD_B);TICKS(24);keys=0;TICKS(4);assert(t->x==160&&t->y==-55&&t->moonplatformlands==2&&(t->moonplatformmask&4));\n  keys=1u<<RETRO_DEVICE_ID_JOYPAD_UP;TICKS(76);keys=0;TICKS(3);assert(t->x>=850&&t->x<=970&&t->y==-55&&t->moonplatformmask==15&&t->moonlater&&t->dayhp==4&&!t->overflow);\n  MC_SHOT("third-relief");MC_ORBIT("third-relief");\n  printf("PASS MOONRELIEF third site reached via two actual gaps, 256 orbit updates\\n");\n'
Path('build/psx_moonrelief.c').write_text(src.replace(needle,addition+needle))
PYCODE
gcc -O2 -I.toolchain build/psx_moonrelief.c -ldl -o build/psx_moonrelief
OFF=$("$SDK/bin/mipsel-none-elf-nm" "$B/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
for f in exe cue;do
 T="$B/moonrelief-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_moonrelief" "$C" "$B/malice-calibration.$f" "$OFF" mooncorridor >trace.log 2>&1; cp build/mooncorridor-*.ppm .)
 grep -E '^MOONCORRIDOR|^MOONBENCH|^MOONPACKETSUMMARY|^PASS MOONRELIEF' "$T/trace.log"
done
