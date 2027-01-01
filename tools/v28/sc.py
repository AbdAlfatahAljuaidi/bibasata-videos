from kit import *
def duck(x,y,s=1,rot=0):
    with T(x,y,rot,s): P([(-120,-30),(-150,-90),(-80,-60),(60,-60),(110,-20),(90,60),(-80,60)],'#ffd23f',8,sm=True,sh=(-10,-8)); EL(70,-100,62,58,'#ffd23f',8); P([(120,-105),(180,-90),(120,-72)],'#ff8a3d',7); EL(88,-116,9,13,K,0); L(base.Q((-60,-10),(-10,40),(40,-10)),7,sm=True)
def cookie(x,y,s=1):
    with T(x,y,0,s): EL(0,0,46,42,'#d8985a',7); [EL(a,b,8,7,'#6b3a22',0) for a,b in((-18,-12),(14,-16),(2,8),(-20,14),(22,12))]
def jar(x,y,n,s=1):
    with T(x,y,0,s):
        [cookie(-72+72*(i%3)+(12 if (i//3)%2 else 0),-48-66*(i//3)) for i in range(n)]; EL(0,-150,150,180,'#dff4ff',0,a=.18); P(rr(-150,-330,300,330,50),None,9); L([(-116,-270),(-116,-90)],12,WH,a=.7); R(-130,-372,260,56,'#e0483c',8,14)
def shelf(x,t): R(x-230,640,460,40,'#a86a3c',8,6); R(x-200,680,40,250,'#8a5530',8,4); R(x+160,680,40,250,'#8a5530',8,4)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.6)
    if t<s2: env('street',t,D); shelf(1380,t); duck(1370,570+6*math.sin(t*5),1.15); Fg(t,560,'wide','open' if t>q(0,.5) else 'idle',look=.7,s=1.2); return lambda:(chip('آخر قطعة!',1380,225,118,'#d8263c',pl(t,.15)*(1+.05*math.sin(t*12)),-.04),ti('الآن!',620,200,150,pl(t,q(0,.6)),FR))
    env('room',t-s2,3); duck(1330,850,1.3); Fg(t,700,'happy' if t<h else 'bored','hips' if t>h else 'idle',look=.6,s=1.2); return lambda:ti('لماذا اشتريتها؟!',960,190,150,pl(t,h),FR)
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.62); env('lab',t,D); R(520,800,980,44,'#c98552',8,8); jar(760,798,10,1.05); jar(1260,798,2,1.05*(1+.05*math.sin(t*8) if t>h else 1)); Fg(t,300,'smile' if t<s2 else 'think' if t<h else 'joy','think' if t<h else 'ptR',who=crowd(4),look=.7,s=1.08); fig(t,RES,x=1690,y=940,s=1.08,mood='smile',look=-.7,coat=True,la=(70,60),hk=('open','fist'))
    return lambda:(chip('١٠',760,330,110,'#2f7fe0',pl(t,q(0,.35))),chip('٢',1260,330,110,'#d8263c',pl(t,q(0,.8))),[heartp(1130+130*i,190-24*(i%2)+10*math.sin(t*4+i),.7*pl(t,h+.12*i)) for i in range(3)] if t>h else None)
@scene('why')
def why(t,q,D):
    h=q(0,.55); env('stage',t,D,glow=(1330,560,360,'#6a5a18',on(t,h,.4))); brainguy(600,935,1.35,t,'wide' if t<h else 'joy',.6,la=(35,30),ra=(88,4)); cookie(1330,580+12*math.sin(t*3),2.6); t>h and [star(1330+260*math.cos(i*1.05+t),580+230*math.sin(i*1.05+t),24) for i in range(6)]; return lambda:chip('ثمين!',1330,860,130,'#e08a1c',pl(t,h))
@scene('fear')
def fear(t,q,D):
    h=q(0,.5); env('stage',t,D,shake=h); brainguy(960,935,1.4,t,'scared',.5*math.sin(t*8),la=(110,30),ra=(110,30)); return lambda:([chip(w,x,y,110,c,pl(t,q(0,f)),r) for w,x,y,c,r,f in(('بسرعة!',390,340,'#d8263c',-.07,.1),('سينتهي!',1540,300,'#e08a1c',.06,.3),('فكّر...',1560,640,'#5d6886',0,.62))],X_(t,1560,640,110,q(0,.8)))
@scene('ask')
def ask(t,q,D):
    h=q(0,.6); env('street',t,D); shelf(1340,t); duck(1330,570,1.1); Fg(t,560,'think' if t<h else 'smug','think',look=.7,s=1.2); return lambda:(rule(t,1),speech('هل أردتها أمس؟',620,210,96,WH,pl(t,q(0,.35)),(0,1)),chip('لا!',1620,470,140,'#a0203a',pl(t,q(0,.92))))
@scene('wait')
def wait(t,q,D):
    h=q(0,.55); env('room',t,D,light=(960,560,760,'#8a7a6a',.95)); Fg(t,480,'smile','idle',look=.7,s=1.2,to='hips',k=on(t,h,.3)); return lambda:(rule(t,2),cal(980,500,1.9,'يوم','١' if t<h+.4 else '٢','#2f7fe0',pl(t,.3)),clockf(1430,540,170,24*PC(t,.4,D-.3),0,pl(t,.4)))
@scene('list')
def list_(t,q,D):
    env('desk',t,D); fig(t,x=420,y=1010,s=1.2,legs=False,shadow=False,mood='happy',look=.7,ly=.3,ra=(60,40)); desk(850); a=q(0,.25); page(1150,500,820,680,.02,pl(t,.15,snd='paper'),[('خبز',PC(t,a,a+.4)),('حليب',PC(t,a+.5,a+.9)),('تفاح',PC(t,a+1.,a+1.4))],'أحتاج:',116); return lambda:(rule(t,3),V_(t,850,770,1.2,a+1.6))
@END('أغرب شيء اشتريته؟','بطة تغني!')
def end(t,q,D):
    h=q(0,.62); env('street',t,3); shelf(1340,t); duck(1330,570,1.1); Fg(t,560,'think' if t<h else 'joy','idle',look=.7,s=1.2,to='open',k=on(t,h,.3)); return lambda:(chip('آخر قطعة!',1340,225,118,'#d8263c' ,pl(t,.1),-.04),chip('غداً أيضاً!',1340,450-300+0,100,'#35a06a',pl(t,h),.03) if False else ti('غداً أيضاً!',620,190,150,pl(t,h),FG))
def TH(t):
    duck(1430,760,2.1,-.05); fig(t,x=520,y=1310,s=1.95,mood='wide',look=.8,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); big('آخر قطعة!',900,150,250); chip('اشترِ الآن',1430,980,110,'#d8263c')
THC=('#d8fff4','#35d0b8','#1a6a9a','#0a2040')
