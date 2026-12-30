import numpy as np, soundfile as sf, json
from scipy.signal import lfilter, butter, sosfilt, resample_poly
SR=44100; T=json.load(open('timing.json')); tot=T[-1]['start']+T[-1]['frames']/30; N=int(round(tot*SR)); rs=np.random.RandomState(2)
v,_=sf.read('voice.wav'); v=resample_poly(v,2,1)[:N]; v=np.pad(v,(0,N-len(v)))
v=sosfilt(butter(2,85,'hp',fs=SR,output='sos'),v); v+=.25*sosfilt(butter(1,3200,'hp',fs=SR,output='sos'),v)
env=lambda n,a,d:np.minimum(1,np.arange(n)/(a*SR))*np.exp(-np.arange(n)/(d*SR))
sw=lambda f0,f1,d,c=1:np.sin(2*np.pi*np.cumsum(np.geomspace(f0,f1,int(d*SR)))/SR)
def noise(d,lo,hi): return sosfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),rs.randn(int(d*SR)))
def pop(): x=sw(330,900,.09); return x*env(len(x),.004,.04)*.5
def whoosh(d=.4): x=noise(d,400,2600); return x*np.sin(np.pi*np.linspace(0,1,len(x)))**2*.9
def thud(): x=sw(170,45,.35); return x*env(len(x),.002,.1)*1.1+noise(.35,80,500)*env(int(.35*SR),.002,.05)*.6
def ding(f=1318): t=np.arange(int(.9*SR))/SR; return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.5*t)+.2*np.sin(2*np.pi*f*2.76*t))*env(len(t),.002,.22)*.3
def bell(d): t=np.arange(int(d*SR))/SR; x=(np.sin(2*np.pi*2100*t)+.6*np.sin(2*np.pi*2790*t)+.3*np.sin(2*np.pi*4230*t)); g=.35+.65*np.abs(np.sin(np.pi*13*t)); return x*g*.16*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.05)
def tick(): x=noise(.03,1800,6000); return x*env(len(x),.001,.007)*1.3
def click(): return np.concatenate([tick(),np.zeros(1500),tick()*.7])
def truck():
    t=np.arange(int(1.5*SR))/SR; x=np.sign(np.sin(2*np.pi*np.cumsum(np.linspace(70,52,len(t)))/SR))*.3+rs.randn(len(t))*.25; x=sosfilt(butter(2,420,'lp',fs=SR,output='sos'),x)*np.sin(np.pi*t/1.5)**1.3
    h=(np.sin(2*np.pi*311*t)+np.sin(2*np.pi*392*t))*((t>.15)&(t<.6))*.13; return x*1.3+h
def drop(): x=sw(1100,240,.5); return x*env(len(x),.01,.3)*.3
def boing(): t=np.arange(int(.5*SR))/SR; return np.sin(2*np.pi*(170*t+9*np.sin(2*np.pi*9*t)/9))*env(len(t),.003,.15)*.6
def slurp(): x=sw(260,620,.6)*(.5+.5*np.sign(np.sin(2*np.pi*9*np.arange(int(.6*SR))/SR))); return x*.18
def rise(): x=sw(300,1200,.5); return x*np.linspace(0,1,len(x))*.22
def rumble(d): x=noise(d,50,240); return x*np.linspace(.1,1,len(x))*np.minimum(1,np.linspace(8,0,len(x)))*1.2
fx=np.zeros(N+SR*3)
P={s['name']:(s['start'],[p[0] for p in s['ph']],s['frames']/30) for s in T}
def at(n,t,x,g=1): i=int((P[n][0]+t)*SR); fx[i:i+len(x)]+=x*g
p=lambda n,i:P[n][1][i]
at('alarm',.45,bell(p('alarm',1)-.7),.55)
for i in range(8): at('alarm',p('alarm',1)+.1+i*.15,tick(),.6)
a=p('alarm',2)+.55; at('alarm',a,truck(),.75); at('alarm',a+.62,thud())
at('lazy',.35+.9,pop()); at('lazy',p('lazy',1)+.35,whoosh(.25)); at('lazy',p('lazy',1)+1.0,drop()); at('lazy',p('lazy',1)+1.05,ding()); at('lazy',p('lazy',2),pop()); at('lazy',p('lazy',2)+1.55,click(),1.4); at('lazy',p('lazy',2)+1.65,drop(),.7)
at('brain',.95,pop()); [at('brain',p('brain',1)+.3+.4*i,tick(),.5) for i in range(9)]; at('brain',p('brain',2)-.9,ding()); at('brain',p('brain',2)+.4,pop()); at('brain',p('brain',2)+1.9,thud(),.5)
at('phone',p('phone',0)+.2,bell(p('phone',1)+.15),.45); at('phone',p('phone',1)+.33,thud(),.6); at('phone',p('phone',1)+1.5,whoosh(.3)); at('phone',p('phone',1)+2.0,rise(),.7); [at('phone',p('phone',2)+.1+.12*i,tick(),.6) for i in range(15)]; at('phone',p('phone',2)+1.85,boing())
[at('light',.3+.2*i,pop(),.7) for i in range(3)]; at('light',p('light',1),ding()); at('light',p('light',2)+.35,whoosh(.55),1.2); at('light',p('light',2)+1.75,whoosh(.3)); at('light',p('light',2)+1.9,pop()); at('light',p('light',3),pop()); at('light',p('light',3)+1.2,ding(1568))
at('move',p('move',0),ding()); at('move',p('move',1)+.4,slurp()); 
j=p('move',1)+1.35; at('move',j,whoosh(.25)); [at('move',j+.33+.661*i,thud(),.3) for i in range(4)]; at('move',j+.4,drop(),.6)
l=p('desk',1)+1.75; at('desk',l-.55,rise(),.8); at('desk',l,thud(),1.1); at('desk',l+.03,boing()); at('desk',l+.3,pop())
at('trap',p('trap',0)+1.1,thud(),.6); at('trap',p('trap',1)+.3,pop()); at('trap',p('trap',1)+1.2,drop(),.5); at('trap',p('trap',2)+.05,pop()); at('trap',p('trap',2)+.25,pop()); at('trap',p('trap',2)+.75,boing(),.8); at('trap',p('trap',2)+1.05,whoosh(.6)); at('trap',p('trap',2)+1.85,ding()); at('trap',p('trap',3)+.1,thud(),.6); at('trap',p('trap',3)+1.0,whoosh(.6)); at('trap',p('trap',3)+1.35,rise(),.8)
at('five',.55,pop()); at('five',p('five',1)+.1,pop()); at('five',p('five',1)+1.2,click()); [at('five',p('five',1)+1.4+.25*i,tick(),.5) for i in range(8)]
at('five',p('five',2)+1.8,thud(),.6); [at('five',p('five',2)+2.4+.305*i,pop(),.55) for i in range(6)]; 
[at('pomo',.5+.2*i,tick(),.5) for i in range(12)]; at('pomo',p('pomo',0)+2.45,ding()); at('pomo',p('pomo',1),whoosh(.6)); at('pomo',p('pomo',1)+.7,thud(),.5); at('pomo',p('pomo',2)+.05,pop()); [at('pomo',p('pomo',2)+.8+.2*i,thud(),.4) for i in range(4)]
at('night',.65,pop()); [at('night',p('night',1)+.6+.35*i,ding([1046,1175,1318,1568][i]),.6) for i in range(4)]; at('night',p('night',1)+3.05,whoosh(.4)); at('night',p('night',1)+3.9,boing(),.7); at('night',p('night',2)+1.4,ding())
at('wheel',.85,pop()); at('wheel',p('wheel',1)+.6,rumble(2.4),.5); at('wheel',p('wheel',1)+1.3,pop()); at('wheel',p('wheel',1)+3.0,whoosh(.6),1.1); at('wheel',p('wheel',1)+3.0,rumble(1.6),.8)
at('end',.75,bell(1.75),.4); [at('end',p('end',0)+2.3+.1*i,pop(),.5) for i in range(6)]; at('end',p('end',0)+3.5,drop(),.8); at('end',p('end',1)-.1,whoosh(.3)); at('end',p('end',1)+.6,ding()); at('end',p('end',1)+.75,ding(1568)); at('end',p('end',1)+.9,ding(2093))
for n in('brain','light','desk','night','end'): at(n,-.2,whoosh(.4),.7)
fx=fx[:N]
# --- music: plucked, 104 bpm, original progression
b=60/104; mus=np.zeros(N+SR*4)
def pluck(m,d=1.1,br=.5):
    f=440*2**((m-69)/12); L=int(SR/f); e=np.zeros(int(d*SR)); e[:L]=rs.uniform(-1,1,L)
    x=lfilter([1],np.r_[1,np.zeros(L-1),-.4965,-.4965],e); x=lfilter([1-br],[1,-br],x); return x*np.minimum(1,np.linspace(12,0,len(x)))
_c={}
def pk(m,d=1.1):
    if (m,d) not in _c: _c[m,d]=pluck(m,d)
    return _c[m,d]
def ad(t,x,g): 
    i=int(t*SR)
    if i<N: mus[i:i+len(x)]+=x*g
ch=[(48,[60,64,67]),(45,[57,60,64]),(41,[57,60,65]),(43,[59,62,67])]; mel=[[76,None,79,76,None,74,72,None],[72,None,76,None,74,72,69,None],[69,72,None,77,None,76,72,None],[74,None,71,74,None,79,None,None]]
start=P['light'][0]; k=0; t=0
while t<tot:
    r,c=ch[k%4]; low=t<start and t>P['lazy'][0]
    ad(t,pk(r,1.6),.5); ad(t+2*b,pk(r+7,1.4),.4)
    for q in(0,1,1.5,2.5,3,3.5):
        for z,m in enumerate(c): ad(t+q*b+.012*z,pk(m),.15 if q%1 else .2)
    if not low and (k//4)%2==0 or t>P['wheel'][0]:
        for q,m in enumerate(mel[k%4]):
            if m: ad(t+q*b/2,pk(m),.3)
    if not low:
        for q in range(4):
            if q%2: x=noise(.08,1200,7000)*env(int(.08*SR),.001,.025); ad(t+q*b,x,.22)
            else: x=sw(120,50,.16); ad(t+q*b,x*env(len(x),.002,.06),.45)
    t+=4*b; k+=1
mus=mus[:N]; 
e=np.abs(v); L=int(.08*SR); e=lfilter([1/(.12*SR)],[1,-(1-1/(.12*SR))],e); duck=1-.55*np.clip(e/ .03,0,1)
f=np.ones(N); f[:SR//2]=np.linspace(0,1,SR//2); f[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR))**1.3
r=lambda x:np.sqrt(np.mean(x**2)); vr=r(v[np.abs(v)>.02])
mix=v/vr*.16+mus/r(mus)*.036*duck*f+fx*.17
sf.write('mix.wav',np.stack([mix,mix],1)/max(1,abs(mix).max()/.97),SR); print(tot,abs(mix).max())
