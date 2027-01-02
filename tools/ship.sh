# ship.sh NN : contact sheet, loudness, copy to the repo, refresh metadata, push
cd /home/claude/v/l$1; R=/home/claude/bibasata-videos; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 bibasata_l$1.mp4); mkdir -p chk; rm -f chk/*
for i in $(seq 0 34); do t=$(python3 -c "print(1.5+$i*($d-4)/35)"); ffmpeg -v error -y -ss $t -i bibasata_l$1.mp4 -frames:v 1 -vf scale=480:270 chk/$(printf %02d $i).jpg; done
python3 -c "
import cv2,glob,numpy as np
I=[cv2.imread(f) for f in sorted(glob.glob('chk/*.jpg'))]
S=np.vstack([np.hstack(I[i:i+5]) for i in range(0,len(I),5)]); cv2.imwrite('sheet.jpg',cv2.resize(S,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))"
ffmpeg -hide_banner -i bibasata_l$1.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
bash ../fit.sh bibasata_l$1.mp4 $R/v$1-long.mp4; cp thumb.jpg $R/v$1-thumb.jpg; cd ..; python3 meta_v.py | grep "2027-01-$1"; cp *.py *.sh long_meta.json $R/tools/; cp l$1/sc.py l$1/cues.py $R/tools/l$1/
cd $R; git add -A; git commit -qm "Long version v$1"; git push -q origin master 2>&1 | grep -v warning; curl -sI https://raw.githubusercontent.com/AbdAlfatahAljuaidi/bibasata-videos/master/v$1-long.mp4 | grep -iE "^HTTP|content-length"
