# after.sh lNN : wait for all wavs then build
cd /home/claude/v; V=$1; n=$(python3 -c "import scripts;print(sum(len(p) for _,p in getattr(scripts,'$V'.upper())))")
while [ $(ls $V/tts/*.wav 2>/dev/null|wc -l) -lt $n ] || pgrep -f "tts2.py $V" >/dev/null; do sleep 5; done
bash go.sh $V bibasata_$V.mp4 > $V/go.log 2>&1; echo FIN $V >> $V/go.log
