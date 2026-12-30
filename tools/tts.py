from tl import *; from ctc import mk2
import soundfile as sf, json, os
import scripts,sys; t=mk(); r=asr(); r2=mk2(); SID=5; SR=44100
END=re.compile('[\u064b-\u0650](?=[ .،؟!:]|$)')
def pausal(v):  # drop the case vowel only where the voice stops
    return re.sub('[\u064c\u064d\u064e\u064f\u0650](?=[.،؟!:])','',v)
for V in sys.argv[1:]:
  for n,(name,ph) in enumerate(getattr(scripts,V.upper())):
    for i,(v,c,p) in enumerate(ph):
        if os.path.exists(f'{V}/tts/{n:02d}_{i}.wav'): continue
        best=None; k=0
        for tx,sp,st in((v,1.0,16),(pausal(v),1.0,16),(c,.9,16),(pausal(v),.96,24),(v,.96,24),(c,.95,24),(pausal(v),1.04,20),(v,1.04,12),(c,.87,30),(pausal(v),.93,12)):
            x,_=say(t,tx,SID,sp,st); a=hear(r2,x,SR); s1=score(c,a); 
            if best and s1<best[1]: continue
            b=hear(r,x,SR); s2=score(c,b); tot=s1*.6+s2*.4
            if best is None or tot>best[0]+1e-6: best=(tot,s1,x,a,b)
            if s1>=.999 and s2>=.985: break
        x=best[2]; e=np.convolve(np.abs(x),np.ones(441)/441,'same'); nz=np.where(e>.006)[0]; x=x[max(0,nz[0]-900):nz[-1]+2600].copy(); x[-1200:]*=np.linspace(1,0,1200); x[:300]*=np.linspace(0,1,300)
        sf.write(f'{V}/tts/{n:02d}_{i}.wav',x,SR); print(V,name,i,round(best[0],3),round(len(x)/SR,2),'' if best[0]>.99 else c+' => '+best[3]+' | '+best[4],flush=True)
print('DONE')
