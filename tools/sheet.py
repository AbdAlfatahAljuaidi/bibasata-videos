import sys;sys.path.insert(0,".")
import sys,time
from sc import *
new(); ims=[]
for a in sys.argv[2:]:
    n,t=a.split(':'); im=frame(int(n),int(float(t)*30))[...,:3].copy()
    im=cv2.resize(im,(800,450),interpolation=cv2.INTER_AREA); cv2.putText(im,a,(5,18),0,.55,(255,255,255),2); ims.append(im)
if len(ims)%2: ims.append(ims[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(ims[i:i+2]) for i in range(0,len(ims),2)]),[1,88])
