# mkcues.py lNN seed 'scene=mood' ... 'hook:scene,phrase,frac,cheer'
import sys
V,seed=sys.argv[1:3]; m=[a.split('=') for a in sys.argv[3:] if '=' in a]; h=[a[5:].split(',') for a in sys.argv[3:] if a.startswith('hook:')]
open(f'{V}/cues.py','w').write(f"""import kit, scripts, sc
ks=[k for k,_ in scripts.{V.upper()}]
P_=['g mar C G Am F','g kal Am F C G','g clar C F G C','g vib Am F C G','g bsn Dm G C Am','g mar F C G C','g vib C G F C']
m={{k:P_[(i+{seed})%7] for i,k in enumerate(ks)}}; m.update({dict(m)!r})
m['end']='e F G C'
kit.score(m,{[(a,int(b),float(c),d=='1') for a,b,c,d in h]!r},{seed})
""")
