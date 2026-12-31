#!/usr/bin/env bash
# Host-only observation of the linked SDK allocator fields, without guest writes.
# This samples at libretro callbacks; it does not measure CPU/ISR stack peaks.
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${SDK:-.toolchain/sdk/PSn00bSDK-0.24-Linux}
CORE=${CORE:-.toolchain/emulator/pcsx_rearmed_libretro.so}
R=$(realpath "${1:-build}"); O=$(realpath -m "${2:-build/retail-heap}")
test ! -e "$O";mkdir -p "$O/build/bios"
C=$(realpath "$CORE");P="$PWD"; NM=$(realpath "$SDK/bin/mipsel-none-elf-nm")
python - "$O" <<'PY'
from pathlib import Path
import sys
src=Path('tests/psx_harness.c').read_text()
old='static void shot(const char*path){FILE*f=fopen(path,"wb");assert(f&&W&&H);fprintf(f,"P6\\n%u %u\\n255\\n",W,H);fwrite(rgb,1,W*H*3,f);fclose(f);}'
assert src.count(old)==1
src=src.replace(old,'static void shot(const char*path){(void)path;assert(W&&H);}')
i=src.index('int main(int argc,char**argv)')
extra='''static unsigned heap_base,heap_samples,heap_start_seen,heap_limit_seen,heap_end_peak,heap_alloc_peak,heap_reported_max;
static void heap_observe(const uint8_t*ram,size_t size){
 if(!ram||heap_base<16||heap_base+4>size)return;
 uint32_t v[5];for(int i=0;i<5;i++)memcpy(&v[i],ram+heap_base-4*i,4);
 if(!heap_samples&&(v[0]<0x80010000||v[0]>=0x80200000))return;
 assert(v[0]>=0x80010000&&v[0]<=v[1]&&v[1]<=v[2]&&v[2]<=0x80200000);
 if(heap_samples){assert(v[0]==heap_start_seen&&v[2]==heap_limit_seen);}
 else{heap_start_seen=v[0];heap_limit_seen=v[2];}
 heap_samples++;
 if(v[1]>heap_end_peak)heap_end_peak=v[1];
 if(v[3]>heap_alloc_peak)heap_alloc_peak=v[3];
 if(v[4]>heap_reported_max)heap_reported_max=v[4];
}
static void heap_report(void){
 assert(heap_samples);
 printf("HEAP_OBSERVED samples %u start %08x limit %08x peak_end %08x peak_growth %u peak_alloc %u reported_peak %u\\n",heap_samples,heap_start_seen,heap_limit_seen,heap_end_peak,heap_end_peak-heap_start_seen,heap_alloc_peak,heap_reported_max);
}
'''
src=src[:i]+extra+src[i:]
src=src.replace('assert(argc>=4);void*h=','assert(argc>=4);const char*hb=getenv("MALICE_HEAP_BASE");assert(hb);heap_base=strtoul(hb,0,16)&0x1fffff;void*h=',1)
src=src.replace('retro_run()','HEAP_RUN()')
i=src.index(' retro_set_environment(env);')
src=src[:i]+''' #define HEAP_RUN() do{retro_run();heap_observe(retro_get_memory_data(RETRO_MEMORY_SYSTEM_RAM),retro_get_memory_size(RETRO_MEMORY_SYSTEM_RAM));}while(0)
'''+src[i:]
src=src.replace('retro_unload_game();','heap_report();retro_unload_game();')
Path(sys.argv[1],'heap_harness.c').write_text(src)
PY
# Confirm field ordering on this ELF, rather than assuming offsets.
mapfile -t sym < <("$NM" "$R/malice-calibration.elf"|awk '$3=="_heap_start"||$3=="_heap_end"||$3=="_heap_limit"||$3=="_heap_alloc"||$3=="_heap_alloc_max"||$3=="g_trace"{print $1,$3}')
eval "$(python - "${sym[@]}" <<'PY'
import sys
s={k:int(v,16)&0xFFFFFFFF for v,k in (a.split()for a in sys.argv[1:])}
for i,k in enumerate(('_heap_start','_heap_end','_heap_limit','_heap_alloc','_heap_alloc_max')):
 assert s[k]==s['_heap_start']-4*i
print(f'heap={s["_heap_start"]:08x}\noff={s["g_trace"]:08x}')
PY
)"
gcc -O2 -I.toolchain "$O/heap_harness.c" -ldl -o "$O/heap_harness"
for fmt in exe cue;do
 (cd "$O";MALICE_HEAP_BASE="$heap" "$O/heap_harness" "$C" "$R/malice-calibration.$fmt" "$off" >"$fmt.log" 2>&1) &
 if [ "$fmt" = exe ];then e=$!;else c=$!;fi
done
wait "$e";wait "$c"
for fmt in exe cue;do
 test "$(grep -c '^PASS' "$O/$fmt.log")" = 240
 printf '%s: ' "$fmt";grep '^HEAP_OBSERVED' "$O/$fmt.log"
done
