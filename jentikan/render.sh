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
