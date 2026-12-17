#!/bin/bash
# One-time setup for a fresh cloud session: run from the pipeline folder.
set -e
cd "$(dirname "$0")"
npm i three@0.170.0 >/dev/null 2>&1
pip install -q kokoro-onnx soundfile numpy librosa
mkdir -p tts && cd tts
for f in onnx/model.onnx onnx/model_quantized.onnx voices/am_eric.bin voices/am_adam.bin voices/am_liam.bin voices/am_echo.bin voices/am_onyx.bin voices/am_michael.bin voices/af_heart.bin voices/am_puck.bin voices/bm_george.bin voices/af_bella.bin voices/am_fenrir.bin; do
  [ -f "$(basename $f)" ] || curl -sfL -o "$(basename $f)" "https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/$f"
done
python3 -c "import numpy as np,glob,os;np.savez('voices.npz',**{os.path.basename(f)[:-4]:np.fromfile(f,dtype=np.float32).reshape(-1,1,256) for f in glob.glob('*.bin') if f!='voices.bin'});os.replace('voices.npz','voices.bin')"
cd ..
# real Roblox items (free, Roblox-made) + Roblox's default R6 animations -> rbx/assets (not committed: public repo)
python3 rbx/fetch.py 144075659 451221329 376548738 1772336109 2956239660 376526888 4047884046 382537569 144076436 382538503 382538059 144076760 4047886060 382537950 3670737444 398633812 398635081 398633584 382538503 607785314 144076358 398634487 398634295 398635338 382537702 382537806 >/dev/null || echo "roblox fetch failed (needs assetdelivery.roblox.com + fts.rbxcdn.com allowed)"
python3 rbx/anim.py >/dev/null || echo "roblox anim bake failed"
echo "setup done"
