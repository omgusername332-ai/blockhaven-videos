#!/bin/bash
# usage: ./pagecopy.sh NNN ... -> scratch pub/NNN.mp4 (<14MB, 720p) + jpg for the queue page
P=/tmp/claude-0/s/806750102335/scratchpad/pub; mkdir -p $P
for n in "$@"; do f=/home/user/youtube/queue/$n.mp4; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
 vb=$(python3 -c "print(max(400,int(13.2*8192/$d-130)))")
 ffmpeg -v error -y -i $f -vf scale=720:1280 -c:v libx264 -preset medium -b:v ${vb}k -maxrate $((vb*2))k -bufsize $((vb*2))k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart $P/$n.mp4
 cp /home/user/youtube/queue/$n.jpg $P/; ls -la $P/$n.mp4 | awk '{print $5, $9}'; done
cp /home/user/youtube/queue/queue.json $P/
