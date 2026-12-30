# run.sh <folders...> : wait for the voice files, then full video + short
cd /home/claude/v
for l in $*; do
 n=$(python3 -c "import scripts;print(sum(len(p) for _,p in getattr(scripts,'${l^^}')))")
 while [ $(ls $l/tts/*.wav | wc -l) -lt $n ]; do sleep 5; done; sleep 2
 rm -f $l/scenes/*; bash go.sh $l bibasata_$l.mp4 > $l/go.log 2>&1; echo "$l $(tail -1 $l/go.log) $(date +%T)" >> run.log
 bash s/go.sh $l >> run.log 2>&1; python3 s/short.py $l sheet >> run.log 2>&1
done; echo FIN >> run.log
