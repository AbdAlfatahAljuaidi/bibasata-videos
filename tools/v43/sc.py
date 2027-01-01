from extra import *
def house(x,y,s,a=0,look=0):
    """a house; a 0..1 turns its windows and door into a face"""
    with T(x,y,0,s):
        R(-260,-420,520,420,'#ffcf8a',10,8,sh=(-14,-12)); P([(-310,-410),(0,-640),(310,-410)],'#d8463c',10); R(130,-640,60,110,'#a86a3c',8,4)
        for q in(-1,1): R(q*130-62,-350,124,110,'#8fd8ff',9,8); L([(q*130,-350),(q*130,-240)],6,a=1-a); L([(q*130-60,-295),(q*130+60,-295)],6,a=1-a); a>.05 and (EL(q*130+20*look,-292,30*a,36*a,K,0),EL(q*130+20*look-10,-306,10*a,12*a,WH,0))
        if a<.5: R(-50,-180,100,180,'#a0503c',9,8); EL(28,-90,7,7,'#ffcf3f',3)
        else: P(Q_((-110,-170),(0,-40),(110,-170))+[(110,-170),(-110,-170)],'#7a1a30',9,sm=False); rect(-60,-166,120,20,WH)
def carf(x,y,s,a=0,t=0,c='#e0483c'):
    """car from the front; a turns it angry"""
    with T(x,y,0,s):
        for q in(-1,1): R(q*190-50,-90,100,100,'#2a2f4a',9,14)
        P([(-170,-300),(-130,-430),(130,-430),(170,-300)],'#bfe8ff',10); P([(-270,-90),(-260,-230),(-180,-300),(180,-300),(260,-230),(270,-90)],c,10,sh=(-14,-12))
        for q in(-1,1): EL(q*165,-205,54,46,'#fff6c0',9); a>.05 and (EL(q*155,-198,19*a,23*a,K,0),P([(q*240,-272-14*a),(q*90,-258+50*a),(q*90,-280+44*a),(q*240,-300-14*a)],dark(c,.45),6))
        R(-90,-170,180,56,'#3a4066',8,10); [L([(-60+40*i,-166),(-60+40*i,-118)],6,'#aab8d8') for i in range(4)]
        a>.3 and L(Q_((-90,-60),(0,-104),(90,-60)),12,sm=True)
def sock(x,y,s,a=1):
    with T(x,y,0,s): R(-130,-130,260,260,'#fffdf4',10,34,sh=(-12,-10)); R(-96,-96,192,192,'#eef2fc',7,24); [EL(q*42,-26,15,20,K,0) for q in(-1,1)]; EL(0,42,18,22,'#7a1a30' if a else K,5)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(0,.6); b=q(1,.6)
    if t<s2: env('river',t,D); house(1220,935,1.15,on(t,h,.3),-.7); Fg(t,460,'smile' if t<h else 'shock','idle',look=.7,s=1.18); return lambda:ti('ينظر إليك!',480,200,140,pl(t,h),FR)
    env('street',t,D,shake=b); carf(1240,960,1.35,on(t,b,.25),t); Fg(t,460,'think' if t<b else 'scared','think' if t<b else 'cover',look=.7,s=1.18); return lambda:ti('غاضبة!',480,200,150,pl(t,b),FR)
@scene('no')
def no(t,q,D):
    h=q(0,.45); env('stage',t,D); brainguy(430,935,1.15,t,'think' if t<h else 'joy',.7,la=(35,30),ra=(35,30) if t<h else (88,4)); house(1340,900,1.05,on(t,h,.3)); return lambda:speech('وجه!',480,250,150,'#ffe0ea',pl(t,h),(0,1))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; a=q(1,.02); b=q(1,.3); h=q(1,.72)
    if t<s2: env('stage',t,D); brainguy(960,935,1.25,t,'wide',math.sin(t*3),la=(110,30),ra=(110,30)); sock(330,420,1.1*pl(t,.3)+.01); carf(1560,560,.72,1,t); house(330,930,.45,1); cloudp([(1480,810,70),(1570,770,90),(1670,810,70)],WH,7); [EL(1570+q_*34,800,11,15,K,0) for q_ in(-1,1)]; L(Q_((1540,832),(1570,856),(1600,832)),8,sm=True); return lambda:ti('وجوه!',960,180,170,pl(t,q(0,.5)))
    env('stage',t,D,shake=h); brainguy(430,935,1.15,t,'think' if t<h else 'joy',.7,la=(35,30),ra=(88,4)); [EL(1260+150*i,440,46*pl(t,a+.15*i)+.1,46*pl(t,a+.15*i)+.1,WH,10) for i in range(2)]; k=eo(PC(t,b,b+.3)); k>.05 and (L([(1240,680),(1240+190*k,680)],44,K),L([(1240,680),(1240+190*k,680)],26,WH)); t>h and EL(1335,555,300,300,None,14,col='#ffd84a'); return lambda:ti('وجه!!',500,250,170,pl(t,h),FG)
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; a=q(1,.15); h=q(1,.8); env('lab',t,D); fig(t,RES,x=300,y=940,s=1.12,mood='smile',look=.7,coat=True,la=(28,-70),ra=(28,-70)); board(1120,520,1180,680,1); brain(860,500,1.5,t=t,glow=1 if a<t<h else 0) if False else None; k=.5+.5*math.sin(t*10); GL.radial(860,500,260,'#a04a7a',.9 if a<t<h else .2)
    wave_(860,500,420,90 if a<t<h else 34,t,'#ff8ab0'); sock(1420,500,1.35); return lambda:(chip('نشاط الدماغ',860,270,84,'#7a4fd8',pl(t,q(0,.5))),chip('وجه!',860,730,110,'#35a06a',pl(t,a,h)),chip('لا... مقبس!',860,730,100,'#d8263c',pl(t,h)),V_(t,1100,730,.9,h+.2) if False else None)
@scene('good')
def good(t,q,D):
    s2=q(1)-.1; h=q(1,.55)
    if t<s2: env('river',t,D); tree(1300,935,1.35,'#5ac45a'); [EL(1300+q_*42,610,13,18,K,0) for q_ in(-1,1)]; EL(1300,672,18,22,'#4a2a1a',5); Fg(t,620,'wide' if t<q(0,.6) else 'joy','idle',look=.7,s=1.2); return lambda:(speech('وجه؟ لا، شجرة!',660,210,92,WH,pl(t,q(0,.5)),(-.1,1)),V_(t,1620,300,1.2,q(0,.8)))
    env('street',t,D,shake=h); Fg(t,lp(1750,1230,eio(PC(t,s2,h))),'smug' if t<h else 'joy','idle',who=crowd(4),look=-.6,s=1.18,to='up',k=on(t,h,.2)); Fg(t,760,'happy' if t<h else 'shock','idle',look=-.6 if t<h else .8,s=1.2); return lambda:ti('خلفك!',760,190,170,pl(t,h),FR)
@scene('game')
def game(t,q,D):
    h=q(0,.45); env('room',t,D,light=(960+500*math.sin(t*1.6),560,420,'#c0b070',.95)); Fg(t,960,'happy','idle',look=.9*math.sin(t*1.6),s=1.22,to='open',k=on(t,h,.3)); return lambda:(ti('العب معي!',960,170,170,pl(t,.3)),clockf(1560,360,130,0,60*PC(t,.3,D),pl(t,h)),sock(400,760,.8*pl(t,q(0,.8))+.01))
@END('أين وجدت الوجه؟','في باب الثلاجة!')
def end(t,q,D):
    h=q(0,.45); env('ny',t,3,light=(960,560,900,'#8a7a6a',.95)); Fg(t,960,'happy' if t<h else 'wide','idle',s=1.22,to='head',k=on(t,h,.25)); house(330,935,.62,on(t,h,.25)); carf(1580,945,.85,on(t,h+.2,.25),t); return lambda:(sock(460,300,.75*pl(t,h+.35)+.01),sock(1480,300,.75*pl(t,h+.5)+.01),ti('في كل مكان!',960,170,140,pl(t,h),FR))
def TH(t):
    house(1390,1060,1.32,1,-.7); fig(t,x=470,y=1310,s=1.9,mood='shock',look=.8,shadow=False,la=(42,158),ra=(42,158),hk=('open','open')); big('إنه ينظر إليك!',760,145,210)
THC=('#e8f8ff','#6ac0ff','#3a5ac8','#101848')
