#!/bin/bash
# Contrôle d'un film fini :  bash film_qa.sh <film.mp4> <planche.jpg>   (durée, format, volume, silences, noir, image figée, planche d'images)
f=$1; o=$2
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate:format=duration,size -of default=nw=1 "$f" | tr '\n' ' '; echo
ffmpeg -hide_banner -nostats -i "$f" -vn -af "ebur128=peak=true,silencedetect=n=-45dB:d=1.2" -f null - 2>&1 | grep -E "silence_(start|end)|^ +(I|LRA|Peak):" 
ffmpeg -hide_banner -nostats -i "$f" -an -vf "scale=320:-1,blackdetect=d=0.3:pix_th=0.06,freezedetect=n=-60dB:d=2.5" -f null - 2>&1 | grep -E "black_start|freeze_(start|duration)" | cut -c1-140
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); [ -n "$o" ] && ffmpeg -v error -y -i "$f" -vf "fps=60/$d,scale=320:-1,tile=6x10" -frames:v 1 "$o"
