# usage: go.sh <letter> : timing+audio+render+join
cd /home/claude/v/$1; case $1 in l*) export VCRF=23;; esac; export PYTHONPATH=/home/claude/v/$1:/home/claude/v; U=$(echo $1 | tr a-z A-Z)
python3 ../asm.py $U && python3 cues.py || exit 1
N=$(python3 -c "import json;print(len(json.load(open('timing.json'))))")
python3 ../render.py $(seq 0 2 $((N-1))) & python3 ../render.py $(seq 1 2 $((N-1))) & wait
bash ../asm.sh $2
