#!/bin/sh
# Hospitality page loop (~10 s), from the restaurants' own Instagram reels (client/ig/). Rotates between rooms, kitchen, and service:
# Boise Post rooftop over downtown -> Sego kitchen crew -> Wood.Ash.Rye smoked cocktail -> Cielito margarita pour -> Wood.Ash.Rye bar -> Cielito rooftop at night -> Wood.Ash.Rye wine and plates at the table
# (ends before the reel cuts to diners' faces, slowed to about 0.8 s).
# Each vertical reel is cropped to a band centered on the action (C = center as a fraction of frame height), framed separately for
# the desktop file (16:9) and the phone file (3:2), so neither the page nor the browser has to crop further.
# Client footage: confirm use with each owner before launch.
cd "$(dirname "$0")/client/ig"
LOOK="eq=contrast=0.96:saturation=0.9:gamma=1.02"
FINISH="curves=all='0/0.03 0.25/0.26 0.75/0.75 1/0.97',colorbalance=rs=.02:bs=-.02:rh=.02:bh=-.03,noise=alls=5:allf=t+u,format=yuv420p"
render() {  # $1 = width, $2 = height, $3 = output
  W=$1; H=$2
  O="scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=24,setsar=1,format=yuv420p"
  # band: full width, height = width*H/W, centered at fraction C of the frame height (clamped to the frame)
  B() { echo "crop=iw:trunc(iw*$H/$W/2)*2:0:max(0\,min(ih-iw*$H/$W\,ih*$1-iw*$H/$W/2))"; }
  ffmpeg -v error -y \
   -ss 1.0 -t 1.6 -i 18-boise-skyline.mp4 \
   -ss 12.2 -t 1.1 -i 01-sego-night.mp4 \
   -ss 0.6 -t 1.1 -i 13-war-service.mp4 \
   -ss 0.1 -t 1.1 -i 10-cielito-bar.mp4 \
   -ss 20 -t 1.3 -i 14-war-mixology.mp4 \
   -ss 4.6 -t 1.3 -i 09-cielito-night.mp4 \
   -ss 10.8 -t 0.48 -i 13-war-service.mp4 \
   -filter_complex "[0:v]$O,$LOOK,setpts=PTS-STARTPTS[a];
   [1:v]$(B 0.37),$O,$LOOK,setpts=PTS-STARTPTS[b];
   [2:v]$(B 0.42),$O,$LOOK,setpts=PTS-STARTPTS[c];
   [3:v]$(B 0.52),$O,$LOOK,setpts=PTS-STARTPTS[d];
   [4:v]$(B 0.57),$O,$LOOK,setpts=PTS-STARTPTS[f];
   [5:v]$(B 0.62),$O,eq=gamma=1.35:brightness=.03,$LOOK,setpts=PTS-STARTPTS[g];
   [6:v]$(B 0.55),$O,$LOOK,setpts=1.7*(PTS-STARTPTS)[h];
   [a][b][c][d][f][g][h]concat=n=7:v=1:a=0,$FINISH[out]" \
   -map "[out]" -an -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p "../../$3"
}
render 1600 900 master-loop-hospitality.mp4        # desktop, 16:9
render 960 640 master-loop-hospitality-phone.mp4   # phones and tablets, 3:2
