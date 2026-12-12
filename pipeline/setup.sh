#!/bin/bash
# One-time setup for a fresh cloud session: run from the pipeline folder.
set -e
cd "$(dirname "$0")"
npm i three@0.170.0 >/dev/null 2>&1
mkdir -p ~/.fonts && cp fonts/*.ttf ~/.fonts/ && fc-cache -f >/dev/null  # Comic Neue captions (v6 style)
pip install -q kokoro-onnx soundfile numpy
mkdir -p tts && cd tts
for f in onnx/model.onnx voices/af_alloy.bin voices/af_aoede.bin voices/af_bella.bin voices/af_heart.bin voices/af_jessica.bin voices/af_kore.bin voices/af_nicole.bin voices/af_nova.bin voices/af_river.bin voices/af_sarah.bin voices/af_sky.bin voices/am_adam.bin voices/am_echo.bin voices/am_eric.bin voices/am_fenrir.bin voices/am_liam.bin voices/am_michael.bin voices/am_onyx.bin voices/am_puck.bin voices/am_santa.bin voices/bf_alice.bin voices/bf_emma.bin voices/bf_isabella.bin voices/bf_lily.bin voices/bm_daniel.bin voices/bm_fable.bin voices/bm_george.bin voices/bm_lewis.bin; do
  [ -f "$(basename $f)" ] || curl -sfL -o "$(basename $f)" "https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/$f"
done
python3 -c "import numpy as np,glob,os;np.savez('voices.npz',**{os.path.basename(f)[:-4]:np.fromfile(f,dtype=np.float32).reshape(-1,1,256) for f in glob.glob('*.bin') if os.path.basename(f)!='voices.bin'});os.replace('voices.npz','voices.bin')"
echo "setup done"
