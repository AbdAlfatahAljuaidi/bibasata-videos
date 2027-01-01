from longkit import *
_s=open('../v11/sc.py').read(); _c=lambda a,b:_s[_s.index(a):_s.index(b)]
exec(_c('def Y(',"@scene('hook')"))
LA=('#ffe98a','#ff9d1c'); NC=('#2f7fe0','#35a06a','#d8468a','#e08a1c','#7a4fd8')
def yw(x,ph,fr,who=None,s=1.1,look=.6,y=940,d=2.,mood='neutral',only=None):
    def f(t,q,i):
        if only is not None and i not in only: return
        Y(t,x,q(ph,fr),who,s,y=y,d=d,mood=pk(mood,i),look=look)
    return f
def dog(x,y,s,t,v=0,c='#c98a4a',look=0,mood='happy'):
    with T(x,y,0,s):
        L(Q_((90,-40),(170,-70),(190,-130+20*math.sin(t*9)),8),32,K,sm=True); L(Q_((90,-40),(170,-70),(190,-130+20*math.sin(t*9)),8),18,c,sm=True)
        P([(-80,0),(-88,-90),(-50,-170),(50,-170),(92,-90),(96,0)],rad(-20,-110,150,lite(c,.3),c,dark(c,.2)),8,sh=(-14,0)); [EL(q,-8,30,18,lite(c,.4),6) for q in(-44,40)]
        EL(0,-235,98,90,rad(-20,-255,130,lite(c,.35),c),8,sh=(-12,-10)); [P([(sd*70,-300),(sd*120,-280),(sd*128,-190),(sd*96,-180),(sd*78,-240)],dark(c,.3),8,sm=True) for sd in(-1,1)]
        with T(0,-250): eyes(88,'tired' if v>.3 else mood,t,look,0,c)
        EL(0,-196,46,34,lite(c,.55),6); EL(0,-214,16,11,K,0)
        EL(0,-176+14*v,10+16*v,5+26*v,'#8a1a3a',6); v>.4 and EL(0,-162+22*v,12,8,'#ff7b87',0)
def dogy(x,y,s,t,a,d=1.8,**k): dog(x,y,s,t,yk(t,a,d),**k)
def fish(x,y,s,t,v=0,c='#ff9a4a'):
    with T(x,y+12*math.sin(t*2+x),0,s): P([(90,0),(160,-60),(150,0),(160,60)],dark(c,.1),8); EL(0,0,110,70,rad(-20,-20,140,lite(c,.35),c),8,sh=(-12,-8)); EL(-50,-16,18,18,WH,6); EL(-54,-16,8,8,K,0); EL(-92,18,8+14*v,5+20*v,'#8a1a3a',6)
def lion(x,y,s,t,v=0): 
    with T(x,y-236*s,0,s): [EL(130*math.cos(a),126*math.sin(a),46,46,'#b8622a',8) for a in np.linspace(0,5.8,13)]
    dog(x,y,s,t,v,'#ffc45a')
def pack(x,y,s,c,t):
    with T(x,y,0,s): R(-70,-34,140,68,lin(0,-34,0,34,lite(c,.3),c),8,24,sh=(-8,-6)); L([(-40,0),(40,0)],6,WH)
def count(x,y,s,n,k=1):
    if k<=.01: return
    with T(x,y,0,s*k): R(-150,-130,300,260,'#2a1f5c',11,30,sh=(-14,-12)); TX('عدّاد التثاؤب',0,-84,44,'#ffcf3f'); TX(ar(n),0,40,170,WH,st=10,sc=K)
def num(i): return lambda t,a,b:chip('١٢٣'[i],1720,170,140,NC[i],pl(t,a,1e9))
exec(_c("@scene('hook')","@scene('word')"))
SC('game','stage|ny|stage',[act(480,'joy|think|smug','open|ptR|hips',s=1.18)],[(0,.2,T_('لعبة!',1200,200,190,LA)),(1,.05,lambda t,a,b:count(1230,560,1.9,0 if t<a+1.1 else 1,pl(t,a,b))),(2,.2,lambda t,a,b:count(1230,600,1.5,int(t*9)%10,pl(t,a,b))),(2,.5,T_('كم مرة؟',1230,230,170,FR))])
SC('plan','stage|street|stage',[lambda t,q,i:i!=1 and Fg(t,440,pk('think|joy|smug',i),pk('think|idle|ptR',i),look=.7,s=1.18)],[(0,.2,T_('لماذا نتثاءب؟',1200,420,160)),(1,.2,T_('كيف ينتقل؟',960,160,150)),(2,.3,T_('من يعديك أكثر؟',1200,250,140,FR)),(2,.4,lambda t,a,b:bust(1200,700,1.6,FO('#4a3f8a','flat'),t,'neutral')),(2,.5,lambda t,a,b:TX('؟',1200,520,200,'#ffd84a',st=12,sc=K,k=pl(t,a,b)))],pre=lambda t,q,D,i:i==1 and [Y(t,x,q(1,.1)+.45*j,crowd(w),1.05,mood='neutral') for j,(x,w) in enumerate(((330,4),(750,1),(1170,3),(1590,6)))] and None)
@scene('word')
def word(t,q,D):
    i=idx(t,q); h=q(0,.68)
    if i==0: env('study',t,D); page(1250,500,760,700,.03,pl(t,.1,snd='paper'),[('التثاؤب',PC(t,.6+.5*j,1.1+.5*j)) for j in range(3)],'اقرأ:',110); Y(t,480,h,s=1.2,d=1.7,mood='neutral',look=.7); return lambda:ti('أمسكتك!',480,250,150,pl(t,h+.4,q(1)-.1),FR)
    env('stage',t,D); Y(t,560,q(1,.5),s=1.2,d=1.9,mood='think',look=.5); cloudp([(1180,420,120),(1330,370,140),(1490,430,120),(1330,490,130)],WH); bust(1330,540,1.05,crowd(4),t,'tired') ; yawn_bust=None; return lambda:ti('مجرد فكرة!',960,140,150,pl(t,q(1,.3)))
SC('six','stage',[yw(560,0,.35,None,1.35,0,d=3.2,only=(0,)),lambda t,q,i:i==1 and Y(t,560,q(1,.1),None,1.35,d=max(2.5,q(1,.95)-q(1,.1)),mood='neutral',look=0)],[(0,.2,lambda t,a,b:clockf(1280,560,230,0,10*PC(t,a,a+3),pl(t,a,b))),(0,.45,T_('٦ ثوانٍ',1280,210,180,LA)),(1,.05,C_('افتح',1300,300,120,'#2f7fe0')),(1,.3,C_('هواء كثير',1300,520,120,'#35a06a')),(1,.65,C_('ثم ببطء...',1300,740,120,'#7a4fd8'))])
SC('womb','stage|lab',[act(440,'wide|joy','open|idle',s=1.15),lambda t,q,i:i==1 and fig(t,RES,x=420,y=940,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')) if False else None],[(0,.3,T_('قبل أن تولد!',1230,150,150,LA)),(1,.4,T_('هاااه...',1230,150,140))],pre=lambda t,q,D,i:(EL(1230,580,300,290,rad(1160,500,360,'#ffd0c0','#ff9a9a','#c85a7a'),12,sh=(-16,-14)),baby(1230,820,1.05,t),[(EL(1230,820-245*1.05,10+22*v,6+34*v,'#7c1530',6)) for v in [yk(t,q(1,.35),2.2)] if v>.05] if i==1 else None) and None)
SC('zoo','river|river',[lambda t,q,i:i==0 and Fg(t,960,'happy','open',s=1.2)],[(0,.3,T_('ليس البشر فقط!',960,160,150))],pre=lambda t,q,D,i:i==1 and (R(1380,480,460,400,'#a8e0ff',11,24,sh=(-14,-12)),R(1392,560,436,308,'#4aa8e8',0,16),catp(330,930,1.25,t,mood='tired' if q(1,.0)<t<q(1,.3) else 'happy'),dogy(760,930,1.25,t,q(1,.3)),lion(1180,930,1.25,t,yk(t,q(1,.5),1.8)),fish(1610,710,1.15,t,yk(t,q(1,.72),1.6)),chip('قطة',330,330,80,NC[0],pl(t,q(1,.02))),chip('كلب',760,330,80,NC[3],pl(t,q(1,.3))),chip('أسد',1180,330,80,NC[2],pl(t,q(1,.5))),chip('سمكة!',1610,330,80,NC[4],pl(t,q(1,.72)))) and None)
def mouse(x,y,s,t,v=0,c='#aab4d0'):
    with T(x,y,0,s): L(Q_((80,-20),(170,0),(210,-70),8),12,K,sm=True); EL(0,-60,104,66,rad(-20,-80,130,lite(c,.35),c),8,sh=(-10,-8)); [EL(-60+70*j,-136,36,36,'#ffc0d0' if j==0 else c,7) for j in(1,0)]; EL(-62,-76,10,12,K,0); EL(-104,-56,12,10,'#ff7b9a',5); EL(-84,-34,6+10*v,3+16*v,'#8a1a3a',5)
SC('long','stage',[lambda t,q,i:i==0 and Fg(t,960,'wide','open',s=1.25),lambda t,q,i:i==2 and Y(t,1420,q(2,.5),None,1.15,mood='smile',look=-.3,d=max(2.,q(2,1.)-q(2,.5)+.5))],[(0,.3,T_('غريب!',960,160,180)),(1,.3,C_('دماغ أكبر',560,200,110,NC[2])),(1,.6,C_('تثاؤب أطول',1310,390,110,NC[0])),(2,.1,C_('ثانية',500,330,130,NC[1])),(2,.55,C_('٦ ثوانٍ',1420,250,130,NC[3]))],pre=lambda t,q,D,i:(i==1 and (brainguy(560,935,lp(.7,1.45,eio(PC(t,q(1),q(1,.5)))),t,'joy',.4,la=(35,30),ra=(35,30)),R(960,500,700*PC(t,q(1,.5),q(1,1.))+1,110,'#ffcf3f',9,20)),i==2 and mouse(500,900,2.0,t,yk(t,q(2,.1),1.))) and None)
@scene('class')
def class_(t,q,D):
    i=idx(t,q); env('hall',t,D); X=(1680,1400,1120,840); A=(q(1,.3),q(2,.1),q(2,.45),q(2,.6)); P2=(crowd(3),crowd(1),crowd(4),crowd(6)); tea=dict(FO('#d8b48a','flat','#5a4a3a',glasses=True),top='#35a06a'); Y(t,330,q(3,.45),tea,1.25,mood='happy' if i<1 else 'worry',look=.7,d=2.1)
    for x,a,w in zip(X,A,P2): Y(t,x,a,w,1.0,mood='bored',look=-.5,d=2.1,y=900); R(x-120,760,240,30,'#c98552',8,8); R(x-90,790,16,140,'#8a5530',6,2); R(x+74,790,16,140,'#8a5530',6,2)
    return lambda:(ti('بعد الغداء...',960,160,150,pl(t,q(0,.4),q(1)-.1)),ti('١',1680,300,130,pl(t,A[0],q(2)-.1),FR),ti('الصف كله!',1100,160,170,pl(t,q(2,.6),q(3)-.1),FR),ti('حتى المعلم!',800,160,170,pl(t,q(3,.45)),FG))
SC('hold','stage|lab|stage|ny',[lambda t,q,i:(Y(t,620,q(2,.55),None,1.25,mood='scared',d=2.) if i==2 else Fg(t,620,pk('think|det|det|smug',i),pk('think|hips|hips|open',i),look=.5,s=1.25))],[(0,.3,T_('هل تقدر؟',1250,420,180)),(1,.4,Sp('لا تتثاءب!',1380,300,120,WH,(.1,1))),(2,.1,lambda t,a,b:meter(1250,820,560,lp(.2,1,eio(PC(t,a,a+1.4))),'#ff4a3c','الرغبة',84)),(3,.2,Sp('لا!',620,210,130,WH,(0,1))),(3,.55,Sp('نعم!',1330,300,160,'#ffe0ea',(0,1)))],pre=lambda t,q,D,i:(i==1 and fig(t,RES,x=1400,y=940,s=1.18,mood='smile',look=-.6,coat=True,la=(70,60),hk=('open','fist')),i==3 and brainguy(1330,935,1.25,t,'joy',-.3,la=(35,30),ra=(35,30))) and None)
def post(x,y,k,m,c):
    if k<.02: return
    with T(x,y,0,k): R(-200,-60,400,120,WH,8,18,sh=(-10,-8)); EL(140,0,40,40,c,6); EL(126,-8,5,7,K,0); EL(154,-8,5,7,K,0); L(Q_((122,16),(140,30 if m else 2),(158,16),6),6,K,sm=True); R(-170,-26,240,18,'#c4cbdc',0,8); R(-130,10,200,18,'#dfe4f0',0,8)
SC('phone','stage|lab|lab|stage',[act(440,'wide|happy|sad|happy','open|ptR|head|idle',s=1.18)],[(0,.2,T_('الهاتف!',1250,150,160)),(1,.5,T_('سعيدة أقل',1250,150,140)),(2,.4,T_('وكتبوا أقل!',1250,150,150,FR)),(3,.1,C_('تأثير صغير',1250,400,130,NC[0])),(3,.5,C_('لكنه موجود',1250,650,130,NC[1]))],pre=lambda t,q,D,i:i<3 and (R(980,230,540,680,'#2a2f4a',12,40,sh=(-14,-12)),R(1004,262,492,616,'#4a6bd8',0,20),[post(1250,350+150*j,pl(t,(.3 if i==0 else q(i,.1))+.12*j),(i==0 or (j==0)),'#ffcf3f' if (i==0 or j==0) else '#9aa4c0') for j in range(4)]) and None)
SC('sport','river|stage',[lambda t,q,i:(Y(t,560,q(0,.4),None,1.2,mood='det',d=2.) if i==0 else Fg(t,480,'det','hips',look=.6,s=1.18)),lambda t,q,i:i==0 and Fg(t,1000,'det','hips',who=crowd(4),s=1.15),lambda t,q,i:i==0 and Y(t,1440,q(0,.6),crowd(1),1.15,mood='det',d=2.)],[(0,.35,T_('قبل السباق!',960,160,160)),(1,.05,C_('ملل',1000,300,110,'#5d6886')),(1,.15,Xx(1000,300,90)),(1,.45,T_('يستعد!',1400,250,160,FG))],pre=lambda t,q,D,i:(i==0 and (L([(200,960),(1800,960)],12,WH),),i==1 and brainguy(1320,935,1.3,t,'joy',0,la=(110+20*math.sin(t*8),30),ra=(110-20*math.sin(t*8),30))) and None)
SC('count2','ny|stage',[act(480,'think|joy','ptR|up',s=1.18)],[(0,.1,lambda t,a,b:count(1230,560,1.8,int(t*7)%10,pl(t,a,b))),(1,.1,C_('ضحك',1230,380,170,NC[1])),(1,.5,lambda t,a,b:TX('<',1300,620,1,WH) if False else chip('تثاؤب',1230,680,90,'#5d6886',pl(t,a,b)))])
def o2(x,y,s,k=1):
    if k<.02: return
    with T(x,y,0,s*k): R(-70,-260,140,260,lin(-70,0,70,0,'#bfe8ff','#4a9ae0'),9,50,sh=(-12,-10)); R(-26,-300,52,46,'#aab4d0',8,8); TX('أكسجين',0,-130,42,WH,st=6,sc=K)
SC('myth','stage',[act(480,'think|happy|smug','think|open|ptR',s=1.18)],[(0,.2,T_('لماذا؟',1200,430,220)),(1,.35,T_('نقص الأكسجين؟',1200,200,140)),(2,.2,T_('خطأ!',1200,190,200,FR)),(2,.1,Xx(1200,620,220,40))],pre=lambda t,q,D,i:i>0 and o2(1200,840,1.7,pl(t,q(1,.35))) and None)
def _air(t,q,D,i):
    if i==0: fig(t,RES,x=560,y=940,s=1.25,mood='think',look=.6,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); o2(1200,900,1.6,pl(t,.4))
    else:
        [(Y(t,x,q(2,.2)+.3*j if i==2 else 1e6,crowd(w),1.05,mood='happy')) for j,(x,w) in enumerate(((330,4),(760,1),(1190,3)))]; o2(1620,930,1.7)
SC('air','lab',[],[(0,.4,C_('تجربة',1200,260,120,'#7a4fd8')),(1,.3,T_('أكسجين صافٍ',800,200,150)),(2,.45,T_('نفس العدد!',800,200,170,FR))],pre=_air)
def fanp(x,y,s,t):
    with T(x,y,0,s): EL(0,0,150,150,'#2a2f4a',11,sh=(-14,-12)); [P([(0,0),(130*math.cos(a+t*12),130*math.sin(a+t*12)),(130*math.cos(a+.7+t*12),130*math.sin(a+.7+t*12))],'#8fe0ff',5) for a in(0,1.57,3.14,4.71)]; EL(0,0,26,26,WH,7)
SC('cool','stage',[act(400,'think|wide|joy','think|idle|ptR',s=1.12)],[(0,.5,T_('فكرة أقوى!',1200,420,170,LA)),(1,.35,T_('يبرد الدماغ!',1230,160,160,('#dff4ff','#4db6ff'))),(2,.3,T_('مثل المروحة',1200,170,150))],pre=lambda t,q,D,i:(i==1 and (brainguy(1230,935,1.4,t,'hot' if False else 'tired' if t<q(1,.5) else 'joy',-.3,la=(35,30),ra=(35,30)),warm(1230,360,90,t,'#ff6a3a') if t<q(1,.5) else [star(1000+110*j,330+(t*60+40*j)%90,16,'#dff4ff',3,t) for j in range(5)]),i==2 and (laptop(1000,820,1.5,lambda:None) if False else None,R(880,330,640,420,'#3a3f5a',11,22,sh=(-14,-12)),fanp(1200,540,1.15,t))) and None)
def grid100(x,y,n,a,t):
    R(x-400,y-170,800,340,'#2a1f5c',11,26,sh=(-14,-12)); m=int(n*PC(t,a,a+1.3)+.01)
    for j in range(100): px=x-360+37.5*(j%20); py=y-130+62*(j//20); EL(px,py,12,12,'#ffcf3f' if j<m else '#5a4f9c',0); EL(px,py+24,10,14,'#ffcf3f' if j<m else '#5a4f9c',0)
    return m
def _ice(c,n,l,cold):
    def f(t,q,D,i):
        if i==0 and not cold: fig(t,RES,x=560,y=940,s=1.25,mood='joy',look=.6,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); pack(1100,560,2,'#ff5a3a',t); pack(1500,560,2,'#4db6ff',t); return
        if i<(1 if cold else 2):
            for x,w in((380,4),(960,1),(1540,3)): Fg(t,x,'smile','idle',who=crowd(w),s=1.1); pack(x,940-1.1*455-10,1.1,c,t); (warm(x,390,34,t,h=70) if not cold else [star(x-60+60*j,330+(t*50+30*j)%70,12,WH,3,t) for j in range(3)])
        elif i==(1 if cold else 2): m=grid100(1180,560,n,q(i,.15),t); TX(ar(m)+' من ١٠٠',1180,300,120,WH,st=10,sc=K); Y(t,420,q(i,.5),crowd(4),1.15,mood='smile') if not cold else Fg(t,420,'smile','idle',who=crowd(4),s=1.15); pack(420,940-1.15*455-10,1.1,c,t)
        else: brainguy(960,935,1.4,t,'joy',0,la=(35,30),ra=(35,30)); [star(560+160*j,260+(t*70+60*j)%260,16,'#dff4ff',3,t) for j in range(6)]
    return f
SC('ice','lab',[],[(0,.3,T_('تجربة طريفة',1290,250,140)),(1,.15,C_('كيس ساخن',960,200,120,'#d8442a')),(2,.5,C_('ساخن',1180,830,110,'#d8442a'))],pre=_ice('#ff5a3a',41,'ساخن',False))
SC('ice2','lab|lab|stage',[],[(0,.3,C_('كيس بارد',960,200,120,'#2f7fe0')),(1,.5,C_('بارد',1180,830,110,'#2f7fe0')),(2,.3,T_('لا يحتاج مروحة!',960,160,150,('#dff4ff','#4db6ff')))],pre=_ice('#4db6ff',9,'بارد',True))
@scene('bored')
def bored(t,q,D):
    i=idx(t,q)
    if i==0 and t<q(0,.62): env('room',t,D,amb='#4a4688',light=(1060,560,560,'#7a6a90',.9)); bedscene(t,'tired',0,0); return lambda:ti('قبل النوم',480,200,140,pl(t,q(0,.25)))
    if i==0: env('hall',t,D); Y(t,960,q(0,.66),None,1.25,mood='bored',d=1.9); return lambda:ti('عند الملل',960,170,150,pl(t,q(0,.66)))
    env('stage',t,D); brainguy(1240,935,1.3,t,'joy',-.4,la=(110,30),ra=(35,30)); Fg(t,520,'tired' if t<q(1,.6) else 'wide','idle',look=.6,s=1.2); return lambda:speech('استيقظ!',1240,270,130,'#ffe0ea',pl(t,q(1,.45)),(0,1))
SC('check','ny',[act(480,'smug|joy','ptR|up',s=1.18)],[(0,.1,lambda t,a,b:count(1230,560,1.8,0,pl(t,a))),(0,.0,T_('توقف!',1230,190,150,FR)),(1,.15,T_('أنت قوي!',1230,190,150,FG))])
SC('why','stage',[],[(0,.45,T_('لماذا ينتقل؟',960,170,180))],pre=lambda t,q,D,i:[Y(t,x,q(0,.3)+.3*j,crowd(w),1.05,mood='neutral') for j,(x,w) in enumerate(((330,2),(750,5),(1170,6),(1590,7)))] and None)
exec(_c("@scene('mirror')","@scene('study')"))
def _half(t,q,D,i):
    if i==0:
        for j in range(10):
            x=260+155*j; a=q(0,.55)+.06*j; Y(t,x,a if j%2==0 else 1e6,crowd(j),.72,y=940,mood='neutral',look=0)
        R(620,150,680,390,'#1a1430',11,22,sh=(-14,-12)); bust(1160,450,.95,crowd(4),t,'tired')
    else: Fg(t,960,'think','open',s=1.2)
SC('half','hall|split',[],[(0,.7,T_('النصف!',840,340,130,FR)),(1,.15,Sp('هاااه...',420,420,130,'#fff2c0',(1,0))),(1,.5,Sp('أنا أقوى!',1500,420,130,'#e4ffb0',(-1,0))),(1,.3,T_('أنت؟',960,170,170))],pre=_half)
SC('kids','room|room|stage',[lambda t,q,i:(Y(t,620,q(1,.1),None,1.2,mood='smile',d=2) if i==1 else Fg(t,620,pk('happy|joy|happy',i),pk('open|idle|ptR',i),look=.6,s=1.2)),lambda t,q,i:i<2 and baby(1250,930,1.5,t,'smile' if t<q(1,.6) else 'joy')],[(0,.3,T_('لا ينتقل!',1250,130,140,FG)),(1,.6,Sp('هاهاها!',1650,300,110,'#fff2c0',(-.6,1))),(2,.35,lambda t,a,b:year_(1250,610,2.0,ar(4),pl(t,a,b),'سنوات','#d8468a')),(2,.5,T_('تبدأ العدوى',1250,170,140))])
SC('kids2','river|stage',[act(560,'happy|think','idle|think',s=1.15),lambda t,q,i:i==0 and Fg(t,1250,'smile' if t<q(0,.5) else 'joy','idle',who=crowd(5),s=.72,look=-.6)],[(0,.5,Hh(900,420,1.4)),(0,.6,T_('يفهم المشاعر',960,170,140,FG)),(1,.1,C_('تثاؤب',1050,420,130,'#2f7fe0')),(1,.3,lambda t,a,b:TX('= ؟',1300,420,130,WH,st=10,sc=K,k=pl(t,a,b))),(1,.45,C_('مشاعر',1540,420,130,'#d8468a'))])
exec(_c("@scene('study')","@scene('feel')"))
def _order(t,q,D,i):
    board(1080,540,1300,720,1)
    for j,(l,v,c,p,f) in enumerate((('العائلة',.95,NC[2],0,.3),('الأصدقاء',.7,NC[3],1,.05),('المعارف',.42,NC[0],1,.5),('الغرباء',.2,'#6a7090',2,.4))):
        a=q(p,f); k=eo(PC(t,a,a+.5)); y=290+150*j
        if k>0: R(1380-760*v*k,y-44,760*v*k+10,88,c,8,18); TX(l,1550,y,70,WH,st=8,sc=K); ev('pop',a)
SC('order','stage',[act(260,'joy|happy|neutral','ptR|ptR|idle',s=1.05)],[(0,.1,T_('من يعديك أكثر؟',1080,110,110))],pre=_order)
def _dog(t,q,D,i):
    if i==0: Y(t,620,q(0,.3),None,1.2,mood='smile',look=.6); dogy(1250,935,1.5,t,q(0,.75),look=-.6)
    else:
        if i==1: fig(t,RES,x=300,y=940,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); yawn(300,940,1.15,yk(t,q(1,.3),2),RES['skin'])
        for j in range(29):
            x=(620 if i==1 else 330)+(145 if i==1 else 182)*(j%8); y=430+165*(j//8); yy=j<21 and i==2; dog(x,y,.5,t,(1 if t>q(2,.1)+.05*j else 0) if yy else 0,('#c98a4a','#8a93b0','#e0b070')[j%3] if not(i==2 and not yy) else '#6a6a80',mood='happy' if j<21 or i==1 else 'neutral')
SC('dog','street|lab|lab',[],[(0,.6,T_('نعم!',960,170,180,FG)),(1,.5,T_('٢٩ كلباً',1130,170,150)),(2,.2,T_('٢١ تثاءبوا!',960,160,160,FR))],pre=_dog)
SC('but','street|stage|study',[act(520,'sad|happy|joy','idle|open|idle',s=1.15),act(1380,'neutral|happy|happy','idle|idle|wave',who=crowd(1),look=-.4,s=1.15)],[(0,.3,T_('لا تحزن!',960,170,160)),(1,.2,Hh(950,480,1.6)),(1,.3,T_('ما زال يحبك',960,170,140,FG)),(2,.05,C_('لم ينتبه',960,230,100,NC[0])),(2,.25,C_('نام جيداً',960,420,100,NC[1])),(2,.6,C_('ما زالوا يدرسون',960,620,90,NC[4]))])
exec(_c("@scene('feel')","@scene('sit')"))
def room3(t,q,ph,fr,m0,m1,pose=None):
    for j,(x,w) in enumerate(((820,1),(1200,3),(1580,6))): a=q(ph,fr)+.25*j; k=on(t,a,.25); Fg(t,x,m0 if k<.5 else m1,'idle',who=crowd(w),look=-.6,s=1.08,y=940-(jump(t+.1*j,a,20) if m1=='joy' and k>0 else 0),to=pose or 'idle',k=k)
@scene('angry')
def angry(t,q,D):
    i=idx(t,q); env('hall',t,D); g_=eio(PC(t,.2,q(0,.7))); x=lp(-120,360,g_); Fg(t,x,'angry',who=FO('#d8443c','spike'),look=.8,s=1.15,**(gait(480*g_,1,1.15) if 0<g_<1 else dict(la=(40,-95),ra=(40,-95)))); room3(t,q,1,.45,'smile','worry'); i==1 and t>q(1,.45) and cloudp([(1060,330,70),(1180,290,90),(1310,330,76),(1180,370,80)],'#6a7090')
    return lambda:(speech('...',380,300,130,WH,pl(t,q(1,.05),q(1,.5)),(0,1)),ti('توتر!',1200,110,150,pl(t,q(1,.55)),FR))
@scene('happy')
def happy(t,q,D):
    i=idx(t,q); env('hall',t,D,light=(960,560,900,'#8a7a4a',.9)); g_=eio(PC(t,.2,q(0,.8))); x=lp(-120,360,g_); Fg(t,x,'joy',who=crowd(0),look=.8,s=1.15,**(gait(480*g_,1,1.15) if 0<g_<1 else dict(la=(110,40),ra=(110,40)))); room3(t,q,1,.4,'worry','joy','up')
    return lambda:(speech('هاهاها!',420,260,120,'#fff2c0',pl(t,q(0,.5)),(0,1)),ti('الكل يضحك!',1200,160,150,pl(t,q(1,.5)),FG))
SC('laugh','ny|split',[lambda t,q,i:i==0 and Fg(t,960,'joy','up',s=1.22,y=940-jump(t,0,26)),lambda t,q,i:i==1 and Fg(t,480,'smile','idle',s=1.1,look=0),lambda t,q,i:i==1 and [Fg(t,x,'joy','up',who=None if j==1 else crowd(w),s=1.0,y=940-abs(18*math.sin(t*6+j)),look=0) for j,(x,w) in enumerate(((1180,1),(1440,0),(1700,3)))]],[(0,.25,T_('الضحك معدٍ!',960,160,170,LA)),(1,.1,C_('وحدك: ١',480,280,120,'#5d6886')),(1,.45,C_('مع الناس: ٣٠',1440,280,120,'#35a06a'))])
SC('so','street|stage',[act(960,'think|think','open|think',s=1.15,look=0)],[(0,.3,C_('تأخذ',430,330,140,NC[0])),(1,.05,C_('وتعطي',1490,330,140,NC[1])),(1,.5,T_('ماذا تفعل؟',960,170,160))],pre=lambda t,q,D,i:[heartp(lp(200,860,((t*.5+j/3)%1)) if i==0 else lp(1060,1720,((t*.5+j/3)%1)),620+30*math.sin(t*3+j),.6) for j in range(3)] and None)
exec(_c("@scene('sit')","@scene('smile')").replace("def sit(","def sit0(").replace("@scene('sit')",""))
@scene('sit')
def sit(t,q,D):
    if t<q(1)-.1: return sit0(t,q,q(1)-.1)
    env('street',t,D); k=(t-q(1))*90; Fg(t,700+k,'think',look=.5,s=1.18,**gait(k,1,1.18)); return lambda:(chip('أخف؟',500,300,130,NC[1],pl(t,q(1,.55))),chip('أم أثقل؟',1420,300,130,'#a0203a',pl(t,q(1,.78))))
@scene('wall')
def wall(t,q,D):
    i=idx(t,q); env('stage',t,D); Fg(t,380,'angry','idle',who=FO('#d8443c','spike'),look=.8,s=1.15,la=(40,-95),ra=(40,-95)); Fg(t,1480,'worry' if t<q(0,.6) else 'smile','idle',look=-.5,s=1.15,to='stop' if 'stop' in POSE else 'idle',k=on(t,q(0,.6),.25)); h=q(0,.6); k=pl(t,h)
    for j in range(4): u=((t*.6+j/4)%1); x=lp(560,1000 if t>h else 1350,u); star(x,560+40*math.sin(j*2),26,'#ff5a3a',6,t*3)
    if k>.01: EL(1060,620,40*k,330*k,'#8fe0ff',9,a=.75)
    return lambda:(chip('٢',1720,170,140,NC[1],pl(t,.3)),ti('لا تلبس غضبه!',900,150,140,pl(t,h,q(1)-.1)),speech('هذا شعوره هو',1300,250,96,'#e4ffb0',pl(t,q(1,.45)),(.1,1)))
exec(_c("@scene('smile')","@END(").replace("def smile(","def smile0(").replace("@scene('smile')","").replace("rule(t,2)","rule(t,3)"))
@scene('smile')
def smile(t,q,D):
    if t<q(1)-.1: return smile0(t,q,q(1)-.1)
    j=0 if t<q(1,.33) else 1 if t<q(1,.66) else 2; env(('room','street','hall')[j],t,D); Fg(t,620,'joy','wave',look=.6,s=1.18); Fg(t,1300,'joy','wave',who=crowd((4,1,3)[j]),look=-.6,s=1.18); return lambda:ti(('في البيت','في الدكان','في العمل')[j],960,160,160,pl(t,q(1,(0,.33,.66)[j]),q(1,(.33,.66,2)[j])),LA)
def _stop(t,q,D,i):
    if i==2: Y(t,1300,q(2,.1),crowd(4),1.15,d=2.2,look=-.5)
    if i==1: P([(1200,480),(1440,480),(1410,820),(1230,820)],'#e8f6ff',10,sh=(-12,-8)); P([(1212,580),(1428,580),(1404,808),(1236,808)],'#6ac8ff',0); [R(x_,y_,60,54,'#dff4ff',6,10) for x_,y_ in((1250,560),(1335,590))]; [star(1200+80*j,420+(t*50+40*j)%90,14,'#dff4ff',3,t) for j in range(4)]
SC('stop','hall|study|hall',[act(520,'worry|happy|smug','head|idle|hips',s=1.18,look=.5),lambda t,q,i:i==0 and [Fg(t,x,'neutral','idle',who=crowd(w),s=1.05,look=-.5) for x,w in((1050,6),(1350,2),(1650,3))]],[(0,.4,T_('اجتماع مهم!',960,160,150,FR)),(1,.05,C_('من أنفك',560,220,110,NC[0])),(1,.55,C_('ماء بارد',1320,250,110,'#2f9ad8')),(2,.2,T_('لا تنظر!',960,160,170,FR))],pre=_stop)
@scene('doc')
def doc(t,q,D):
    if t<q(1)-.1: env('room',t,D,amb='#4a4688',light=(1060,560,560,'#7a6a90',.9)); bedscene(t,'smile',0,0); return lambda:ti('نوم أكثر!',520,200,150,pl(t,q(0,.6)),('#dfe8ff','#7f9bff'))
    env('lab',t,D); Fg(t,560,'smile',look=.6,s=1.18); fig(t,RES,x=1350,y=940,s=1.18,mood='smile',look=-.7,coat=True,la=(70,60),hk=('open','fist')); return lambda:ti('اسأل الطبيب',960,170,150,pl(t,q(1,.55)))
SC('recap','stage|stage',[act(440,'happy|joy','ptR|up',s=1.18)],[(0,.1,C_('التثاؤب ينتقل',1230,290,110,NC[0])),(0,.4,C_('الغضب ينتقل',1230,500,110,'#c8382c')),(0,.7,C_('الفرح ينتقل',1230,710,110,NC[1])),(1,.1,T_('ماذا تنشر؟',1230,430,190,LA))])
@scene('last')
def last(t,q,D):
    i=idx(t,q); env('ny' if i==0 else 'stage',t,D); [Y(t,x,q(0,.45)+.3*j if i==0 else 1e6,None if j==2 else crowd(w),1.05,d=2.2,mood='neutral' if i==0 else 'joy') for j,(x,w) in enumerate(((240,4),(600,1),(960,0),(1320,3),(1680,6)))]; return lambda:(ti('آخر اختبار!',960,160,170,pl(t,.3,q(1)-.1),FR),ti('هل نجحت؟',960,160,190,pl(t,q(1,.1)),FG))
exec(_s[_s.index("@END("):])
