#!/bin/bash
# parallel renderer: ./worker2.sh NNN ... (no waiting on the main queue)
cd "$(dirname "$0")"
for a in "$@"; do f=$(ls stories/$a*.json); n=$(basename $f .json); num=${n%%-*}; mkdir -p out/$n
 echo "$(date +%T) w2 start $n"; python3 tts.py $n >> out/$n/render.log 2>&1
 node make_video.js $n 30 > out/$n/render.log 2>&1 && python3 finish.py $n >> out/$n/render.log 2>&1 && cp out/$n/final.mp4 /home/user/youtube/queue/$num.mp4 && ffmpeg -v error -y -i out/$n/thumb.jpg -vf scale=360:-1 /home/user/youtube/queue/$num.jpg && echo "$(date +%T) w2 queued $n" || echo "w2 FAILED $n"
done; echo W2_DONE
