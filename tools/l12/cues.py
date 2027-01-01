import kit, sc
ks='hook del plan old name how touch two air bone deep soup ears cup them fun duo but hab mirror info crit quiz study means print baby mom hello now rec friend slow smile water star recap end'.split()
P_=['g mar C G Am F','g vib F C G C','g clar Am F C G','g kal C F G C','g bsn Dm G C Am','g mar Am F C G','g vib C G F C']
m={k:P_[i%7] for i,k in enumerate(ks)}; m.update(but='s',two='g clar Am F C G',mom='e Am F C G',hello='e F C G C',them='e F C G C',end='e F G C',baby='e C F G C')
kit.score(m,[('hook',1,.1,False),('study',1,.5,True),('means',2,.6,False),('star',1,.6,True)],12)
