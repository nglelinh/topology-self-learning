#!/bin/bash
# render_parallel.sh <file.py> <Scene> <tổng giây> <số tiến trình> <slug>
# Chia [0, tổng] thành các đoạn FX_RANGE, render song song (mỗi đoạn một tiến trình manim), nối không mã hoá lại,
# rồi nén ra ../../public/videos/reels/<slug>_vi.mp4 (1080x1920, 30 fps, crf 22, bloom nhẹ + hạt nhiễu tĩnh, faststart, không tiếng).
set -euo pipefail
cd "$(dirname "$0")"
FILE=$1; SCENE=$2; TOTAL=$3; JOBS=$4; SLUG=$5
MANIM=${MANIM:-$HOME/teaching/.venv-manim/bin/manim}
STEM=$(basename "$FILE" .py)
mkdir -p _parts
rm -f _parts/${STEM}_*.mp4
pids=()
for k in $(seq 0 $((JOBS-1))); do
  a=$(python3 -c "print(round($TOTAL*$k/$JOBS*30)/30)")
  b=$(python3 -c "print(round($TOTAL*($k+1)/$JOBS*30)/30)")
  FX_RANGE=$a,$b "$MANIM" -qh --frame_rate 30 --disable_caching --media_dir _parts/m$k -o ${STEM}_part$k "$FILE" "$SCENE" > _parts/${STEM}_part$k.log 2>&1 &
  pids+=($!)
done
for p in "${pids[@]}"; do wait $p || { echo "part failed"; exit 1; }; done
: > _parts/${STEM}_list.txt
for k in $(seq 0 $((JOBS-1))); do echo "file '$PWD/_parts/m$k/videos/$STEM/1920p30/${STEM}_part$k.mp4'" >> _parts/${STEM}_list.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i _parts/${STEM}_list.txt -c copy _parts/${STEM}_full.mp4
BLOOM="format=gbrp,split[a][b];[b]gblur=sigma=14[bl];[a][bl]blend=all_mode=screen:all_opacity=0.30,noise=alls=3:allf=u"   # noise tĩnh nhẹ chống banding; blend trên RGB (gbrp); blend trên yuv làm ám tím
mkdir -p ../../public/videos/reels
ffmpeg -y -loglevel error -i _parts/${STEM}_full.mp4 -vf "$BLOOM,format=yuv420p" -c:v libx264 -crf ${CRF:-22} -preset slow \
  -pix_fmt yuv420p -r 30 -movflags +faststart -an ../../public/videos/reels/${SLUG}_vi.mp4
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact ../../public/videos/reels/${SLUG}_vi.mp4
