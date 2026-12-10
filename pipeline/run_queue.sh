#!/bin/bash
cd "$(dirname "$0")"
while pgrep -f "make_video.js" >/dev/null || pgrep -f "finish.py" >/dev/null; do sleep 5; done
while true; do did=0
 for f in stories/*.json; do n=$(basename "$f" .json); num=${n%%-*}
  if [ ! -f "out/$n/final.mp4" ]; then mkdir -p "out/$n"; echo "rendering $n"; did=1
    python3 tts.py "$n" >> "out/$n/render.log" 2>&1 || { echo "TTS FAILED $n"; continue; }; if [ -f "out/$n/raw.mp4" ] && grep -q "frames done" "out/$n/render.log"; then true; else node make_video.js "$n" 30 > "out/$n/render.log" 2>&1; fi && python3 finish.py "$n" >> "out/$n/render.log" 2>&1 || { echo "FAILED $n"; touch "out/$n/final.mp4.failed"; continue; }
  fi
  if [ -f "out/$n/final.mp4" ] && [ ! -f "/home/user/youtube/queue/$num.mp4" ]; then cp "out/$n/final.mp4" "/home/user/youtube/queue/$num.mp4"; ffmpeg -v error -y -i "out/$n/thumb.jpg" -vf scale=360:-1 "/home/user/youtube/queue/$num.jpg"; echo "queued $n"; fi
 done
 [ $did = 0 ] && break
done
echo QUEUE_DONE
