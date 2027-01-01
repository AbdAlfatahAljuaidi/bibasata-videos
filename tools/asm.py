import numpy as np, soundfile as sf, json; import sys,scripts; S=getattr(scripts,sys.argv[1]); PK=1.25 if sys.argv[1][0]=='L' else .9
SR=44100; T=0; out=[]; tr=[]
LEAD={'hook':.4,'year':.5,'end':.45}
for n,(name,ph) in enumerate(S):
    st=T; l=LEAD.get(name,.32); T+=l; tr.append(np.zeros(int(l*SR))); ps=[]
    for i,(v,c,p) in enumerate(ph):
        x,_=sf.read(f'tts/{n:02d}_{i}.wav'); x=x.copy(); x[-900:]*=np.linspace(1,0,900); L=len(x)/SR; ps.append([T-st,T-st+L,c]); tr+=[x,np.zeros(int(p*PK*SR))]; T+=L+int(p*PK*SR)/SR
    fr=int(np.ceil((T-st)*30)); tr.append(np.zeros(max(0,int(round((st+fr/30-T)*SR))))); T=st+fr/30; out.append(dict(name=name,start=st,frames=fr,ph=ps))
json.dump(out,open('timing.json','w'),ensure_ascii=False); sf.write('voice.wav',np.concatenate(tr),SR)
for o in out: print(o['name'],round(o['start'],1),round(o['frames']/30,2),[round(p[0],2) for p in o['ph']])
print(T)
