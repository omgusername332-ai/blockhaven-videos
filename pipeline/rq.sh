#!/bin/bash
# render queue: ./rq.sh NNN-slug ... (waits for any running render, then tts+render+finish each)
cd "$(dirname "$0")"
for n in "$@"; do
  while pgrep -f "make_video.js" >/dev/null || pgrep -f "finish.py" >/dev/null; do sleep 10; done
  mkdir -p out/$n; python3 tts.py $n > out/$n/render.log 2>&1 && node make_video.js $n 30 >> out/$n/render.log 2>&1 && python3 finish.py $n >> out/$n/render.log 2>&1; echo RENDER_END >> out/$n/render.log
done
