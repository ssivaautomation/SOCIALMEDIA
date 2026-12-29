#!/bin/bash
# Realistic Anna + real orchestra + full-quality voice. Free, run once per session. Installs into /home/claude/kit
set -e
D=$(cd "$(dirname "$0")" && pwd); K=/home/claude/kit; mkdir -p $K/ext/user_default $K/cfg; cp $D/*.py $K/; cd $K
pip install --break-system-packages -q bpy cairocffi kokoro-onnx soundfile scipy opencv-python-headless
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f k32.onnx ] || curl -fsSL -o k32.onnx $B/kokoro-v1.0.onnx; [ -f v.bin ] || curl -fsSL -o v.bin $B/voices-v1.0.bin
[ -d mpfb2 ] || { git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/makehumancommunity/mpfb2; (cd mpfb2; git checkout -q HEAD -- src); }
ln -sfn $K/mpfb2/src/mpfb ext/user_default/mpfb
[ -d VSCO-2-CE ] || { git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/sgossner/VSCO-2-CE; (cd VSCO-2-CE; git sparse-checkout set --no-cone "/Strings/Cello Section/susvib" "/Strings/Cello Section/trem" "/Strings/Cello Section/spic" "/Strings/Solo Contrabass/SusVib" "/Strings/Solo Contrabass/Trem" "/Strings/Solo Contrabass/Spic" "/Strings/Viola Section/susvib" "/Strings/Viola Section/trem" "/Strings/Violin Section/Trem" "/Strings/Violin Section/susVib" "/Strings/Solo Violin/Arco Vib" "/Percussion" "/Brass/OldTrombone/Sustain" "/Brass/F Horn/sus" "/Brass/Tuba/sus" "/Keys/Upright Nr1"; git checkout -q); }
echo KIT READY
