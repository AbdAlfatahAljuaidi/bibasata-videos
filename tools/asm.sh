set -e; F=$1
read A T <<< $(python3 -c "
import json;d=json.load(open('timing.json'));print(d[0]['frames']/30,sum(s['frames'] for s in d)/30)")
ffmpeg -v error -y -i mix.wav -af "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,apad,atrim=duration=$T" -ac 2 j/m.wav
ffmpeg -v error -y -i j/m.wav -af "atrim=0:$A,afade=t=out:st=$(python3 -c "print($A-.12)"):d=0.12" j/m1.wav; ffmpeg -v error -y -i j/m.wav -af "atrim=$A,asetpts=PTS-STARTPTS" j/m2.wav
printf "file 'm1.wav'\nfile 'intro.wav'\nfile 'm2.wav'\nfile 'outro.wav'\n" > j/la.txt
(echo "file '../scenes/00.mp4'"; echo "file 'intro.mp4'"; ls scenes/??.mp4 | tail -n +2 | sed "s|.*|file '../&'|"; echo "file 'outro.mp4'") > j/l.txt
ffmpeg -v error -y -f concat -safe 0 -i j/la.txt -c copy j/all.wav
ffmpeg -v error -y -f concat -safe 0 -i j/l.txt -i j/all.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $F
ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv $F; ls -la $F; ffmpeg -v error -i $F -f null - && echo ok
