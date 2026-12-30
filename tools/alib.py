import numpy as np, soundfile as sf, json, mido, subprocess, random
from scipy.signal import butter, sosfilt, resample_poly
SR=44100; TM=json.load(open('timing.json')); tot=TM[-1]['start']+TM[-1]['frames']/30; N=int(round(tot*SR)); rs=np.random.RandomState(2); random.seed(5)
P={s['name']:(s['start'],[q[0] for q in s['ph']],s['frames']/30) for s in TM}
A=lambda n,i=None,o=0:P[n][0]+(P[n][1][i] if i is not None else 0)+o
# ---------------- score, 100 bpm
B=.6; ev=[]  # (time,dur,ch,note,vel)
PR=dict(piano=(0,0),pizz=(1,45),mar=(2,12),bass=(3,32),str=(4,48),trem=(5,44),cel=(6,10),kal=(7,108),bsn=(8,70),harp=(10,46),gtr=(11,24),vib=(12,11),choir=(13,91),clar=(14,71),timp=(15,47))
def n(i,t,d,note,v):
    if 0<=t<tot: ev.append((t+random.uniform(-.006,.008),d,PR[i][0] if i!='dr' else 9,note,int(max(1,min(120,v+random.uniform(-6,6))))))
CH={'Am':(45,[57,60,64]),'F':(41,[57,60,65]),'C':(36,[55,60,64]),'G':(43,[55,59,62]),'Dm':(38,[57,62,65]),'E':(40,[56,59,64]),'Em':(40,[55,59,64])}
def groove(t0,t1,prog=('Am','F','C','G'),lead='mar',full=1,seed=0,mel=True,drums=True):
    r=random.Random(seed); t=t0; k=0
    motif=[[(0,76),(.75,74),(1.5,72),(2.5,69),(3,72)],[(0,72),(.75,69),(1.5,65),(2.5,69),(3.5,72)],[(0,67),(.75,72),(1.5,76),(2.5,79),(3,76)],[(0,74),(.75,71),(1.5,67),(2.5,71),(3,74),(3.5,76)]]
    while t<t1-.05:
        b,c=CH[prog[k%len(prog)]]; e=min(t+4*B,t1)
        def pt(i,q,d,m,v):
            if t+q*B<t1-.04: n(i,t+q*B,d,m,v)
        for q,m in((0,b),(1.5,b),(2,b+7),(3.5,b+12 if r.random()<.4 else b+7)): pt('bass',q,.45,m,84)
        for q in(1,1.5,2.5,3) if k%2 else (1,2.5,3): [pt('pizz',q,.25,m+12,58) for m in c]
        for q in(0,.5,1,1.5,2,2.5,3,3.5): pt('gtr',q,.5,c[(int(q*2)*2)%3]+(12 if q%1 else 0),42)
        if mel and (k%4!=3 or full>1): [pt(lead,q,.5,m,72) for q,m in motif[k%4]]
        if drums:
            for q in range(8): pt('dr',q/2,.1,42,34+16*(q%2==0))
            pt('dr',0,.1,36,74); pt('dr',2.5,.1,36,62); pt('dr',1,.1,37,58); pt('dr',3,.1,37,62); pt('dr',3.75,.1,70,40)
        t+=4*B; k+=1
def pad(t0,t1,notes,v=50,i='str'): [n(i,t0,t1-t0,m,v) for m in notes]
def tension(t0,t1,root=45):
    pad(t0,t1,[root,root+7],52,'trem'); pad(t0+.6,t1,[root+13],40,'trem'); t=t0
    while t<t1-.3: n('timp',t,.4,root-12+12,46); n('timp',t+.22,.4,root,34); t+=1.2
def emo(t0,t1,prog,v=60,strs=True,step=.5):
    t=t0;k=0; d=4*B if t1-t0>5 else 4*B
    while t<t1-.05:
        b,c=CH[prog[k%len(prog)]]; e=min(t+d,t1+.4); n('piano',t,e-t,b,v); 
        ar=[c[0],c[1],c[2],c[1]+12,c[2],c[1],c[2],c[0]+12]
        for q in range(int(4/step)):
            if t+q*step*B<t1-.05: n('piano',t+q*step*B,.8,ar[q%8]+12,v-10+6*(q%4==0))
        if strs: pad(t,e,[b+12]+[m for m in c],46)
        t+=d;k+=1

def hit_(t,root=36,ch=(60,64,67,72)):
    n('timp',t,1.4,root,108); n('dr',t,1,49,72); [n('harp',t+.045*i,1.6,m,80) for i,m in enumerate((48,55,60,64,67,72,76,79,84))]; pad(t,t+1.6,[root+12]+list(ch),66)

def sneaky(t0,t1,seq=(45,None,52,None,45,57,52,None,41,None,48,None,43,None,50,52),lead=True):
    t=t0;q=0
    while t<t1-.1:
        m=seq[q%len(seq)]; m and n('bass',t,.28,m,86); m and n('pizz',t,.2,m+24,62)
        if q%4==2: [n('pizz',t,.2,z,52) for z in ((69,72,76) if q%16<8 else (65,69,72) if q%16<12 else (67,71,74))]
        n('dr',t,.1,42,34+12*(q%2==0)); (q%4==0) and n('dr',t,.1,36,66); (q%4==2) and n('dr',t,.1,37,54)
        if lead and q%8 in(0,3,6): n('mar',t,.4,[76,72,74][(q//3)%3],66)
        t+=.3;q+=1
def outro_(x):
    for j_,c in enumerate(('F','G','C')):
        t=x+.75*j_; b,cc=CH[c]; d=.8 if j_<2 else 2.2; pad(t,t+d,[b+12]+cc+[cc[2]+12],70); n('bass',t,d,b,88); [n('piano',t+.19*q,.9,[cc[0],cc[1],cc[2],cc[1]+12][q%4]+12,72) for q in range(4 if j_<2 else 1)]; n('dr',t,.1,36,74)
    n('dr',x+1.5,1,49,60)
def render():
    global mus
    m=mido.MidiFile(ticks_per_beat=1000); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=1000000))
    VOL=dict(str=78,trem=80,bass=104,piano=108,pizz=108,mar=104,gtr=84,choir=70)
    msgs=[(0,0,mido.Message('program_change',channel=c,program=p)) for k,(c,p) in PR.items()]+[(0,1,mido.Message('control_change',channel=c,control=7,value=VOL.get(k,100))) for k,(c,p) in PR.items()]+[(0,1,mido.Message('control_change',channel=c,control=91,value=60)) for k,(c,p) in PR.items()]+[(0,1,mido.Message('control_change',channel=c,control=10,value=v)) for c,v in((1,44),(2,84),(11,88),(6,74),(12,46))]+[(0,0,mido.Message('program_change',channel=9,program=8))]
    for t,d,c,nn,v in ev: msgs+=[(t,3,mido.Message('note_on',channel=c,note=nn,velocity=v)),(t+max(.05,d),2,mido.Message('note_off',channel=c,note=nn))]
    msgs.sort(key=lambda z:(round(z[0]*1000),z[1])); last=0
    for t,_,x in msgs: k=round(t*1000); tr.append(x.copy(time=k-last)); last=k
    m.save('m.mid'); subprocess.run(['fluidsynth','-ni','-q','-g','0.7','-R','1','-C','1','-r','44100','-F','m.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','m.mid'],check=True,capture_output=True)
    mus,_=sf.read('m.wav'); mus=mus[:N]; mus=np.pad(mus,((0,N-len(mus)),(0,0)))
    
# ---------------- effects
env=lambda n,a,d:np.minimum(1,np.arange(n)/(a*SR))*np.exp(-np.arange(n)/(d*SR))
sw=lambda f0,f1,d:np.sin(2*np.pi*np.cumsum(np.geomspace(f0,f1,int(d*SR)))/SR)
def noise(d,lo,hi): return sosfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),rs.randn(int(d*SR)))
def pop(f=1): x=sw(300*f,820*f,.07); return x*env(len(x),.003,.03)*.45
def whoosh(d=.45): x=noise(d,300,1900)+.4*noise(d,1500,5000); return x*np.sin(np.pi*np.linspace(0,1,len(x))**.7)**2*.8
def thud(): x=sw(130,42,.4); return x*env(len(x),.002,.11)*1.2+noise(.4,90,700)*env(int(.4*SR),.001,.05)*.7
def slap(): return noise(.14,300,3500)*env(int(.14*SR),.001,.022)*1.2
def step(): return noise(.09,120,900)*env(int(.09*SR),.002,.018)*.9
def click(): return np.concatenate([noise(.03,1500,7000)*env(int(.03*SR),.0005,.005)*1.6,np.zeros(2200),noise(.04,900,5000)*env(int(.04*SR),.0005,.008)*1.4])
def lampon(): x=np.concatenate([thud()[:9000]*.5+np.pad(click(),(0,9000))[:9000]*.8]); t=np.arange(int(.5*SR))/SR; h=np.sin(2*np.pi*100*t)*np.exp(-t*6)*.12; h[:9000]+=x; return h
def paperf(): return sum(np.pad(noise(.06,1800,8000)*env(int(.06*SR),.002,.015),(int(i*.07*SR),int((9-i)*.07*SR))) for i in range(10))*.35
def flutter(): t=np.arange(int(1.*SR))/SR; return noise(1.,500,2500)[:len(t)]*(np.sin(2*np.pi*13*t)>0)*np.exp(-t*2)*.35
def sirenx(d): t=np.arange(int(d*SR))/SR; f=620+230*np.sin(2*np.pi*1.7*t); x=np.sin(2*np.pi*np.cumsum(f)/SR); x=np.tanh(2*x)*.5; return sosfilt(butter(2,2200,'lp',fs=SR,output='sos'),x)*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.3)
def fireN(d): x=noise(d,200,1500)*.10; k=np.zeros(len(x)); 
def firex(d):
    x=noise(d,150,900)*.10; 
    for i in range(int(d*11)): j=rs.randint(0,len(x)-900); x[j:j+900]+=rs.randn(900)*np.exp(-np.arange(900)/110)*rs.uniform(.05,.35)
    return x*np.minimum(1,np.linspace(0,6,len(x)))*np.minimum(1,np.linspace(6,0,len(x)))
def drawerx(): x=noise(.5,150,900)*np.linspace(.2,1,int(.5*SR))*.5; y=np.pad(x,(0,9000)); y[len(x)-300:len(x)-300+8000]+=thud()[:8000]*.6; return y
def door(): x=sw(210,330,.45)*(.5+.5*np.sin(2*np.pi*31*np.arange(int(.45*SR))/SR)); return x*env(len(x),.05,.3)*.16
def cheer(d=1.6): t=np.linspace(0,1,int(d*SR)); x=noise(d,500,2600)*.5+sum(noise(d,f,f*1.15) for f in(600,900,1300))*.6; return x*np.minimum(1,t*7)*(1-t)**1.2*.55
def gasp(): x=noise(.45,700,3200); return x*np.linspace(0,1,len(x))**1.5*np.minimum(1,np.linspace(14,0,len(x)))*.5
fx=np.zeros(N+4*SR)
def at(t,x,g=1.): i=int(t*SR); (i>=0) and fx.__setitem__(slice(i,i+len(x)),fx[i:i+len(x)]+x*g)

def splash(): x=noise(.9,300,3800)*env(int(.9*SR),.004,.2)*1.3; b=sw(500,130,.4)*env(int(.4*SR),.01,.12)*.5; x[:len(b)]+=b; return x
def boom(): return noise(1.1,50,380)*env(int(1.1*SR),.002,.28)*1.5+np.pad(noise(.5,900,5000)*env(int(.5*SR),.05,.16)*.4,(int(.1*SR),int(1.1*SR)-int(.5*SR)-int(.1*SR)))
def rumbleR(d): x=noise(d,45,420); t=np.linspace(0,1,len(x)); return x*np.minimum(1,t*3)*(1-t)**.7*1.5
def fallw(d=1.6): return sw(1500,220,d)*np.minimum(1,np.linspace(0,12,int(d*SR)))*np.linspace(1,.3,int(d*SR))*.2
def snip(): return np.concatenate([noise(.05,2500,8000)*env(int(.05*SR),.004,.012),np.zeros(1500),noise(.04,3000,9000)*env(int(.04*SR),.001,.008)*1.2])
def typ(): return noise(.03,700,4500)*env(int(.03*SR),.0005,.006)*1.2
def ding(f=1318): t=np.arange(int(.9*SR))/SR; return (np.sin(2*np.pi*f*t)+.45*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*4)+.15*np.sin(2*np.pi*f*3.9*t)*np.exp(-t*9))*env(len(t),.002,.24)*.28
def snore(): t=np.arange(int(1.1*SR))/SR; return noise(1.1,90,600)[:len(t)]*(.5+.5*np.sign(np.sin(2*np.pi*27*t)))*np.sin(np.pi*t/1.1)**2*.6

def knock(): return np.concatenate([np.pad(noise(.12,90,900)*env(int(.12*SR),.001,.025)*2.2,(0,int(.13*SR))) for _ in range(3)])
def shutter(): return np.concatenate([click()[:3000],np.zeros(1500),noise(.05,1500,8000)*env(int(.05*SR),.001,.012)*1.3])
def growl(d=1.2): t=np.arange(int(d*SR))/SR; x=np.tanh(3*np.sin(2*np.pi*(58+8*np.sin(2*np.pi*5*t))*t))*.4+noise(d,60,400)[:len(t)]*.7; return x*np.sin(np.pi*t/d)**.7
def trainx(d=2.2): t=np.arange(int(d*SR))/SR; x=noise(d,80,700)[:len(t)]*(.4+.6*(np.sin(2*np.pi*7*t)>0)); return x*np.sin(np.pi*t/d)*.8
def horn(): t=np.arange(int(.8*SR))/SR; return sum(np.tanh(2*np.sin(2*np.pi*f*t)) for f in(311,370,466))*np.minimum(1,t*20)*np.minimum(1,(.8-t)*8)*.10
def sad(): return np.concatenate([sw(f,f*.93,.26)*np.minimum(1,np.linspace(0,12,int(.26*SR)))*np.linspace(1,.2,int(.26*SR)) for f in(392,370,349,311)])*.16
def whooshes():
    for nm in list(P)[1:]: at(P[nm][0]-.16,whoosh(.3),.35)
def mixdown():
    global fx
    fx=fx[:N]
    # ---------------- mix
    v,_=sf.read('voice.wav'); v=v[:N]; v=np.pad(v,(0,N-len(v))); v=sosfilt(butter(2,75,'hp',fs=SR,output='sos'),v); v=v+.22*sosfilt(butter(1,3500,'hp',fs=SR,output='sos'),v)+.12*sosfilt(butter(1,[110,220],'bp',fs=SR,output='sos'),v)
    rm=np.sqrt(sosfilt(butter(1,8,'lp',fs=SR,output='sos'),v*v).clip(1e-9)); vr=np.sqrt(np.mean(v[rm>.02]**2)); c=np.where(rm>vr,(rm/vr)**-.45,1.); v=v*c; vr=np.sqrt(np.mean(v[rm>.02]**2))
    a=(rm>.015).astype('f'); a=sosfilt(butter(1,2.2,'lp',fs=SR,output='sos'),np.concatenate([a[int(.12*SR):],np.zeros(int(.12*SR))])).clip(0,1); duck=1-.52*a
    mr=np.sqrt(np.mean(mus**2)); f=np.ones(N); f[-int(.5*SR):]=np.linspace(1,0,int(.5*SR))
    sl=np.stack([fx,np.roll(fx,int(.009*SR))],1)
    mix=(v/vr*.15)[:,None]+mus/mr*.050*duck[:,None]*f[:,None]+sl*.15*(1-.25*a)[:,None]
    mix=np.tanh(mix*1.05)/1.05; sf.write('mix.wav',mix/max(1,np.abs(mix).max()/.97),SR); print(tot,len(ev),np.abs(mix).max())
    

def frac(n,i,f):
    q=[s for s in TM if s['name']==n][0]; return q['start']+lp_(q['ph'][i][0],q['ph'][i][1],f)
def lp_(a,b,k): return a+(b-a)*k
def reveal(x,major=True): hit_(x,36 if major else 33,(60,64,67,72) if major else (56,60,63,68))
def closing(t0):
    outro_(t0)
def bed(plan):
    """plan: list of (scene, kind, args) contiguous sections"""
    names=list(P)
    for nm,kind,*a in plan:
        t0=P[nm][0]+.02; t1=t0+P[nm][2]-.05
        if kind=='g': groove(t0,t1,a[0],a[1],full=2,seed=a[2])
        elif kind=='e': emo(t0,t1,a[0],a[1] if len(a)>1 else 62)
        elif kind=='s': sneaky(t0,t1,lead=len(a)>0)
        elif kind=='t': tension(t0,t1,a[0])
def endfx(n='end',typ_n=16,d1=.25,done=.7):
    at(A(n,1,d1),pop(.7)); [at(A(n,1,d1+.55+.095*i),typ(),.7) for i in range(typ_n)]; at(A(n,2,done),click(),1); at(A(n,2,done+.1),ding(1760))
def st_(x): [n('dr',x-.5+.1*i,.1,38,26+8*i) for i in range(5)]
