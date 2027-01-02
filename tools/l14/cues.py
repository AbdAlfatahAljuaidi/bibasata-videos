import kit, scripts, sc
ks=[k for k,_ in scripts.L14]
P_=['g mar C G Am F','g kal Am F C G','g clar C F G C','g vib Am F C G','g bsn Dm G C Am','g mar F C G C','g vib C G F C']
m={k:P_[(i+14)%7] for i,k in enumerate(ks)}; m.update({'why': 's', 'now1': 's', 'day': 'e Am F C G', 'doc': 'e F C G C', 'kid': 'g kal C F G C'})
m['end']='e F G C'
kit.score(m,[('hook', 2, 0.1, False), ('study', 1, 0.72, True), ('name', 1, 0.35, True)],14)
