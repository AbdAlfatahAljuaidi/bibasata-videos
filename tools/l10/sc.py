from longkit import *
_s=open('../v10/sc.py').read(); _c=lambda a,b:_s[_s.index(a):_s.index(b)]
exec(_c('def jar(',"@scene('hook')")); exec(_s[_s.index('def TH('):])
NUM='١٢٣٤٥'; NC=('#2f7fe0','#35a06a','#d8468a','#e08a1c','#7a4fd8')
def cheese(x,y,s,c='#ffcf3f',lab=None,k=1):
    if k<=.01: return
    with T(x,y,0,s*k): P([(-70,0),(70,0),(70,-50),(-70,-96)],lin(0,-96,0,0,lite(c,.35),c),8,sh=(-10,-8)); [EL(q,w,10,9,dark(c,.25),0) for q,w in((-30,-40),(20,-26),(-44,-14))]; lab and (R(-50,-34,100,40,WH,4,6),TX(lab,0,-14,26,K))
def rack(x,y,w,rows,n,fn,k=1):
    R(x-w/2,y-rows*190,w,rows*190+20,'#8a5a3a',10,10,sh=(-14,-12)); [(rect(x-w/2+16,y-190*(r+1)+16,w-32,166,'#5a3426'),[fn(x-w/2+w*(i+.5)/n,y-190*r-10,r*n+i) for i in range(n)]) for r in range(rows)]
def shoe(x,y,s,c,k=1):
    if k<=.01: return
    with T(x,y,0,s*k): P([(-80,-90),(-30,-90),(-10,-50),(60,-34),(84,-4),(80,10),(-84,10)],lin(0,-90,0,10,lite(c,.25),c),8,sm=False,sh=(-10,-6)); R(-88,4,176,20,WH,7,8); [L([(-22+18*i,-64+10*i),(-4+18*i,-76+12*i)],6,WH) for i in range(3)]
def sock(x,y,s,c,k=1):
    if k<=.01: return
    with T(x,y,0,s*k): P([(-34,-130),(34,-130),(34,-30),(84,-6),(80,36),(-10,36),(-34,0)],lin(0,-130,0,36,lite(c,.25),c),8,sh=(-10,-6)); R(-40,-140,80,32,WH,7,8)
def shirt(x,y,s,c='#2f7fe0',k=1):
    if k<=.01: return
    with T(x,y,0,s*k): P([(-60,-110),(-26,-120),(0,-96),(26,-120),(60,-110),(120,-50),(86,-14),(62,-36),(62,110),(-62,110),(-62,-36),(-86,-14),(-120,-50)],lin(0,-120,0,110,lite(c,.25),c),9,sm=False,sh=(-12,-10)); [EL(0,q,6,6,WH,3) for q in(-50,0,50)]
def brief(x,y,s,c='#8a5530'):
    with T(x,y,0,s): L(ell(0,-120,44,36,a0=3.14,a1=6.28,n=8),16,K,sm=True); R(-110,-120,220,140,lin(0,-120,0,20,lite(c,.25),c),9,18,sh=(-10,-8)); R(-18,-66,36,30,'#ffcf3f',6,6)
def coin_(x,y,s,a,k=1):
    with T(x,y,0,s*k): w=abs(math.cos(a)); EL(0,0,100*max(.1,w),100,rad(-20,-20,140,'#fff2a8','#ffcf3f','#e0901c'),10); w>.35 and star(0,0,46*w,'#e0901c',5)
def headph(x,y,s,c='#7a4fd8'):
    with T(x,y,0,s): L(ell(0,0,110,120,a0=3.14,a1=6.28,n=14),34,K,sm=True); L(ell(0,0,110,120,a0=3.14,a1=6.28,n=14),20,c,sm=True); [EL(q,20,34,52,c,9) for q in(-110,110)]
def shop(t,q,D): env('lab',t,D,light=(960,520,900,'#6a6040',.9))
def num(i,w=C_): return lambda t,a,b:chip(NUM[i],1720,170,140,NC[i],pl(t,a,1e9))
LA=('#ffe98a','#ff9d1c')
exec(_c("@scene('hook')","@scene('many')"))
def cards5(t,a,n=5,y=560,x0=800,dx=215,s=.85): [(lambda kk:kk>.02 and (R(x0+dx*j-100*kk*s,y-140*kk*s,200*kk*s,280*kk*s,NC[j],9,24,sh=(-10,-8)),TX(NUM[j],x0+dx*j,y,160*kk*s+1,WH,st=10,sc=K)))(pl(t,a+.14*j)) for j in range(n)]
def _plan(t,q,D,i):
    if i==0: brainguy(1330,935,1.35,t,'tired',-.4,la=(35,30),ra=(35,30)); [poster(1050+190*j,300+20*math.sin(t*3+j),j*3,pl(t,.5+.15*j),.8) for j in range(4)]
    if i==1: [jar(950+210*j,800,2.0,CO[(j*5)%8],pl(t,q(1,.2+.12*j))) for j in range(4)]
    if i==2: cards5(t,q(2,.15))
SC('plan','stage',[act(440,'happy|wide|joy','ptR|open|ptR',s=1.18)],[(0,.5,T_('تعب!',1330,150,150,FR)),(1,.35,T_('قصة المربى',1250,260,160)),(2,.3,T_('خمس خطوات',1230,210,160,FG)),(2,.8,C_('بدون ندم!',1230,800,100,'#35a06a'))],pre=_plan)
def _day(t,q,D,i):
    if i==1:
        a,b,c=q(1),q(1,.33),q(1,.62)
        sock(1000,420,1.3,'#e0483c',pl(t,a)); sock(1000,760,1.3,'#2f7fe0',pl(t,a+.1))
        with T(1300,420,0,1.2*pl(t,b)+.001): food_()
        cheese(1300,760,1.2,k=pl(t,b+.1)); L([(1530,780),(1600,560),(1540,330)],44*pl(t,c)+1,K,sm=True); L([(1530,780),(1600,560),(1540,330)],28*pl(t,c)+1,'#ffcf3f',sm=True); L([(1600,560),(1740,330)],44*pl(t,c)+1,K); L([(1596,566),(1740,330)],28*pl(t,c)+1,'#ffcf3f')
    if i==2: [chip('؟',820+190*(j%5),330+190*(j//5),120,CO[(j*3)%8],pl(t,q(2,.05)+.06*j),.1*math.sin(t*3+j)) for j in range(15)]
SC('day','room|study|stage',[act(440,'happy|think|dead','idle|think|head',s=1.18)],[(0,.2,T_('يومك',1000,190,170)),(1,0,T_('ألبس؟',1000,160,110)),(1,.33,T_('آكل؟',1300,160,110)),(1,.62,T_('أين؟',1620,160,110)),(2,.45,T_('عشرات المرات!',1200,150,140,FR))],pre=_day)
JD=dict(FO('#d8b48a','curly','#e8ecf5'),top='#7a5a48')
SC('old','street',[act(500,'smile|joy|happy','idle|up|hips',who=JD,s=1.18)],[(0,.35,C_('نوع واحد',1250,330,120,'#8a5a3a')),(1,.3,T_('سعيد!',500,190,160,FG)),(2,.0,C_('لا مقارنة',1250,330,110,'#35a06a')),(2,.3,C_('لا حيرة',1250,540,110,'#35a06a')),(2,.6,C_('لا ندم',1250,750,110,'#35a06a'))],pre=lambda t,q,D,i:(i<2 and rack(1250,930,420,2,1,lambda x,y,k:k==0 and i==0 and cheese(x,y,1.6)),i==1 and cheese(760,560+12*math.sin(t*4),1.4)) and None)
def _now(t,q,D,i):
    if i<2: rack(1250,930,1060,4,7,lambda x,y,k:cheese(x,y-6,.85,CO[(k*3)%8] if k%2 else '#ffcf3f'))
    else: brainguy(1380,935,1.15,t,'worry',-.4,la=(35,30),ra=(35,30)); [chip('؟',1180+200*j,330+40*(j%2),130,CO[j*2+1],pl(t,q(2,.3)+.15*j)) for j in range(3)]
SC('now','stage|stage|room',[act(440,'wide|dead|worry','open|head|think',s=1.18)],[(0,.5,lambda t,a,b:chip(ar(int(50*PC(t,a,a+.9)))+' نوعاً!',440,200,120,'#d8263c',pl(t,a,b))),(1,.02,C_('قليل الدسم',1000,290,84,'#2f7fe0',-.05)),(1,.25,C_('كامل الدسم',1480,470,84,'#35a06a',.05)),(1,.5,C_('بالزعتر',1020,650,84,'#7a8a2a',.04)),(1,.75,C_('بالزيتون',1470,820,84,'#7a4fd8',-.04)),(2,.6,Sp('هل هو الصحيح؟',560,190,100,WH,(-.1,1)))],pre=_now)
SC('idea','stage|lab',[lambda t,q,i:i==0 and Fg(t,440,'happy','think',look=.7,s=1.18),lambda t,q,i:i==1 and fig(t,RES,x=560,y=940,s=1.25,mood='wide',look=.6,coat=True,la=(35,60),ra=(70,60),hk=('fist','open'))],[(0,.3,C_('خيارات أكثر',1200,330,120,'#2f7fe0')),(0,.55,lambda t,a,b:TX('=',1200,520,160,WH,st=10,sc=K,k=pl(t,a,b))),(0,.65,C_('سعادة أكثر؟',1200,710,120,'#d8468a')),(1,.4,T_('شيء غريب!',1230,420,190,FR))])
SC('jam','lab',[act(330,'happy|wide|smile','ptR|ptR|ptR',who=crowd(3),s=1.05,y=940)],[(0,.3,T_('تجربة المربى',1080,190,150)),(1,.4,T_('٢٤ نوعاً',1080,190,170,LA)),(2,.4,T_('٦ أنواع',1080,190,170,FG))],pre=lambda t,q,D,i:(table(720,560,1620),[jar(640+78*(j%12),720 if j>=12 else 622,.74,CO[(j*5)%8],pl(t,q(1,.1)+.04*j)) for j in range(24)] if i==1 else [jar(700+156*j,720,1.3,CO[(j*5)%8],pl(t,q(2,.1)+.1*j)) for j in range(6)] if i==2 else jar(1090,720,2.4,'#e0483c',pl(t,.5))) and None)
def duo(t,k1=1,k2=1,hi=None):
    for x,n,k in((480,24,k1),(1440,6,k2)):
        R(x-360,760,720,40,'#c98552',9,8); R(x-320,800,640,140,'#f4e8ff',7,6)
        if n==24: [jar(x-300+55*(j%12),760 if j>=12 else 676,.56,CO[(j*5)%8]) for j in range(24)]
        else: [jar(x-270+108*j,760,.98,CO[(j*5)%8]) for j in range(6)]
SC('guess','split',[],[(0,.1,T_('أيهما باعت أكثر؟',960,130,130)),(0,.3,C_('٢٤ نوعاً',480,400,130,'#2f7fe0'),1),(0,.45,C_('٦ أنواع',1440,400,130,'#35a06a'),1),(1,.05,lambda t,a,b:clockf(960,400,140,0,60*PC(t,a,a+2.8),pl(t,a,b)))],pre=lambda t,q,D,i:duo(t) and None)
SC('stop','lab',[],[(0,.45,T_('توقف كثيرون!',960,160,170,LA)),(1,.3,T_('شكل جميل!',960,160,170,FG))],pre=lambda t,q,D,i:([Fg(t,x,'joy' if i else 'wide','idle',who=crowd(c),s=.98,y=790,look=.4*(1 if x<960 else -1),to='up',k=on(t,q(1,.2)+.1*j,.25) if i else 0) for j,(x,c) in enumerate(((360,4),(620,1),(880,3),(1140,6),(1400,2),(1620,7)))],table(),[jar(330+115*(j%12),720 if j>=12 else 610,.98 if j>=12 else .86,CO[(j*5)%8]) for j in range(24)]) and None)
def _buy(t,q,D,i):
    if i==0: duo(t)
    else:
        for x,n,a,c,l in((480,3,q(1,.3),'#2f7fe0','٢٤ نوعاً'),(1440,30,q(2,.3),'#35a06a','٦ أنواع')):
            if x==1440 and i<2: continue
            R(x-380,290,760,560,'#2a1f5c',11,26,sh=(-14,-12)); m=int(n*PC(t,a,a+1.3)+.01)
            for j in range(100): px=x-340+35.5*(j%20); py=420+84*(j//20); EL(px,py,12,12,'#ffcf3f' if j<m else '#5a4f9c',0); EL(px,py+28,10,17,'#ffcf3f' if j<m else '#5a4f9c',0)
            chip(l,x,870,80,c); TX(ar(m)+' من ١٠٠',x,345,80,WH,st=8,sc=K)
SC('buy','split|split|split',[],[(0,.4,T_('العكس!',960,230,210,FR)),(1,.4,T_('قليلون!',480,170,150,FR)),(2,.4,T_('كثيرون!',1440,170,150,FG))],pre=_buy)
SC('ten','stage',[act(500,'shock','up',s=1.25)],[(0,.05,lambda t,a,b:(chip('× ١٠',1230,430,300,'#35a06a',pl(t,a,b)),boomc(t,a,1230,420))),(0,.55,T_('بخيارات أقل!',1230,760,140,LA))],shake=(0,.05))
SC('but','stage|lab|stage',[lambda t,q,i:i!=1 and Fg(t,480,'think' if i==0 else 'det','open' if i==0 else 'think',look=.7,s=1.18),lambda t,q,i:i==1 and fig(t,RES,x=480,y=940,s=1.2,mood='think',look=.6,coat=True,la=(35,60),ra=(70,60),hk=('fist','open'))],[(0,.1,T_('دائماً؟',1200,300,190)),(0,.7,T_('لا!',1200,600,240,FR)),(1,.15,C_('نجحت',1050,400,120,'#35a06a')),(1,.2,Vv(1380,400,1.2)),(1,.6,C_('لم تنجح',1050,660,120,'#a0203a')),(1,.65,Xx(1400,660,70)),(2,.2,T_('متى؟',1200,450,240))])
SC('when1','stage',[act(480,'worry','open',s=1.18)],[(0,.1,C_('١',1720,170,140,NC[0])),(0,.35,T_('ماذا أريد؟',1200,200,160,FR))],pre=lambda t,q,D,i:[poster(930+180*j,560+16*math.sin(t*3+j),j*3,pl(t,.3+.1*j),1.1) for j in range(4)] and None)
SC('when2','stage',[act(480,'wide','head',s=1.18)],[(0,.1,C_('٢',1720,170,140,NC[1])),(0,.5,T_('نفس الشيء!',1180,200,160,FR))],pre=lambda t,q,D,i:[shoe(920+300*(j%3),500+250*(j//3),1.3,'#2f7fe0',pl(t,.3+.1*j)) for j in range(6)] and None)
SC('when3','stage',[act(480,'scared','head',s=1.18)],[(0,.1,C_('٣',1720,170,140,NC[2])),(0,.5,T_('بسرعة!',1180,180,170,FR))],pre=lambda t,q,D,i:clockf(1200+6*math.sin(t*40),580,240,0,60*((t*.8)%1)) and None)
def web(t,cx,cy,r,n,a,dur):
    P_=[(cx+r*math.cos(2*math.pi*j/n-1.57),cy+r*math.sin(2*math.pi*j/n-1.57)) for j in range(n)]; E_=[(j,k) for j in range(n) for k in range(j+1,n)]; m=int(len(E_)*PC(t,a,a+dur)+.01); [L([P_[j],P_[k]],6,'#ffcf3f',a=.85) for j,k in E_[:m]]; [EL(x,y,34 if n<6 else 26,34 if n<6 else 26,CO[(j*3)%8],8) for j,(x,y) in enumerate(P_)]; return m
SC('brain','stage|ny',[],[(0,.2,T_('في رأسك؟',960,160,170)),(1,.4,T_('مقارنة!',480,300,140,FR)),(1,.6,T_('ومقارنة!',1440,300,140,FR)),(1,.8,T_('ومقارنة!',960,150,140,FR))],pre=lambda t,q,D,i:(brainguy(960,935,1.4,t,'think' if i==0 else 'scared',0 if i==0 else math.sin(t*5),la=(35,30) if i==0 else (110,30),ra=(35,30) if i==0 else (110,30)),i==1 and [poster(x,600+14*math.sin(t*3+x),j*3,pl(t,q(1,.1)+.1*j),1.2) for j,x in enumerate((280,500,1420,1640))]) and None)
def _pairs(t,q,D,i):
    if i<2:
        n,a,d=((3,q(0,.3),1.),(10,q(1,.2),2.4))[i]; m=web(t,1250,560,270,n,a,d); chip(ar(m),640,760,170,'#35a06a' if i==0 else '#d8263c')
SC('pairs','stage|stage|room',[act(360,'happy|wide|tired','idle|head|idle',s=1.12)],[(0,.1,T_('٣ خيارات',1250,160,140)),(1,.05,T_('١٠ خيارات',1250,160,140,FR)),(2,.3,T_('تعب بدون حركة!',1150,200,130,FR))],pre=lambda t,q,D,i:(_pairs(t,q,D,i),i==2 and (couch(1150,985,1.1),batteryp(1150,480,1.6,.45-.35*PC(t,q(2),q(2,.9))))) and None)
exec(_c("@scene('fear')","@scene('three')").replace("h=q(0,.5)","h=q(1,.45)").replace("ti('هذا؟',480,170,170,pl(t,.4))","ti('الندم!',960,130,170,pl(t,q(0,.6),q(1)-.1),FR),ti('هذا؟',480,170,170,pl(t,q(1,.05)))").replace("pl(t,.9))","pl(t,q(1,.25)))"))
P1=crowd(4); P2=crowd(1)
SC('menu','hall',[act(480,'wide|worry|smug','idle|think|open',s=1.15),act(1560,'smile|bored|happy','idle|hips|idle',look=-.7,who=crowd(6),s=1.12)],[(0,.4,C_('٢٠ صفحة!',1000,170,110,'#d8263c')),(1,.5,Sp('هل اخترت؟',1540,200,96,WH,(0,1))),(2,.4,Sp('مثل صديقي!',520,200,110,'#fff2c0',(-.1,1)))],pre=lambda t,q,D,i:[page(1000+14*j,570-10*j,440,560,.03*j-.05,1,[(w,1) for w in ('بيتزا','برغر','معكرونة','سلطة','شوربة')] if j==3 else [],'القائمة' if j==3 else None,58) for j in range(4)] and None)
SC('ask','stage|split|stage|lab',[act(960,'worry|wide|dead|happy','open|head|head|idle',s=1.12,look=0),lambda t,q,i:i in(0,1,2) and Fg(t,330,'happy' if i==0 else 'joy','ptR' if i==1 else 'idle',who=crowd(2),look=.7,s=1.08),lambda t,q,i:i in(0,1,2) and Fg(t,1600,'happy' if i<2 else 'smug','idle',who=crowd(3 if i<2 else 5),look=-.7,s=1.08),lambda t,q,i:i==3 and fig(t,RES,x=1450,y=940,s=1.15,mood='smile',look=-.7,coat=True,la=(70,60),hk=('open','fist'))],[(0,.5,T_('تسأل الجميع!',960,170,150,FR)),(1,.15,Sp('الأحمر!',360,220,120,'#ffb0a8',(0,1))),(1,.6,Sp('الأزرق!',1570,220,120,'#a8d4ff',(0,1))),(2,.3,Sp('لا تشترِ!',1560,220,120,WH,(0,1))),(3,.2,T_('واحد يكفي!',960,190,160,FG))])
SC('habit','stage|stage|study|river',[act(440,'happy|det|joy|joy','open|ptR|ptR|up',s=1.18)],[(0,.3,T_('حيلة يومية',1200,420,180,LA)),(1,.4,T_('اجعلها عادة',1200,420,180,FG)),(2,.1,T_('نفس الفطور',960,180,100)),(2,.55,T_('ملابس جاهزة',1480,180,100)),(3,.1,lambda t,a,b:year_(1200,610,1.95,'مرة',pl(t,a,b),'اختر','#35a06a')),(3,.55,T_('وارتح أسبوعاً!',1200,170,130,FG))],pre=lambda t,q,D,i:i==2 and (EL(960,620,170,60,'#e8ecf8',8),cheese(930,610,1.0),EL(1040,590,40,30,'#fff8e0',6),EL(1040,590,16,13,'#ffb02a',0),t>q(2,.55) and (shirt(1480,480,1.4),sock(1400,820,.9,'#2f7fe0'),shoe(1580,860,.8,'#3a3f5a'))) and None)
SC('friend','river|stage|river',[act(500,'think|think|joy','think|think|up',s=1.15),act(1380,'worry|worry|joy','open|open|up',who=crowd(1),look=-.6,s=1.15)],[(0,.55,Sp('ماذا أختار؟',1380,210,110,WH,(0,1))),(1,.1,T_('ماذا تقول له؟',960,180,150)),(2,.3,Sp('خذ الأول!',500,210,120,'#e4ffb0',(0,1))),(2,.7,T_('فوراً!',1380,190,150,FG))])
SC('two','split',[act(480,'wide','head',who=P1,look=.3),act(1440,'smile','idle',who=P2,look=-.3)],[(0,.3,T_('نوعان',960,140,160)),(0,.65,T_('وأنت؟',960,480,190,LA))])
def _max(t,q,D,i):
    if i==0: EL(1300,540,230,230,rad(1240,480,300,'#8fe0ff','#3a8af0','#1f4fb0'),11,sh=(-14,-12)); [P([(1300+x+w*math.cos(a)*1.,540+y+h*math.sin(a)) for a in np.linspace(0,5.9,9)],'#6ad07a',5,sm=True) for x,y,w,h in((-90,-70,80,54),(70,40,86,64),(60,-130,50,30))]
    if i==1: m=int(10*PC(t,q(1),q(1,.35))+.01); [R(780+170*(j%5),250+150*(j//5),140,120,CO[(j*3)%8],8,10) for j in range(m)]; headph(1150,760,1.2)
SC('max','stage|street',[act(440,'det|tired','up|idle',who=P1,s=1.18)],[(0,.5,T_('الأفضل في العالم!',1150,160,130,LA)),(1,.1,C_('١٠ متاجر',440,190,96,'#2f7fe0')),(1,.45,C_('١٠٠ تعليق',1480,700,100,'#d8263c',.05)),(1,.8,T_('لسماعة؟!',1480,860,110,FR))],pre=_max)
@scene('sat')
def sat(t,q,D):
    i=idx(t,q); env('street' if i else 'stage',t,D); g=q(1,.7)
    if i==0: Fg(t,480,'smile','hips',who=P2,look=.7,s=1.18); return lambda:(ti('الجيد',1200,420,230,pl(t,q(0,.5)),FG),V_(t,1200,690,2.,q(0,.7)))
    x=600+max(0,t-g)*330; Fg(t,x,'joy' if t>q(1,.45) else 'happy','idle',who=P2,look=.7,s=1.18,**(gait(330*(t-g),1,1.18) if t>g else {})); headph(1300,720,1.3) if t<q(1,.5) else headph(x+150,640,.8)
    return lambda:(chip('هذا ما أريد!',1300,420,100,'#35a06a',pl(t,q(1,.1),q(1,.5))),ti('انتهى!',960,170,170,pl(t,q(1,.75)),FG))
def _jobs(t,q,D,i):
    if i in(1,2): board(1180,540,980,720,1); v=(.62,.9) if i==1 else (.85,.55); a=q(i,.3); [meter(x,800,420,v[j]*eo(PC(t,a,a+.8)),c,l,62) for j,(x,c,l) in enumerate(((960,'#35a06a','يبحث عن الجيد'),(1400,'#e08a1c','يبحث عن الأفضل')))]
    if i==0: [Fg(t,x,'happy','idle',who=crowd(c),s=1.02) for x,c in((700,2),(960,5),(1220,6),(1480,3))]; [brief(x+30,915,.7) for x in(700+90,1220+90)]
    if i==3: [(R(1010+230*j,330+30*(j%2)+10*math.sin(t*3+j),190,150,CO[(j*3)%8],8,14),TX('عمل؟',1105+230*j,405+30*(j%2)+10*math.sin(t*3+j),54,WH,st=7,sc=K)) for j in range(3)]
SC('jobs','hall|lab|lab|room',[lambda t,q,i:Fg(t,400,pk('smile|joy|sad|worry',i),pk('idle|ptR|idle|head',i),look=.7,s=1.15,who=P1)],[(0,.4,T_('بعد الجامعة',960,160,150)),(1,.05,T_('الراتب',1180,255,110)),(2,.05,T_('الرضا عن العمل',1180,255,100)),(3,.4,T_('ماذا لو...؟',1330,210,140,FR))],pre=_jobs)
SC('photo','stage|lab',[lambda t,q,i:i==0 and Fg(t,960,'joy','open',s=1.25),lambda t,q,i:i==1 and [Fg(t,x,'happy','idle',who=crowd(c),s=1.05) for x,c in((360,2),(820,3),(1280,6),(1680,7))]],[(0,.3,T_('تجربة الصور',960,170,160)),(1,.5,T_('اختر واحدة!',960,160,150))],pre=lambda t,q,D,i:i==1 and [polaroid(x,420,1.05,.06*(-1)**j,(sea_,pal_,food_,sea_)[j],pl(t,q(1,.15)+.12*j)) for j,x in enumerate((590,1050,1480,200))] and None)
def _ph2(t,q,D,i):
    for x,o,c in((480,1,'#35a06a'),(1440,0,'#a0203a')):
        if x==1440 and i==0: continue
        door3(x+210,935,1.0,o,'' if o else '×',c); Fg(t,x-130,'smile' if o else 'neutral','idle',who=crowd(2 if o else 6),s=1.05); polaroid(x-290,420,.9,-.06,sea_ if o else pal_,1)
SC('photo2','split',[],[(0,.45,Sp('يمكنكم التغيير',500,190,92,WH,(0,1)),1),(1,.45,Sp('هذا الأخير!',1440,190,100,'#ffd0c8',(0,1)))],pre=_ph2)
def _ph3(t,q,D,i):
    if i<2: Fg(t,480,'think' if i==0 else 'worry','think',who=crowd(2),s=1.15); Fg(t,1440,'smile' if i==0 else 'joy','idle' if i==0 else 'up',who=crowd(6),s=1.15); polaroid(760,520,1.1,-.06,sea_,1); polaroid(1160,520,1.1,.06,pal_,1); i==1 and t>q(1,.3) and [heartp(1160+120*math.cos(j*2.1+t),330+40*math.sin(j*2+t*2),.55) for j in range(3)]
    else: door3(560,935,1.15,1-eio(PC(t,q(2,.15),q(2,.35))),'',NC[1]); brainguy(1250,935,1.35,t,'think' if t<q(2,.55) else 'joy',-.4,la=(35,30),ra=(35,30)); t>q(2,.55) and heartp(1250,420+10*math.sin(t*4),1.4)
SC('photo3','split|split|stage',[],[(0,.1,T_('من أحبها أكثر؟',960,150,150)),(1,.2,T_('لا تغيير = حب أكثر',960,150,130,FG)),(2,.15,C_('أغلق الباب',560,250,100,'#35a06a'))],pre=_ph3)
SC('now2','stage',[act(440,'det|joy','hips|ptR',s=1.18)],[(0,.3,T_('كيف تختار؟',1150,420,180)),(1,.1,T_('خمس خطوات!',1230,210,160,FG))],pre=lambda t,q,D,i:i==1 and cards5(t,q(1,.15)) and None)
SC('s1','stage|street|study',[act(480,'think|joy|happy','think|up|idle',s=1.18)],[(0,.05,num(0)),(0,.4,lambda t,a,b:cal(1200,540,2.0,'بعد','سنة','#7a4fd8',pl(t,a,b))) if False else (0,.4,lambda t,a,b:year_(1200,610,2.0,'سنة',pl(t,a,b),'بعد','#7a4fd8')),(0,.7,T_('سأهتم؟',1200,170,150)),(1,.2,T_('لا؟',1200,300,190,FR)),(1,.55,T_('اختر فوراً!',1200,560,180,FG)),(2,.5,Sp('اجتماع للجوارب؟',1180,190,96,WH,(0,1)))],pre=lambda t,q,D,i:i==2 and (R(820,760,760,44,'#8a5530',9,10),[sock(960+240*j,700-abs(18*math.sin(t*4+j)),1.3,c) for j,c in enumerate(('#e0483c','#2f7fe0','#35a06a'))]) and None)
def _s2(t,q,D,i):
    page(1230 if i<2 else 560,500,720,600,.02,1,[(w,PC(t,q(1,.12+.28*j),q(1,.32+.28*j)) if i else 0) for j,w in enumerate(('أسود','مريح','للمشي'))],'أريد حذاءً:',88) if i<2 else None
    if i==2:
        for j in range(8): kp=j in(2,5); k=0 if kp else ei(PC(t,q(2,.3)+.07*j,q(2,.3)+.07*j+.5)); shoe(880+260*(j%4),470+270*(j//4)+800*k,1.15,K if False else ('#3a3f5a' if kp else CO[(j*3)%8]),1 if k<1 else 0)
SC('s2','study|study|stage',[act(440,'det|happy|joy','ptR|ptR|open',s=1.18)],[(0,.05,num(1),1),(2,.45,T_('خرجت وحدها!',1230,170,150,FG))],pre=_s2)
@scene('s3')
def s3_(t,q,D):
    h=q(0,.6); i=idx(t,q); env('stage',t,D); i==2 and poster(960,820-20*math.sin(t*4),13,pl(t,q(2,.15)),1.1); k=ei(on(t,h-.1,.5)); ev('whoosh',h-.1)
    for j in range(9):
        keep=j in(1,4,7); x=280+170*j
        if keep: m=(1,4,7).index(j); poster(lp(x,560+400*m,eio(on(t,h,.5))),500+(900*ei(PC(t,q(2,.7),q(2,1.))) if m==0 and i==2 else 0),j*3,1,lp(1,1.9,eio(on(t,h,.5))))
        else: poster(x,500+900*k,j*3,1 if k<1 else 0)
    return lambda:(chip(NUM[2],1720,170,140,NC[2],pl(t,.3)),ti('ثلاثة فقط',960,150,160,pl(t,h+.3,q(1)-.1),FG),*((chip('تقارن',700,800,120,'#35a06a',pl(t,q(1,.3))),V_(t,930,800,1.1,q(1,.35)),chip('تضيع',1200,800,120,'#a0203a',pl(t,q(1,.7))),X_(t,1200,800,110,q(1,.85),26)) if i==1 else ()),ti('واحد يخرج!',960,150,160,pl(t,q(2,.6)),FR))
def _s4(t,q,D,i):
    if i==0: clockf(1230,540,270,0,60*PC(t,.5,q(1)))
    if i==1: poster(960,480,3,pl(t,q(1)),1.7); phonep(1440,480,1.6*pl(t,q(1,.5))+.001)
    if i==2: clockf(1480,330,150,0,0); poster(1100,600,3,1,1.9); t>q(2,.35) and ev('bell',q(2,.35))
SC('s4','study|stage|river',[act(440,'det|happy|joy','hips|ptR|ptR',s=1.18)],[(0,.05,num(3)),(1,.1,C_('دقيقتان',960,780,100,'#f2604c')),(1,.6,C_('يوم',1440,780,110,'#2f7fe0')),(2,.1,T_('انتهى الوقت!',960,170,140,FR)),(2,.6,Vv(1100,600,2.))],pre=_s4)
def _s5(t,q,D,i):
    if i==0: door3(1250,935,1.3,1-eio(PC(t,q(0,.6),q(0,.75))),'',NC[4]); ev('thud',q(0,.75))
    if i==1: shoe(820,880,1.3,'#3a3f5a'); phonep(1330,520,2.2); [bill(1330,420+110*j,.8) for j in range(3)]
    if i==2: shoe(1250,900-abs(60*math.sin(t*5)),1.6,'#3a3f5a')
SC('s5','stage|study|river',[act(440,'det|smug|joy','ptR|idle|up',s=1.18)],[(0,.05,num(4)),(0,.72,T_('طاخ!',1250,190,180,FR)),(1,.5,Xx(1330,520,230,40)),(2,.05,T_('انتهى',1250,200,170,FG)),(2,.6,T_('استمتع!',1250,420,170,LA))],pre=_s5)
@scene('coin')
def coin(t,q,D):
    i=idx(t,q); env('ny',t,D); s=q(0,.8); Fg(t,560,pk('worry|wide|joy',i),pk('think|up|hips',i),look=.6,s=1.18)
    if i==0: shoe(1050,560,1.3,'#e0483c',pl(t,.4)); shoe(1500,560,1.3,'#2f7fe0',pl(t,.6)); t>s-.3 and coin_(1275,420,.9,0,pl(t,s-.3))
    if i==1: coin_(1250,420-90*math.sin(t*1.5),1.3,t*11); [ev('whoosh',q(1)+.7*j) for j in range(3)]
    if i==2: shoe(1250,600,2.2,'#2f7fe0',pl(t,q(2))); coin_(1640,860+500*ei(PC(t,q(2,.6),q(2,1.))),.7,0)
    return lambda:(ti('هذا أم هذا؟',1275,200,150,pl(t,.5,s-.4)),ti('أتمنى... الأزرق!',1250,800,130,pl(t,q(1,.55),q(2)-.1),LA),ti('خذه!',1250,230,190,pl(t,q(2,.15)),FG))
def _big(t,q,D,i):
    if i==1:
        book(930,600,-.05,'#2f7fe0',2.4*pl(t,q(1))+.001); brief(1270,690,1.2) if t>q(1,.12) else None
        k=pl(t,q(1,.24))
        if k>.02:
            with T(1600,690,0,.7*k): R(-180,-280,360,280,'#ffcf8a',10,8,sh=(-14,-12)); P([(-230,-270),(0,-460),(230,-270)],'#d8463c',10); R(-45,-150,90,150,'#a0503c',9,8)
    if i==2: batteryp(1250,420,2.2,.95); poster(1250,760,3,1,1.1)
SC('big','stage|study|stage',[act(440,'det|think|happy','hips|think|ptR',s=1.18)],[(0,.1,T_('انتبه!',1200,300,200,FR)),(0,.5,C_('قرار كبير = وقت',1200,580,120,'#7a4fd8')),(1,.5,C_('اسأل من تثق به',1250,830,100,'#35a06a')),(2,.1,T_('وفّر طاقتك',1250,190,140,FG)),(2,.75,Xx(1250,760,110))],pre=_big)
def _recap(t,q,D,i):
    W_=((('اكتب ما تريد',NC[1],.12),('ثلاثة خيارات',NC[2],.42),('حدد الوقت',NC[3],.75)),(('اختر الجيد',NC[1],.15),('أغلق الباب',NC[4],.6)))[i]
    for j,(w,c,f) in enumerate(W_): y=300+220*j+(90 if i else 0); chip(w,1280,y,120,c,pl(t,q(i,f))); V_(t,830,y,1.,q(i,f)+.3)
SC('recap','stage',[act(440,'joy|happy','ptR|ptR',s=1.18)],[(0,0,T_('تذكّر',440,190,130),1)],pre=_recap)
@scene('night')
def night(t,q,D):
    i=idx(t,q); env('room',t,D,light=(960,560,900,'#5a5a8a',.9)); R(700,120,1060,600,'#1a1430',12,26,sh=(-16,-14)); 
    with clip(rr(716,136,1028,568,18)): rect(716,136,1028,568,'#2a1f5c'); [poster(930+300*j,420,j*4+1,pl(t,(.4 if i==0 else -1)+.15*j),1.7 if not(i==1 and t>q(1,.45) and j!=1) else 1.2) for j in range(3)]; i==1 and t>q(1,.45) and V_(t,1230,420,2.,q(1,.45))
    couch(430,985,1.05); Fg(t,430,'happy' if i==0 else 'joy','idle',look=.7,y=930,s=1.05,to='holdR',k=1)
    if i==1:
        with T(1230,900,0,1.9): food_()
        warm(1230,800,60,t,h=90)
    return lambda:(chip('دقيقتان',430,220,100,'#f2604c',pl(t,q(1,.3))),ti('ساخن!',1560,850,130,pl(t,q(1,.7)),FR))
exec(_s[_s.index("@END("):_s.index('def TH(')])
