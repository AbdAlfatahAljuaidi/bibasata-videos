# fit.sh in out : keep the file under GitHub's 100 MB
s=$(stat -c%s $1); if [ $s -lt 97000000 ]; then cp $1 $2; else d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $1); b=$(python3 -c "print(int(92e6*8/$d/1000-200))"); ffmpeg -v error -y -i $1 -c:v libx264 -preset faster -b:v ${b}k -maxrate 6000k -bufsize 9000k -c:a copy -movflags +faststart $2; fi; ls -la $2
