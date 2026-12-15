#!/bin/bash
set -eo pipefail
export OMP_NUM_THREADS=4
../render ../rt.bin 1920 1080 0 4 929 397 0 25 0 450 0 .95 | ffmpeg -hide_banner -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 30 -i - -c:v libx264 -threads 2 -preset fast -crf 16 -pix_fmt yuv420p -movflags +faststart Renders/Turntable.mp4
ffprobe -v error -select_streams v -show_entries stream=width,height,duration,nb_frames,r_frame_rate,codec_name Renders/Turntable.mp4 > QA/Turntable.txt
ffmpeg -loglevel error -y -i Renders/Turntable.mp4 -vf 'select=not(mod(n\,56)),crop=930:1080,scale=350:-2,tile=3x3' -frames:v 1 QA/Stage-Reviews/06-Video.jpg
