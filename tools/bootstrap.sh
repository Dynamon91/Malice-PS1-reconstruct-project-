#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .toolchain
curl --retry 2 -fsSL "https://github.com/Lameguy64/PSn00bSDK/releases/download/v0.24/PSn00bSDK-0.24-Linux.zip" -o .toolchain/PSn00bSDK-0.24-Linux.zip
echo "5ada7c9478d795b22bde96ee23d6869290c14a740bcde3d57c01c342a26ded35  .toolchain/PSn00bSDK-0.24-Linux.zip" | sha256sum -c
unzip -o -q .toolchain/PSn00bSDK-0.24-Linux.zip -d .toolchain/sdk
echo "PSn00bSDK v0.24 pronto. make disc"
