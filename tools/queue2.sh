cd /home/claude/v
for p in f:bibasata_la_tahda i:bibasata_alnisyan j:bibasata_afkar_alistihmam; do
 l=${p%%:*}; [ $l = j ] && while ! grep -q "^DONE" tts2b.log; do sleep 5; done
 rm -f $l/scenes/*; bash go.sh $l ${p##*:}.mp4 > $l/go.log 2>&1; echo "$l done2 $(date +%T)" >> queue.log
done
