import sys;sys.path.insert(0,".")
import sys,subprocess,os
from sc import *
cv2.setNumThreads(1); new()
for n in map(int,sys.argv[1:]):
    o=f'scenes/{n:02d}'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf',os.environ.get('VCRF','19'),'-preset','veryfast','-threads','2',o+'.t.mp4'],stdin=subprocess.PIPE)
    for i in range(TM[n]['frames']): p.stdin.write(cv2.cvtColor(frame(n,i),cv2.COLOR_BGRA2RGB).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(o+'.t.mp4',o+'.mp4'); print(n,flush=True)
