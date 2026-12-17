#!/usr/bin/env bash
# Generate speech in the NickAI voice on macOS (Apple Silicon).
# Requires: python >= 3.10 (arm64), the dots-tts-mlx runtime, quantized weights.
#
# One-time setup:
#   python3 -m venv ~/.dots-tts && source ~/.dots-tts/bin/activate
#   pip install "git+https://github.com/sb1992/dots-tts-mlx.git@v0.2.0"
#   hf download shraey/dots-tts-mlx --include "int4/*" --local-dir ./dots-tts-mlx-weights
#
# Usage:
#   ./generate.sh "Your text here" out.wav
set -euo pipefail
TEXT="${1:?usage: generate.sh \"text\" [out.wav]}"
OUT="${2:-out}"
HERE="$(cd "$(dirname "$0")" && pwd)"

dots-tts \
  --model ./dots-tts-mlx-weights/int4 \
  --text "$TEXT" \
  --ref-audio "$HERE/NickAI_ref.wav" \
  --language EN \
  --out-path "$(dirname "$OUT")" \
  --out-prefix "$(basename "$OUT" .wav)"
echo "done -> $OUT"
