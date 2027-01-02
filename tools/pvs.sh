# pvs.sh lNN [name...] : one frame per phrase, 6 columns
cd /home/claude/v; bash pv.sh $1 2>&1 | tail -12; cd $1; rm -f pv?.jpg; PYTHONPATH=.:.. python3 - "${@:2}" <<'P'
import sys
from sc import *
new(); I=[]
for n,s in enumerate(TM):
    if sys.argv[1:] and s['name'] not in sys.argv[1:]: continue
    for k,(a,b,_) in enumerate(s['ph'][:2] if s['name']=='end' else s['ph']):
        f=cv2.resize(frame(n,int((a+(b-a)*.93)*30))[...,:3].copy(),(400,225)); cv2.putText(f,f"{s['name']}{k}",(4,14),0,.45,(255,255,255),2); cv2.putText(f,f"{s['name']}{k}",(4,14),0,.45,(0,0,0),1); I.append(f)
while len(I)%6: I.append(I[0]*0)
S=np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]); print(S.shape); cv2.imwrite('pv0.jpg',S)
P
ls tts|wc -l
