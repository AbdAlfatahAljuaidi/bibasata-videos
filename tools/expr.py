import parselmouth, numpy as np
from parselmouth.praat import call
SR=44100
def f0(x):
    p=parselmouth.Sound(x.astype('d'),SR).to_pitch_ac(0.01,75.,voicing_threshold=.5,pitch_ceiling=420.); f=p.selected_array['frequency']; return p.xs(),f
def lively(x,speed=1.09,rng=1.3,up=.4,lo=75,hi=420):
    """same voice: wider intonation around its own mean, a small lift, slightly faster (PSOLA)"""
    s=parselmouth.Sound(x.astype('d'),SR); m=call(s,'To Manipulation',.01,lo,hi); pt=call(m,'Extract pitch tier'); n=call(pt,'Get number of points')
    if n<4: return x
    P=[(call(pt,'Get time from index',i),call(pt,'Get value at index',i)) for i in range(1,n+1)]
    st=12*np.log2(np.array([p[1] for p in P])); mu=np.median(st); d=np.clip(st-mu,-9,9); new=mu+up+d*rng
    q=call('Create PitchTier','p',s.xmin,s.xmax)
    for (t,_),v in zip(P,new): call(q,'Add point',t,float(np.clip(2**(v/12),lo+5,hi+60)))
    call([m,q],'Replace pitch tier'); dt=call('Create DurationTier','d',s.xmin,s.xmax); call(dt,'Add point',.01,1/speed); call([m,dt],'Replace duration tier')
    y=call(m,'Get resynthesis (overlap-add)').values[0]; r=np.sqrt((x**2).mean())/max(1e-6,np.sqrt((y**2).mean())); return (y*r).astype('f')
def sd(x): _,f=f0(x); f=f[f>0]; return float(np.std(12*np.log2(f))),float(np.median(f))
