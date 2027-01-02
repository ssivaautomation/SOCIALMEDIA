#!/bin/bash
# Realistic Anna + real orchestra + full-quality voice. Free, run once per session. Installs into /home/claude/kit
set -e
D=$(cd "$(dirname "$0")" && pwd); K=/home/claude/kit; mkdir -p $K/ext/user_default $K/cfg; cp $D/*.py $K/; cd $K
pip install --break-system-packages -q bpy cairocffi kokoro-onnx soundfile scipy opencv-python-headless
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f k32.onnx ] || curl -fsSL -o k32.onnx $B/kokoro-v1.0.onnx; [ -f v.bin ] || curl -fsSL -o v.bin $B/voices-v1.0.bin
[ -d mpfb2 ] || { git clone -q --depth 1 https://github.com/makehumancommunity/mpfb2; }
ln -sfn $K/mpfb2/src/mpfb ext/user_default/mpfb
[ -d VSCO-2-CE ] || { git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/sgossner/VSCO-2-CE; (cd VSCO-2-CE; git sparse-checkout set --no-cone "/Strings/Cello Section/susvib" "/Strings/Cello Section/trem" "/Strings/Cello Section/spic" "/Strings/Solo Contrabass/SusVib" "/Strings/Solo Contrabass/Trem" "/Strings/Solo Contrabass/Spic" "/Strings/Viola Section/susvib" "/Strings/Viola Section/trem" "/Strings/Violin Section/Trem" "/Strings/Violin Section/susVib" "/Strings/Solo Violin/Arco Vib" "/Percussion" "/Brass/OldTrombone/Sustain" "/Brass/F Horn/sus" "/Brass/Tuba/sus" "/Keys/Upright Nr1"; git checkout -q); }
mkdir -p tts; cp $D/st.py $D/vox.py tts/; pip install --break-system-packages -q sherpa-onnx
[ -d tts/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 ] || curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj -C tts
# Photo skins and clothes for family.py (Victor and Leo). Never commit these files: fetch them here each time
[ -d mh ] || { mkdir -p mh /tmp/mhd; (cd /tmp/mhd; npm pack makehuman-data --silent >/dev/null; tar xzf *.tgz); P=/tmp/mhd/package/public/data; cp $P/skins/{old_asian_male,middleage_asian_male}/textures/*.png mh/; cp -r $P/proxies/clothes/male_casualsuit01 $P/proxies/clothes/male_casualsuit05 mh/; }
echo KIT READY
