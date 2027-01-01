from tl import *; from ctc import mk2; from expr import *
import soundfile as sf, os, sys, scripts
t=mk(); r=asr(); r2=mk2()
def pausal(v): return re.sub('[\u064c\u064d\u064e\u064f\u0650](?=[.،؟!:])','',v)
def trim(x):
    e=np.convolve(np.abs(x),np.ones(441)/441,'same'); nz=np.where(e>.006)[0]; x=x[max(0,nz[0]-900):nz[-1]+2600].copy(); x[-1200:]*=np.linspace(1,0,1200); x[:300]*=np.linspace(0,1,300); return x
def sc2(c,x): a=hear(r2,x,SR); b=hear(r,x,SR); return score(c,a),score(c,b),a,b
for V in sys.argv[1:]:
  for n,(name,ph) in enumerate(getattr(scripts,V.upper())):
    for i,(v,c,p) in enumerate(ph):
        f=f'{V}/tts/{n:02d}_{i}.wav'
        if os.path.exists(f): continue
        C=[]
        for tx,sp,st in((v,1.0,16),(pausal(v),1.0,16),(v,.96,24),(pausal(v),1.04,20),(c,.95,24),(pausal(v),.96,24),(v,1.04,12),(c,.9,16),(pausal(v),.93,12)):
            x,_=say(t,tx,5,sp,st); a=hear(r2,x,SR); s1=score(c,a)
            if s1<.97 and len(C)>2: continue
            s2=score(c,hear(r,x,SR)); C.append((s1*.6+s2*.4,sd(x)[0],x))
            m=max(q[0] for q in C); N=len(C)
            if m>=.993 or (N>=3 and m>=.985) or (N>=5 and m>=.975): break
        top=max(q[0] for q in C); G=[q for q in C if q[0]>=max(.993,top-.0001)] or [max(C,key=lambda q:q[0])]
        best=None
        for q in sorted(G,key=lambda q:-q[1]):
            y=trim(lively(q[2],1.09,1.4)); s1,s2,a,b=sc2(c,y); s=s1*.6+s2*.4
            if best is None or s>best[0]+.004: best=(s,y,a,b,q[1])
            if s>=.99: break
        sf.write(f,best[1],SR); print(V,name,i,round(best[0],3),round(len(best[1])/SR,2),'var',round(best[4],1),'' if best[0]>.985 else c+' => '+best[2]+' | '+best[3],flush=True)
print('DONE')
