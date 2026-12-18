#!/bin/sh
# Health and Environment loop (about 14 s), Pexels stock (see SOURCES.md). A stand-in until Alex's own fieldwork,
# workshop and report photographs arrive; those replace it (the page can take stills: build-two-door-pages.py, HC_STILLS).
# 17 Dec 2026: the waiting room and the road map were cut, and the shots slowed to about 2.8 s with half-second crossfades.
# Writing on a plan -> sticky-note sort -> hands across an outdoor table -> interview notes -> hand on a report's pie chart
# -> notes placed on a board.
# Writes the masters here and the web files, plus the poster still, to ../ (claude-docs/video/).
cd "$(dirname "$0")"
LOOK="eq=contrast=0.94:saturation=0.82:gamma=1.03"
NEU="colorbalance=rs=.01:bs=-.01"
WARM="colorbalance=rs=.05:gs=.01:bs=-.06:rm=.04:bm=-.05"
COOLFIX="colorbalance=rs=.08:gs=.02:bs=-.09:rm=.06:bm=-.07:rh=.04:bh=-.05"
CP="colorbalance=rs=.02:bs=-.03:rm=.02:bm=-.02"
FINISH="curves=all='0/0.04 0.25/0.26 0.75/0.75 1/0.96',colorbalance=rs=.03:gs=.01:bs=-.04:rm=.02:bm=-.02:rh=.04:gh=.01:bh=-.05,noise=alls=5:allf=t+u,format=yuv420p"
L=2.8; X=0.5   # shot length and crossfade, seconds
render() {  # $1 = width, $2 = height, $3 = output
  W=$1; H=$2
  N="scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=24,setsar=1,format=yuv420p"
  ffmpeg -v error -y \
   -ss 6.6 -t $L -i planning-7490440.mp4 \
   -ss 1.0 -t $L -i sort-6773874.mp4 \
   -ss 4.5 -t $L -i talk-8550931.mp4 \
   -ss 2.0 -t $L -i note-7467583.mp4 \
   -ss 1.0 -t $L -i health-9305621.mp4 \
   -ss 8.0 -t $L -i sort-7660490.mp4 \
   -filter_complex "[0:v]$N,$CP,$LOOK,setpts=PTS-STARTPTS[a];
   [1:v]$N,$NEU,$LOOK,setpts=PTS-STARTPTS[b];
   [2:v]$N,$WARM,$LOOK,setpts=PTS-STARTPTS[c];
   [3:v]$N,$COOLFIX,$LOOK,setpts=PTS-STARTPTS[d];
   [4:v]crop=1440:810:0:1450,$N,$CP,$LOOK,setpts=PTS-STARTPTS[e];
   [5:v]$N,$WARM,$LOOK,setpts=PTS-STARTPTS[f];
   [a][b]xfade=transition=fade:duration=$X:offset=2.3[ab];
   [ab][c]xfade=transition=fade:duration=$X:offset=4.6[ac];
   [ac][d]xfade=transition=fade:duration=$X:offset=6.9[ad];
   [ad][e]xfade=transition=fade:duration=$X:offset=9.2[ae];
   [ae][f]xfade=transition=fade:duration=$X:offset=11.5,$FINISH[out]" \
   -map "[out]" -an -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p "$3"
}
render 1600 900 master-loop-people.mp4        # desktop, 16:9
render 960 540 master-loop-people-phone.mp4   # phones and tablets
# Web files at a fixed rate (about 3 Mbps desktop, 1.5 Mbps phone: the stock sources are clean and hold up at a lower rate than the reels); re-encode from the masters, never from the web files.
web() { ffmpeg -v error -y -i "$1" -an -c:v libx264 -preset slow -b:v "$3" -maxrate "$4" -bufsize "$5" -profile:v high -pix_fmt yuv420p -movflags +faststart "$2"; }
web master-loop-people.mp4 ../people-loop.mp4 3M 3500k 6M
web master-loop-people-phone.mp4 ../people-loop-960.mp4 1500k 1800k 3M
ffmpeg -v error -y -ss 0.5 -i master-loop-people.mp4 -frames:v 1 -q:v 3 ../people-loop-still.jpg
