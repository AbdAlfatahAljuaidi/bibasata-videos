# preview: pv.sh <folder> ; two frames per phrase
cd /home/claude/v/$1; export PYTHONPATH=/home/claude/v/$1:/home/claude/v
[ -s timing.json ] && [ "$2" = real ] || (cd ..; python3 mkt.py $1 >/dev/null)
python3 - <<'P'
from sc import *; import sys
new(); ims=[]
for n,s in enumerate(TM):
    for a,b,_ in s['ph']:
        for f in((.35,.97) if b-a>1.2 else (.9,)):
            if s['name']=='end' and s['ph'].index([a,b,_])==2: continue
            im=frame(n,int((a+(b-a)*f)*30))[...,:3].copy(); im=cv2.resize(im,(560,315),interpolation=cv2.INTER_AREA); cv2.putText(im,f"{s['name']} {s['ph'].index([a,b,_])} {f}",(5,18),0,.5,(255,255,255),2); ims.append(im)
while len(ims)%4: ims.append(ims[0]*0)
cv2.imwrite('pv.jpg',np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]),[1,85])
import kit; kit.thumb(TH,THC)
P
