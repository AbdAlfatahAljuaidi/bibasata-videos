# chain.sh lNN ... : record each, then build each (build runs while the next one records)
cd /home/claude/v
for V in "$@"; do
 n=$(python3 -c "import scripts;print(sum(len(p) for _,p in getattr(scripts,'$V'.upper())))")
 while [ $(ls $V/tts/*.wav 2>/dev/null|wc -l) -lt $n ]; do python3 ttsf.py $V >> tts_$V.log 2>&1 || sleep 3; done
 (bash go.sh $V bibasata_$V.mp4 > $V/go.log 2>&1; echo FIN $V >> $V/go.log) &
done; wait; echo ALLDONE >> chain.log
