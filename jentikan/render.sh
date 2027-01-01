#!/usr/bin/env bash
set -euo pipefail
URL=$(sed -n 1p jentikan/job.txt)
MBPS=$(sed -n 2p jentikan/job.txt)
echo "input=$URL target=${MBPS}Mbps 1080x1920 30fps"
curl -L --fail -o input.mp4 "$URL"
ls -l input.mp4
# Potong hening: buang jeda >0,6 dtk di bawah -40dB, sama seperti Edit Jentikan
ffmpeg -y -i input.mp4 -vf "silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.1,areverse,silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.1,areverse,scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p" -af "silenceremove=start_periods=-1:start_threshold=-40dB:start_silence=0.6:stop_periods=-1:stop_threshold=-40dB:stop_silence=0.6" -c:v libx264 -preset medium -b:v ${MBPS}M -minrate ${MBPS}M -maxrate ${MBPS}M -bufsize ${MBPS}M -x264-params nal-hrd=cbr:force-cfr=1 -r 30 -c:a aac -b:a 128k -movflags +faststart hasil-jentikan.mp4 || \
ffmpeg -y -i input.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p" -c:v libx264 -preset medium -b:v ${MBPS}M -minrate ${MBPS}M -maxrate ${MBPS}M -bufsize ${MBPS}M -x264-params nal-hrd=cbr:force-cfr=1 -r 30 -c:a aac -b:a 128k -movflags +faststart hasil-jentikan.mp4
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=codec_name,width,height,avg_frame_rate,nb_read_frames -show_entries format=duration,size,bit_rate -of default=noprint_wrappers=1 hasil-jentikan.mp4 | tee laporan.txt
ffmpeg -y -v error -i hasil-jentikan.mp4 -vf "fps=1/5,scale=270:480,tile=7x1" -frames:v 1 contact.jpg
ls -l hasil-jentikan.mp4 contact.jpg laporan.txt

# Tes adegan Tons 2.5D Three.js
if [ -f tons25d/scene.html ]; then
  npm init -y >/dev/null 2>&1 || true
  npm i playwright-core >/dev/null
  npx playwright-core install --with-deps chromium
  node tons25d/record.mjs
  ffmpeg -y -framerate 30 -i frames25d/f%04d.png -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -preset medium -b:v 8M -minrate 8M -maxrate 8M -bufsize 8M -x264-params nal-hrd=cbr:force-cfr=1 -r 30 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart tons-25d.mp4
  ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=codec_name,width,height,avg_frame_rate,nb_read_frames -show_entries format=duration,size,bit_rate -of default=noprint_wrappers=1 tons-25d.mp4 | tee laporan-25d.txt
  ffmpeg -y -v error -i tons-25d.mp4 -vf "fps=1,scale=270:480,tile=6x1" -frames:v 1 contact-25d.jpg
  ls -l tons-25d.mp4 contact-25d.jpg laporan-25d.txt
fi
