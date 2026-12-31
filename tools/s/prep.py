# lively voice for the older videos: prep.py <src> <dst>
import sys,glob,os; sys.path.insert(0,'/home/claude/v')
from expr import *; import soundfile as sf
a,b=sys.argv[1:]; os.makedirs(b+'/tts',exist_ok=True); os.makedirs(b+'/scenes',exist_ok=True)
def trim(x):
    e=np.convolve(np.abs(x),np.ones(441)/441,'same'); nz=np.where(e>.006)[0]; x=x[max(0,nz[0]-900):nz[-1]+2600].copy(); x[-1200:]*=np.linspace(1,0,1200); x[:300]*=np.linspace(0,1,300); return x
for f in sorted(glob.glob(a+'/tts/*.wav')):
    x,_=sf.read(f); sf.write(b+'/tts/'+os.path.basename(f),trim(lively(x.astype('f'),1.09,1.4)),SR)
for q in glob.glob(a+'/*.py'): open(b+'/'+os.path.basename(q),'w').write(open(q).read())
for q in('fonts','model'): os.path.lexists(b+'/'+q) or os.symlink('/home/claude/v/'+q,b+'/'+q)
