#!/bin/sh
# People-centered side of the split cover (~9 s): the healthcare and community shots from the home cover loop (build-loop-wide.sh), no restaurants.
# WIDE hospital waiting room -> hand on a report's pie chart -> interview notes -> two fingers meet on a map
# -> hands across an outdoor table -> writing on a plan -> sticky-note sort -> notes placed on a board
cd "$(dirname "$0")"
N="scale=1600:900:force_original_aspect_ratio=increase,crop=1600:900,fps=24,setsar=1,format=yuv420p"
LOOK="eq=contrast=0.94:saturation=0.82:gamma=1.03"
NEU="colorbalance=rs=.01:bs=-.01"
WARM="colorbalance=rs=.05:gs=.01:bs=-.06:rm=.04:bm=-.05"
COOLFIX="colorbalance=rs=.08:gs=.02:bs=-.09:rm=.06:bm=-.07:rh=.04:bh=-.05"
CP="colorbalance=rs=.02:bs=-.03:rm=.02:bm=-.02"
FINISH="curves=all='0/0.04 0.25/0.26 0.75/0.75 1/0.96',colorbalance=rs=.03:gs=.01:bs=-.04:rm=.02:bm=-.02:rh=.04:gh=.01:bh=-.05,noise=alls=5:allf=t+u,format=yuv420p"
D=1.1
ffmpeg -v error -y \
 -ss 0.0 -t 1.5 -i wide-health-37664701.mp4 \
 -ss 1.0 -t $D -i health-9305621.mp4 \
 -ss 2.0 -t $D -i note-7467583.mp4 \
 -ss 2.0 -t $D -i planning-7009786.mp4 \
 -ss 4.5 -t $D -i talk-8550931.mp4 \
 -ss 6.6 -t $D -i planning-7490440.mp4 \
 -ss 1.0 -t $D -i sort-6773874.mp4 \
 -ss 8.0 -t $D -i sort-7660490.mp4 \
 -filter_complex "[0:v]$N,$CP,$LOOK,setpts=PTS-STARTPTS[a];
 [1:v]crop=1440:810:0:1450,$N,$CP,$LOOK,setpts=PTS-STARTPTS[b];
 [2:v]$N,$COOLFIX,$LOOK,setpts=PTS-STARTPTS[c];
 [3:v]$N,$CP,$LOOK,setpts=PTS-STARTPTS[d];
 [4:v]$N,$WARM,$LOOK,setpts=PTS-STARTPTS[e];
 [5:v]$N,$CP,$LOOK,setpts=PTS-STARTPTS[f];
 [6:v]$N,$NEU,$LOOK,setpts=PTS-STARTPTS[g];
 [7:v]$N,$WARM,$LOOK,setpts=PTS-STARTPTS[h];
 [a][b][c][d][e][f][g][h]concat=n=8:v=1:a=0,$FINISH[out]" \
 -map "[out]" -an -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p master-loop-people.mp4
