cd /home/claude/v
while [ $(ls l13/tts/*.wav | wc -l) -lt 85 ]; do sleep 5; done; sleep 8; bash chain.sh l14 l15
