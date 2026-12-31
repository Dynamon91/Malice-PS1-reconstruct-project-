#!/usr/bin/env bash
# Execute only in an explicitly separate diagnostic checkout.
set -euo pipefail
cd "$(dirname "$0")/.."
[[ ${MODEL_DIAGNOSTIC_CHECKOUT:-} = yes ]]
grep -q 'day_a_shoe(ankle' src/day_alice_model.h
sed -i -E 's/day_a_shoe\(ankle(,side)?\);/\/\* diagnostic: omit shoe render only *\//;s/if\(!sand_mode\&\&!fire_mode\)day_a_bat\(grip,angle,drop\);/\/\* diagnostic: omit Bat render only *\//' src/day_alice_model.h
make -j2 disc
bash tools/test_human_phase.sh
