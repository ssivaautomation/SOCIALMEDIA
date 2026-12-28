#!/bin/bash
# Run inside a working folder holding an episode's scripts. Downloads the free voice and Earth images (too big for the repo).
set -e
pip install --break-system-packages -q cairocffi kokoro-onnx soundfile scipy opencv-python-headless
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f k.onnx ] || curl -fsSL -o k.onnx $B/kokoro-v1.0.int8.onnx
[ -f v.bin ] || curl -fsSL -o v.bin $B/voices-v1.0.bin
mkdir -p dl/x && (cd dl && npm pack three-globe@2.45.7 --silent && tar xzf three-globe-*.tgz -C x)
