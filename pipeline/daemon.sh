#!/bin/bash
# renders stories listed in pending.txt (one NNN per line), in order, forever
cd "$(dirname "$0")"
until grep -q QUEUE_DONE /tmp/claude-0/s/806750102335/scratchpad/queue2.log 2>/dev/null; do sleep 15; done
while true; do
 n=$(head -1 pending.txt 2>/dev/null)
 if [ -n "$n" ]; then echo "$(date +%T) start $n"; ./run_queue.sh $n; sed -i '1d' pending.txt; echo "$(date +%T) done $n"; else sleep 20; fi
done
