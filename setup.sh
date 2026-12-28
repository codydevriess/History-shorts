#!/bin/bash
# Installs everything a fresh workspace needs.
set -e
pip install --break-system-packages -q cairocffi soundfile kokoro-onnx sherpa-onnx scipy 2>&1 | grep -v WARN || true
M=${MODELS:-$HOME/shorts-models}; mkdir -p $M; cd $M
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s $f ] || { curl -fsSL -o $f.part $B/$f && mv $f.part $f; }; done
[ -d sherpa-onnx-whisper-small ] || curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj
fc-list | grep -q Poppins || echo "WARNING: Poppins font missing, set VFONT to another bold font"
echo ready
