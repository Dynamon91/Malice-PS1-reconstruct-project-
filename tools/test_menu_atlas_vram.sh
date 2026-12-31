#!/usr/bin/env bash
# Diagnostic-only VRAM readback in separate temporary source tree.
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
R=${1:-release/v068/vram-diagnostic}
P="$PWD"; C="$(realpath "$CORE")"; S="$(realpath "$SDK")"
mkdir -p "$R";cp -a Makefile src disc.xml "$R/"
python - "$R/src/menu_scene.h" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
i=s.index('static void menu_atlas_load(')
s=s[:i]+'''/* Research build only, not part of the release. Read actual GPU data. */
static volatile uint32_t menu_atlas_vram_hash,menu_atlas_readbacks;
static void menu_atlas_verify_vram(void){
 static const short rows[]={56,56,56,56,32};
 RECT r={640,256,256,0};uint32_t h=2166136261u;
 for(unsigned i=0;i<5;i++){
  r.h=rows[i];DrawSync(0);StoreImage(&r,(uint32_t*)dialog_pixels);DrawSync(0);
  for(unsigned j=0;j<(unsigned)r.w*r.h;j++){
   uint16_t w=dialog_pixels[j];h=(h^(w&255u))*16777619u;h=(h^(w>>8))*16777619u;
  }
  r.y+=r.h;
 }
 menu_atlas_vram_hash=h;menu_atlas_readbacks++;
}
''' + s[i:]
mark='title_world_page=getTPage(2,0,896,256);'
assert mark in s;s=s.replace(mark,mark+'menu_atlas_verify_vram();',1)
p.write_text(s)
PY
(cd "$R";make SDK="$S";make disc SDK="$S") >"$R/build.log" 2>&1
gcc -O2 -I.toolchain tests/psx_harness.c -ldl -o build/psx_menuatlas_vram_harness
OFF=$("$S/bin/mipsel-none-elf-nm" "$R/build/malice-calibration.elf" | awk '$3=="g_trace"{print $1}')
HASH=$("$S/bin/mipsel-none-elf-nm" "$R/build/malice-calibration.elf" | awk '$3=="menu_atlas_vram_hash"{print $1}')
COUNT=$("$S/bin/mipsel-none-elf-nm" "$R/build/malice-calibration.elf" | awk '$3=="menu_atlas_readbacks"{print $1}')
for f in exe cue;do
 T="$P/$R/build/menuatlas-$f";mkdir -p "$T/build/bios"
 (cd "$T";stdbuf -o0 "$P/build/psx_menuatlas_vram_harness" "$C" "$P/$R/build/malice-calibration.$f" "$OFF" menuatlas "$HASH" "$COUNT" >trace.log 2>&1)
 grep '^MATLAS VRAM' "$T/trace.log"
done
