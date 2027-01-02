import kit, scripts
ks=[k for k,_ in scripts.L13]
P_=['g mar C G Am F','g kal Am F C G','g clar C F G C','g vib Am F C G','g bsn Dm G C Am','g mar F C G C','g vib C G F C']
m={k:P_[i%7] for i,k in enumerate(ks)}; m.update(hook='g clar Am Dm E Am',film='s',cave='g bsn Dm G C Am',quiz='s',like='e C F G C',like2='g mar C G F C',ok='e F C G C',end='e F G C')
import sc
kit.score(m,[('film',1,.1,False),('like2',0,.3,True),('worry',2,.6,True),('cave',2,.72,False)],13)
