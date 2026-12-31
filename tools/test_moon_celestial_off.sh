#!/usr/bin/env bash
# Run in a separate caller-supplied diagnostic checkout, never modify live source.
set -euo pipefail
cd "$(dirname "$0")/.."
[[ ${MOON_DIAGNOSTIC_CHECKOUT:-} = yes ]]
grep -q '^static void moon_sprite(int x,int y,int w,int h,int u,int v,int r,int g,int b,int z){$' src/moon_scene.h
sed -i '/^static void moon_sprite(int x,int y,int w,int h,int u,int v,int r,int g,int b,int z){$/a\ if(v==128)return; /* diagnostic: suppress celestial sprites only */' src/moon_scene.h
make -j2 disc
bash tools/test_moon_load.sh
