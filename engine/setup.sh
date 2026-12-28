#!/bin/bash
# Run inside a working folder holding an episode's scripts. Downloads the free voice and Earth images (too big for the repo).
set -e
pip install --break-system-packages -q cairocffi kokoro-onnx soundfile scipy opencv-python-headless
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f k.onnx ] || curl -fsSL -o k.onnx $B/kokoro-v1.0.int8.onnx
[ -f v.bin ] || curl -fsSL -o v.bin $B/voices-v1.0.bin
mkdir -p dl/x && (cd dl && npm pack three-globe@2.45.7 --silent && tar xzf three-globe-*.tgz -C x)
# Orchestra (real recorded instruments) for the soundtrack
pip install --break-system-packages -q mido
which fluidsynth >/dev/null || (apt-get update -q && apt-get install -y -q fluidsynth fluid-soundfont-gm)
# Episode 002 onwards: compile the cinematic scene renderer
[ -f s.c ] && gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC s.c -o s.so -lm
