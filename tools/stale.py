# remove wavs whose text changed: compare current script with the snapshot saved after recording
import sys,json,os,scripts
V=sys.argv[1]; cur={f'{n:02d}_{i}':p[0] for n,(k,ph) in enumerate(getattr(scripts,V.upper())) for i,p in enumerate(ph)}; f=f'{V}/said.json'
if os.path.exists(f):
    for k,v in json.load(open(f)).items():
        if cur.get(k)!=v and os.path.exists(f'{V}/tts/{k}.wav'): os.remove(f'{V}/tts/{k}.wav'); print('redo',k)
json.dump(cur,open(f,'w'),ensure_ascii=False)
