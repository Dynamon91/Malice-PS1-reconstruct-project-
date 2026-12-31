#!/usr/bin/env bash
# Build the host test route without changing source. Capture the free-play
# pose at an absolute update count, preventing faster diagnostic rendering
# from shifting animation phase. The regular harness remains untouched.
set -euo pipefail
cd "$(dirname "$0")/.."
P="$PWD";SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux};CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
mkdir -p build
python3 - <<'PY'
from pathlib import Path
p=Path('tests/psx_harness.c');s=p.read_text()
a=s.index('if(argc>4&&!strcmp(argv[4],"witchactor")){')
b=s.index('  for(int i=0;i<12;i++){',a)
s=s[:b]+'  assert(t->frames<9000);unsigned waitpose=9000-t->frames;TICKS(waitpose);assert(t->frames==9000);\n'+s[b:]
Path('build/witch-fixed-harness.c').write_text(s)
PY
gcc -O2 -I.toolchain build/witch-fixed-harness.c -ldl -o build/psx_witchfixed
OFF=$("$SDK/bin/mipsel-none-elf-nm" build/malice-calibration.elf | awk '$3=="g_trace"{print $1}')
C="$(realpath "$CORE")"
for f in exe cue;do
 for pair in witchactor:witchactor witchdialogidle:witch-idle;do
  mode=${pair%:*};tag=${pair#*:};T="$P/build/$tag-$f";mkdir -p "$T/build/bios"
  (cd "$T";stdbuf -o0 "$P/build/psx_witchfixed" "$C" "$P/build/malice-calibration.$f" "$OFF" "$mode" >trace.log 2>&1
    if [[ "$mode" == witchactor ]];then cp build/witchactor-*.ppm .;else cp build/witchdialog-idle-*.ppm .;fi)
  grep -E '^WACTOR|^WDIALOG IDLE|^PASS C witch 600' "$T/trace.log"
 done
done
