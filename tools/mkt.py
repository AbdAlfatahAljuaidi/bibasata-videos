import sys,json,os,math; import scripts,soundfile as sf
for V in sys.argv[1:]:
    o=[];T=0
    for n,(nm,ph) in enumerate(getattr(scripts,V.upper())):
        t=.36;ps=[]
        for i,(v,c,p) in enumerate(ph):
            f=f'{V}/tts/{n:02d}_{i}.wav'; L=sf.info(f).duration if os.path.exists(f) else len(c)*.082+.1; ps.append([t,t+L,c]); t+=L+p*.9
        fr=math.ceil(t*30); o.append(dict(name=nm,start=T,frames=fr,ph=ps)); T+=fr/30
    json.dump(o,open(f'{V}/timing.json','w'),ensure_ascii=False); print(V,round(T,1),[(s['name'],round(s['frames']/30,1),[round(q[0],1) for q in s['ph']]) for s in o])
