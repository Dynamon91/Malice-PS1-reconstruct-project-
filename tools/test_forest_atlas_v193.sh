#!/usr/bin/env bash
# All arguments are isolated clean checkouts and a non-existing output path.
set -euo pipefail
B="$(realpath "$1")"; P="$(realpath "$2")"; O="$(realpath -m "$3")"
[[ ! -e "$O" ]] || { echo "Output already exists";exit 1; }
mkdir -p "$O"
SDK="$(realpath "$P/.toolchain/sdk/PSn00bSDK-0.24-Linux")"
CORE="$(realpath "$P/.toolchain/emulator/pcsx_rearmed_libretro.so")"
python "$P/tools/make_forest_atlas_diag.py" "$B" "$O/diag-old"
python "$P/tools/make_forest_atlas_diag.py" "$P" "$O/diag-new" --indexed --harness "$O/harness.c"
gcc -O0 -I"$P/.toolchain" "$O/harness.c" -ldl -o "$O/atlas-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/psx_harness.c" -ldl -o "$O/full-harness"
gcc -O2 -I"$P/.toolchain" "$P/tests/day_invite_camera_harness.c" -ldl -o "$O/orbit-harness"
mkdir "$O/clean";cp -a "$P"/{src,tests,tools,Makefile,disc.xml} "$O/clean/";ln -s "$(realpath "$P/.toolchain")" "$O/clean/.toolchain"
find "$O/clean/src" -type f -exec touch -d '2020-06-15 12:00 UTC' {} +
(cd "$O/clean"; TZ=America/Los_Angeles make -j2 disc)
for d in "$B" "$P" "$O/diag-old" "$O/diag-new";do (cd "$d"; make -j2 disc);done
for d in "$B" "$P" "$O/diag-old" "$O/diag-new";do
 off=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk '$3=="g_trace"{print $1}')
 for f in exe cue;do
  if [[ "$d" == "$O"/diag-* ]];then
   T="$d/build/forestatlas-$f";mkdir -p "$T/build/bios";args=()
   for k in forest_atlas_hash forest_atlas_count forest_atlas_bad title_atlas_hash title_atlas_count title_atlas_bad;do v=$("$SDK/bin/mipsel-none-elf-nm" "$d/build/malice-calibration.elf"|awk -v k="$k" '$3==k{print $1}');[[ -n "$v" ]];args+=("$v");done
   (cd "$T";stdbuf -o0 "$O/atlas-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" menuatlas "${args[@]}" >trace.log 2>&1)
  else
   for mode in forestatlas0 full0 invite-orbit4;do
    m="$mode"; [[ "$d" == "$B" && "$mode" == full0 ]] && m=full4
    T="$d/build/$m-$f"; [[ ! -e "$T" ]] || { echo "Probe exists: $T";exit 1; };mkdir -p "$T/build/bios"
    h=atlas;args=(menuatlas)
    [[ "$mode" == full0 ]] && { h=full;args=(); }
    [[ "$mode" == invite-orbit4 ]] && { h=orbit;args=(orbit); }
    (cd "$T";stdbuf -o0 "$O/$h-harness" "$CORE" "$d/build/malice-calibration.$f" "$off" "${args[@]}" >trace.log 2>&1)
   done
  fi
 done
done
python "$P/tools/verify_retail_ram.py" "$B/build" "$B/build" > "$B/build/verify-retail.log"
python "$P/tools/verify_retail_ram.py" "$P/build" "$O/clean/build" > "$P/build/verify-retail.log"
python "$P/tests/check_forest_atlas_v193.py" "$B" "$P" "$O/clean" "$O/diag-old" "$O/diag-new"
