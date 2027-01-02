import kit, scripts, sc
ks=[k for k,_ in scripts.L15]
P_=['g mar C G Am F','g kal Am F C G','g clar C F G C','g vib Am F C G','g bsn Dm G C Am','g mar F C G C','g vib C G F C']
m={k:P_[(i+15)%7] for i,k in enumerate(ks)}; m.update({'miss': 'e C F G C', 'from': 'g clar Am F C G', 'big': 's'})
m['end']='e F G C'
kit.score(m,[('myth', 2, 0.35, False), ('study', 1, 0.55, True), ('corn2', 0, 0.55, False), ('when', 2, 0.4, True)],15)
