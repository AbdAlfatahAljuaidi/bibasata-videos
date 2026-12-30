cd /home/claude/v
for p in e:bibasata_hatifuk f:bibasata_la_tahda g:bibasata_aljulus_wahdak h:bibasata_almuqarana i:bibasata_alnisyan j:bibasata_afkar_alistihmam; do
 l=${p%%:*}; U=$(echo $l | tr a-z A-Z)
 n=$(python3 -c "import scripts;print(sum(len(q[1]) for q in getattr(scripts,'$U')))")
 while [ $(ls $l/tts | wc -l) -lt $n ]; do sleep 5; done; sleep 3
 bash go.sh $l ${p##*:}.mp4 > $l/go.log 2>&1; echo "$l done $(date +%T)" >> queue.log
done
