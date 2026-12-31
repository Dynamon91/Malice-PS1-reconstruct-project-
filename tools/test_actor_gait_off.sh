#!/usr/bin/env bash
# Execute only in an explicitly separate diagnostic checkout.
set -euo pipefail
cd "$(dirname "$0")/.."
[[ ${MODEL_DIAGNOSTIC_CHECKOUT:-} = yes ]]
grep -q 'day_a_body(walk,bob,hair);forest_mode=was_forest;' src/alice_model.h
sed -i 's/day_a_body(walk,bob,hair);forest_mode=was_forest;/\/\* diagnostic: suppress only shared C human Alice draw *\/forest_mode=was_forest;/' src/alice_model.h
make -j2 disc
bash tools/test_human_walk.sh
