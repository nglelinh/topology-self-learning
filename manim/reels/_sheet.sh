#!/bin/bash
# _sheet.sh out.png img1 img2 ... : ghép các khung (thu nhỏ 360px) thành một hàng/lưới 3 cột để xem nhanh
out=$1; shift
n=$#; cols=3; rows=$(( (n + cols - 1) / cols ))
args=(); for f in "$@"; do args+=(-i "$f"); done
fc=""; for i in $(seq 0 $((n-1))); do fc+="[$i:v]scale=360:640[v$i];"; done
inp=""; for i in $(seq 0 $((n-1))); do inp+="[v$i]"; done
layout=""; for i in $(seq 0 $((n-1))); do c=$((i%cols)); r=$((i/cols)); layout+="$((c*360))_$((r*640))|"; done
ffmpeg -y -loglevel error "${args[@]}" -filter_complex "${fc}${inp}xstack=inputs=$n:layout=${layout%|}:fill=black" "$out"
