#!/usr/bin/env bash
set -euo pipefail
DUR="${1:-300}"
mkdir -p out work assets
cat assets-b64/parts/klip1.* | base64 -d > assets/ep1-klip1.mp4
cat assets-b64/parts/raphael.* | base64 -d > assets/ep1-raphael.mp4
i=0; : > work/list.txt
for f in assets/*.mp4; do
  ffmpeg -y -v error -i "$f" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" -an -c:v libx264 -preset medium -crf 20 "work/klip$i.mp4"
  echo "file 'klip$i.mp4'" >> work/list.txt; i=$((i+1))
done
ffmpeg -y -v error -stream_loop -1 -f concat -safe 0 -i work/list.txt -t "$DUR" -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p out/cerita-aneh-5menit.mp4
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 out/cerita-aneh-5menit.mp4
