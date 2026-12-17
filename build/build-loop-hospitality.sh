#!/bin/sh
# Food and Beverage page loop (about 12 s), from the restaurants' own Instagram reels (client/ig/).
# Five shots of about 2.8 s each, joined by half-second crossfades (Dec 2026; the earlier cut ran seven shots in 8 s):
# Boise Post rooftop over downtown -> Sego kitchen crew -> the grill -> Wood.Ash.Rye bartender -> Cielito margarita in hand.
# Short shots are slowed slightly to fill their slot. Each vertical reel is cropped to a band centered on the action
# (C = center as a fraction of frame height), framed separately for the desktop file (16:9) and the phone file (3:2).
# Writes the masters here and the web files, plus the poster still, to ../ (claude-docs/video/).
cd "$(dirname "$0")/client/ig"
LOOK="eq=contrast=0.96:saturation=0.9:gamma=1.02"
FINISH="curves=all='0/0.03 0.25/0.26 0.75/0.75 1/0.97',colorbalance=rs=.02:bs=-.02:rh=.02:bh=-.03,noise=alls=5:allf=t+u,format=yuv420p"
L=2.8; X=0.5   # shot length and crossfade, seconds
render() {  # $1 = width, $2 = height, $3 = output
  W=$1; H=$2
  O="scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=24,setsar=1,format=yuv420p"
  B() { echo "crop=iw:trunc(iw*$H/$W/2)*2:0:max(0\,min(ih-iw*$H/$W\,ih*$1-iw*$H/$W/2))"; }
  ffmpeg -v error -y \
   -ss 0.8 -t $L -i 18-boise-skyline.mp4 \
   -ss 11.9 -t $L -i 01-sego-night.mp4 \
   -ss 0 -t 1.93 -i 06-shon-grill.mp4 \
   -ss 19.2 -t $L -i 14-war-mixology.mp4 \
   -ss 2.0 -t 1.63 -i 10-cielito-bar.mp4 \
   -filter_complex "[0:v]$O,$LOOK,setpts=PTS-STARTPTS,trim=duration=$L[a];
   [1:v]$(B 0.37),$O,$LOOK,setpts=PTS-STARTPTS,trim=duration=$L[b];
   [2:v]$(B 0.45),$O,$LOOK,setpts=1.45*(PTS-STARTPTS),fps=24,trim=duration=$L[c];
   [3:v]$(B 0.57),$O,$LOOK,setpts=PTS-STARTPTS,trim=duration=$L[d];
   [4:v]$(B 0.55),$O,$LOOK,setpts=1.72*(PTS-STARTPTS),fps=24,trim=duration=$L[e];
   [a][b]xfade=transition=fade:duration=$X:offset=2.3[ab];
   [ab][c]xfade=transition=fade:duration=$X:offset=4.6[abc];
   [abc][d]xfade=transition=fade:duration=$X:offset=6.9[abcd];
   [abcd][e]xfade=transition=fade:duration=$X:offset=9.2,$FINISH[out]" \
   -map "[out]" -an -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p "../../$3"
}
render 1600 900 master-loop-hospitality.mp4        # desktop, 16:9
render 960 640 master-loop-hospitality-phone.mp4   # phones and tablets, 3:2
cd ../..
web() { ffmpeg -v error -y -i "$1" -an -c:v libx264 -preset slow -crf 28 -profile:v high -pix_fmt yuv420p -movflags +faststart "$2"; }
web master-loop-hospitality.mp4 ../hospitality-loop.mp4
web master-loop-hospitality-phone.mp4 ../hospitality-loop-960.mp4
ffmpeg -v error -y -ss 0.5 -i master-loop-hospitality.mp4 -frames:v 1 -q:v 3 ../hospitality-loop-still.jpg
