from longkit import *
import re as _r
_s=open('../v09/sc.py').read(); exec(_s[_s.index('def worm('):_s.index("@scene('hook')")]); exec(_s[_s.index('def TH('):])
def wm(x,y,s,moods='smug',mic=False,i0=0): return lambda t,q,i: i>=i0 and worm(x,y,s,t,pk(moods,i),mic=mic)
LA=('#ffe98a','#ff9d1c')
@scene('hook')
def hook(t,q,D):
    i=idx(t,q); s2=q(1)-.1; h=q(2,.05)
    if i==0: env('street',t,s2,amb='#a8a0a0',light=(960,500,900,'#5a5a4a',.8)); Fg(t,900,'joy','idle',s=1.2,y=940-jump(t,0,20)); speaker(1460,935,1.1,t); notes(t,1460,500,5); [ev('note',.4+.5*j) for j in range(3)]; return lambda:ti('لا لا لا!',900,160,190,pl(t,.3),LA)
    u=t-s2; env('room',u,5,amb='#4a4688',z=(1.02,1.14),light=(1060,560,560,'#7a6a90',.9),shake=h-s2); bedscene(t,'tired' if i==1 else 'angry',.3,-.4); [ev('note',s2+.3+.3*j) for j in range(5)]
    return lambda:([note_(1090+225*math.cos(t*1.6+j*1.26),330+100*math.sin(t*1.6+j*1.26),1.2,CO[(j*3)%8],.2*math.sin(t*4+j)) for j in range(5)],ti('لا لا لا!',960,140,170,pl(t,s2+.4,h),LA),ti('الثالثة صباحاً',420,300,104,pl(t,s2+.9,h),('#dfe8ff','#7f9bff')),ti('لماذا؟!',960,150,210,pl(t,h),FR))
def _plan(t,q,D,i):
    if i==0: door3(1330,935,1.25,eio(on(t,q(0,.45),.5)),'؟','#7a4fd8'); t>q(0,.55) and notes(t,1000,640,4,r=500)
    if i==1: staff(1230,520,900,(.3,.5,.8,.5,.3,.5,.8,.5),((t-q(1))*.55)%1,t)
    if i==2: 
        for j,c in enumerate(('#2f7fe0','#35a06a','#d8468a')): kk=pl(t,q(2,.15+.13*j)); kk>.02 and (R(900+300*j-120*kk,420-150*kk,240*kk,300*kk,c,9,26,sh=(-12,-10)),TX('١٢٣'[j],900+300*j,420,170*kk+1,WH,st=10,sc=K)); 
SC('plan','stage',[act(480,'happy|think|joy','ptR|think|ptR',look=.7,s=1.18)],[(0,.45,T_('كيف تدخل؟',620,170,130)),(1,.2,T_('ألف مرة!',1230,190,140,FR)),(2,.15,T_('ثلاث حيل',1200,160,150,FG)),(2,.75,C_('غريبة جداً!',1500,660,90,'#d8263c',-.06))],pre=_plan)
@scene('worm')
def worm_(t,q,D):
    i=idx(t,q); h=q(0,.62); env('stage',t,D,shake=h,floor=('#4a8a5a','#1f4a3a')); Fg(t,520,'think' if t<h else 'shock' if i==0 else 'smile' if i==1 else 'happy','think' if t<h else 'open' if i==0 else 'idle',look=.7,s=1.2); x=lp(2200,1400,eo(PC(t,h-.15,h+.35))); worm(x,880,1.5,t,mic=True); t>h and i==0 and notes(t,1480,600,4)
    return lambda:(ti('دودة الأذن!',1000,170,200,pl(t,h,q(1)-.1),('#e4ffb0','#35c46a')),speech('أنا خيال فقط!',1380,420,96,'#e4ffb0',pl(t,q(1,.45),q(2)-.1),(.1,1)),chip('بالألمانية: أورفورم',1120,210,100,'#2a1f5c',pl(t,q(2,.4))))
def _common(t,q,D,i):
    if i==1: fig(t,RES,x=330,y=940,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); [Fg(t,820+215*j,'think','idle',who=crowd(j+1),s=.95,look=-.5) for j in range(5)]
    if i==2:
        board(960,560,1500,640,1); n=int(9*PC(t,q(2,.05),q(2,.45))+.01)
        for j in range(10): x=440+260*(j%5); y=560+290*(j//5); bust(x,y,.85,crowd(j+1),t,'joy' if j<n else 'neutral'); j<n and note_(x+74,y-175,.9,CO[(j*3)%8])
    if i==0: Fg(t,960,'worry','open',s=1.25)
SC('common','ny|lab|stage',[],[(0,.05,T_('وحدي؟',960,190,160)),(0,.75,T_('لا!',1400,330,200,FG)),(1,.25,Sp('هل تحدث لك؟',470,210,96,WH,(-.2,1))),(2,.3,T_('٩ من ١٠',960,140,150,FG))],pre=_common)
def guit(x,k=1): return lambda t,q,i: k and guitar(x,770,1.25,.25)
SC('who','stage|theatre|ny',[act(960,'think|joy|happy','think|up|hips',s=1.25,look=0)],[(0,.2,T_('من؟',960,170,180)),(1,.1,C_('يغني كثيراً',430,330,100,'#d8468a',-.05)),(1,.55,C_('يعزف',1500,330,110,'#2f7fe0',.05)),(2,.15,T_('يحب الموسيقى',960,170,150,FG)),(2,.3,Hh(520,420,1.2)),(2,.4,Hh(1400,420,1.2))],pre=lambda t,q,D,i:(i==1 and (guitar(1420,790,1.35,.2),notes(t,500,760,4)),i==2 and (speaker(330,935,.9,t),speaker(1590,935,.9,t,'#2f9ad8'))) and None)
def _half(t,q,D,i):
    if i==1: desk_=page(1230,500,760,620,.02,pl(t,q(1,.1),snd='paper'),[('الأحد: أغنية الصباح',PC(t,q(1,.2),q(1,.5))),('الاثنين: نفس الأغنية!',PC(t,q(1,.5),q(1,.8))),('الثلاثاء: ما زالت!',PC(t,q(1,.8),q(1,1.)))],'دفتري:',84)
    if i in(0,2): clockf(1260,520,290,0,0 if i==0 else 30*eio(PC(t,q(2,.2),q(2,.7))),1)
    if i==3: x=1100+520*abs(math.sin((t-q(3))*1.15-.0)); worm(x,900,1.25,t,mic=True)
SC('half','room|desk|stage|street',[act(480,'think|think|wide|joy','think|idle|idle|hips',look=.7,s=1.18)],[(0,.3,T_('كم تبقى؟',560,190,140)),(2,.3,T_('نصف ساعة!',1260,130,150,FR)),(3,.1,T_('مع السلامة!',700,180,120)),(3,.6,Sp('رجعت!',1250,500,130,'#e4ffb0',(0,1)))],pre=_half)
TW=dict(FO('#d8b48a','curly','#e8ecf5'),top='#7a5a48'); TW2=dict(crowd(6))
def must(x,s,y=940): hy=y-s*388; P([(x-40*s,hy+50*s),(x,hy+36*s),(x+40*s,hy+50*s),(x+22*s,hy+66*s),(x,hy+54*s),(x-22*s,hy+66*s)],'#e8ecf5',5)
def old(x,moods,poses,look=.6,s=1.18):
    a=act(x,moods,poses,look,s,TW)
    def d(t,q,i): a(t,q,i)
    return d
def sepia(t,q,D,i): LI.radial(960,560,1100,'#b08a50',.55)
SC('old','stage|study',[act(480,'think|happy','think|ptR',look=.7,s=1.18)],[(0,.3,T_('قديمة جداً!',1000,190,150)),(1,.05,lambda t,a,b:year_(1180,430,2.1,'١٨٧٦',pl(t,a,b))),(1,.55,lambda t,a,b:(book(1180,830,-.04,'#8a5a3a',3.0),chip('قصة مضحكة',1180,770,84,'#d8263c',pl(t,a,b))))])
def _story(t,q,D,i):
    sepia(t,q,D,i)
    if i==0: page(1250,500,620,560,.03,pl(t,.2,snd='paper'),[('أخبار اليوم',1),('~ لا لا لا ~',PC(t,q(0,.3),q(0,.6)))],'الجريدة',104)
    if i==1:
        f=t<q(1,.52)
        if f: page(1230,500,760,520,-.02,pl(t,q(1),snd='paper'),[('لا لا لا',PC(t,q(1,.15),q(1,.3))),('لا لا لا لا',PC(t,q(1,.3),q(1,.48)))],'عملي:',110)
    if i==2: cal(1330,580,1.9,'يوم',ar(1+int(4*PC(t,q(2),q(2,.9)))),'#8a5a3a',1)
@scene('story')
def story(t,q,D):
    i=idx(t,q); bed=i==1 and t>q(1,.52); env('room' if bed else 'study',t,D,amb='#4a4688' if bed else None,light=(1060,560,560,'#7a6a90',.9) if bed else None); _story(t,q,D,i)
    if bed: fig(t,TW,x=640,y=1060,s=1.15,legs=False,shadow=False,mood='tired'); R(440,800,840,160,'#a07af0',10,36); R(380,760,40,200,'#8a5530',8,6); notes(t,980,640,5)
    else: Fg(t,480,('happy' if t<q(0,.6) else 'wide','think','scared')[i],('ptR','read','head')[i],who=TW,look=.7,s=1.18); t>q(0,.6) and notes(t,480,360,4)
    return lambda:(ti('علقت!',480,170,150,pl(t,q(0,.65),q(1)-.1),FR),ti('لا لا لا!',700,190,160,pl(t,q(1,.75),q(2)-.1),LA) if bed else None,ti('أيام!',1330,150,160,pl(t,q(2,.3)),FR))
def _friend(t,q,D,i):
    sepia(t,q,D,i); h=q(1,.1); x=lp(700,1100,eio(PC(t,q(0,.5),h))); i==0 and t>q(0,.5) and worm(x,560,.7,t); i>=1 and worm(1560,900 if i==2 else 620,1.0 if i==2 else .7,t,'joy',mic=i==2)
SC('friend','street',[old(480,'happy|joy|smile','open|up|wave',.7),act(1230,'happy|wide|scared','idle|idle|head',who=TW2,look=-.6,s=1.18)],[(0,.55,Sp('لا لا لا!',520,210,110,'#fff2c0',(0,1))),(1,.35,T_('هدوء!',480,190,160,FG)),(2,.35,T_('مسكين!',1230,190,150,FR)),(2,.5,Sp('لا لا لا...',1560,560,90,'#e4ffb0',(0,1)))],pre=_friend)
DC=('#2f7fe0','#35a06a','#e08a1c','#d8468a')
SC('doors','stage',[act(960,'think|happy','think|open',s=1.05,look=0)],[(0,.3,T_('كيف تدخل؟',960,170,160)),(1,.05,T_('أربعة أبواب',960,170,160,FG))],pre=lambda t,q,D,i:[door3(x,935,.95,0,'١٢٣٤'[j],DC[j],k=pl(t,q(1,.1*j))) for j,x in enumerate((230,560,1360,1690))] and None)
def dpre(n,extra=None):
    def f(t,q,D,i): door3(330,935,1.05,eio(on(t,q(0,.25),.4)),'١٢٣٤'[n],DC[n]); t>q(0,.3) and notes(t,380,640,3,r=200); extra and extra(t,q,D,i)
    return f
def _d1(t,q,D,i):
    if i==1:
        a,b,c=q(1),q(1,.25),q(1,.7)
        if t<b: [R(1180+150*j,740-60*(j%2),130,200+60*(j%2),CO[(j*3)%8],8,10) for j in range(4)]; speaker(1400,560,.55,t)
        elif t<c: carp(1380,940,1.05,t,1,crowd(4),'joy',c='#35a0e0'); notes(t,1380,560,4)
        else: R(1100,330,640,400,'#2a2f4a',11,24,sh=(-14,-12)); rect(1126,356,588,348,'#ff7ab0'); gift(1420,650,1.1,'#ffcf3f',0,t); notes(t,1420,560,4); R(1380,730,80,200,'#2a2f4a',8,4)
SC('door1','street',[act(800,'happy|joy','ptL|idle',look=-.3,s=1.12)],[(0,.5,T_('قبل قليل',1100,200,150)),(1,.0,C_('السوق',1660,200,86,'#2f7fe0')),(1,.25,C_('السيارة',1400,200,86,'#2f7fe0')),(1,.7,C_('الإعلان',1130,200,86,'#2f7fe0'))],pre=dpre(0,_d1))
def _d2(t,q,D,i):
    k=PC(t,q(1),q(1,.9)) if i else 0; pts=[(900,900),(1100,780),(1330,820),(1540,660),(1760,700)]; i and (L(pts,40+60*k,K,sm=True),L(pts,24+60*k,mix('#8a93b0','#ffcf3f',k),sm=True))
    if i: u=((t-q(1))*(.5+.7*k))%1; p=pts[min(3,int(u*4))]; p2=pts[min(4,int(u*4)+1)]; f=u*4-int(u*4); note_(lp(p[0],p2[0],f),lp(p[1],p2[1],f)-40,1.5,'#ff6b9d')
SC('door2','stage',[act(760,'happy|smug','open|hips',look=.3,s=1.1)],[(0,.45,T_('سمعتها كثيراً',1180,190,140)),(0,.6,lambda t,a,b:chip('× '+ar(1+int(19*PC(t,a,a+1.0))),1350,480,170,'#35a06a',pl(t,a,b))),(1,.3,T_('طريق أسهل!',1300,220,150,FG))],pre=dpre(1,_d2))
def _d3(t,q,D,i):
    if i==1: polaroid(1330,520,2.3,.05,sea_,pl(t,q(1),snd='shutter')); t>q(1,.4) and notes(t,1330,420,5,r=500)
    if i==2: [(chip('كلمة',1180,330,120,'#2f7fe0',pl(t,q(2,.25))),polaroid(1560,420,1.3,.08,pal_,pl(t,q(2,.55))),house_(1290,900,.55,pl(t,q(2,.8))))]
def house_(x,y,s,k):
    if k>.02:
        with T(x,y,0,s*k): R(-220,-340,440,340,'#ffcf8a',10,8,sh=(-14,-12)); P([(-270,-330),(0,-540),(270,-330)],'#d8463c',10); R(-50,-170,100,170,'#a0503c',9,8); [R(q_*130-45,-270,90,90,'#8fd8ff',8,6) for q_ in(-1,1)]
SC('door3','river|river|stage',[act(780,'think|wide|happy','think|open|idle',look=.6,s=1.12)],[(0,.5,T_('تذكّرت!',1250,220,160)),(1,.5,T_('أغنية الصيف!',1100,160,130,('#dff4ff','#5ab0ff')))],pre=dpre(2,_d3))
def _d4(t,q,D,i):
    if i==1:
        if t<q(1,.45): R(1100,720,560,210,'#aab4d0',10,20,sh=(-12,-10)); R(1160,690,440,60,'#dfe8f8',8,20); [EL(1280+80*j,690+6*math.sin(t*5+j),40,24,WH,6) for j in range(4)]; L(Q_((1500,690),(1500,560),(1420,590)),26,K,sm=True); L(Q_((1500,690),(1500,560),(1420,590)),14,'#aab4d0',sm=True)
        else: R(1420,430,24,510,'#5d6886',8,4); R(1340,360,190,120,'#2f7fe0',9,14); TX('حافلة',1435,418,58,WH)
    if i==2: brainguy(1360,935,1.1,t,'bored' if t<q(2,.5) else 'joy',-.3,la=(35,30),ra=(35,30)); t>q(2,.5) and (notes(t,1360,520,5,r=520),)
SC('door4','study|street|stage',[act(780,'bored|bored|happy','idle|hips|idle',look=.6,s=1.12)],[(0,.5,T_('ملل...',1200,220,170,('#e8ecf8','#97a2c0'))),(2,.1,Sp('صمت؟ لا!',1360,400,96,'#ffe0ea')),(2,.6,T_('موسيقى!',1330,150,160,LA))],pre=dpre(3,_d4))
SC('quiz','ny',[act(960,'happy|think','ptR|think',s=1.1,look=0)],[(0,.2,T_('سؤال لك!',960,160,160)),(1,.1,lambda t,a,b:clockf(960,210,120,0,60*PC(t,a,a+3.6),pl(t,a,b)))],pre=lambda t,q,D,i:[door3(x,935,.9*(1+.05*math.sin(t*5+j)*(i==1)),0,'١٢٣٤'[j],DC[j],k=1) for j,x in enumerate((230,560,1360,1690))] and None)
def _which(t,q,D,i):
    if i==0: [note_(900+200*j,460+60*(j%2)+12*math.sin(t*4+j),2.2 if j==2 else 1.5,'#ff4a6a' if j==2 else '#8a93b0') for j in range(5)]
    if i==1: fig(t,RES,x=330,y=940,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); [Fg(t,820+215*j,'happy','idle',who=crowd(j+1),s=.95,look=-.5) for j in range(5)]
    if i==2: [(R(820+330*j-130,380,260,330,c,10,26,sh=(-14,-12)),TX('١٢٣'[j],820+330*j,545,210,WH,st=11,sc=K)) for j,c in enumerate(('#d8443c','#2f7fe0','#e08a1c')) if t>q(2,.2+.2*j)]; [ev('pop',q(2,.2+.2*j)) for j in range(3)]
@scene('which')
def which(t,q,D):
    i=idx(t,q); env(('stage','lab','stage')[i],t,D); _which(t,q,D,i); i!=1 and Fg(t,420,'think' if i==0 else 'joy','think' if i==0 else 'ptR',look=.7,s=1.18); return lambda:(ti('لماذا هذه؟',1300,190,150,pl(t,q(0,.3),q(1)-.1)),chip('٣٠٠٠ شخص',1150,240,130,'#7a4fd8',pl(t,q(1,.25),q(2)-.1)),ti('ثلاثة أسرار',1150,190,150,pl(t,q(2,.1)),FG))
SC('fast','street',[lambda t,q,i:Fg(t,620,'joy','up',s=1.2,look=.4,y=940-jump(t,0,46))],[(0,.1,C_('١',190,180,130,'#d8443c')),(0,.3,T_('سريعة!',700,170,180,FR))],pre=lambda t,q,D,i:(speaker(1420,935,1.3,t*1.5),notes(t,1420,420,6,1.8,600)) and None)
SC('easy','stage',[act(420,'happy','ptR',look=.7,s=1.18)],[(0,.1,C_('٢',190,180,130,'#2f7fe0')),(0,.25,T_('لحن سهل',1200,190,160)),(0,.75,C_('مثل أغاني الأطفال',1200,830,84,'#35a06a'))],pre=lambda t,q,D,i:staff(1200,520,1000,(.1,.3,.5,.7,.9,.7,.5,.3),PC(t,q(0,.2),q(0,.8)),t))
SC('jumpy','stage',[act(420,'think|joy','think|ptR',look=.7,s=1.18)],[(0,.1,C_('٣',190,180,130,'#e08a1c')),(0,.55,T_('قفزة!',1200,170,180,FR)),(1,.0,C_('سهلة',960,830,110,'#35a06a')),(1,.5,C_('وغريبة',1400,830,110,'#d8263c'))],pre=lambda t,q,D,i:staff(1200,520,1000,(.2,.3,.4,.3,.2,1.05,.3,.2),PC(t,q(0,.2),q(0,.85)) if i==0 else 1,t,hi=5),shake=(0,.62))
def _ads(t,q,D,i):
    if i>=1: R(900,300,800,480,'#2a2f4a',12,26,sh=(-14,-12)); rect(930,330,740,420,lin(930,330,1670,750,'#ffcf8a','#ff7ab0')) if i==1 else rect(930,330,740,420,'#1a1430'); R(1250,780,100,150,'#2a2f4a',8,4); i==1 and (gift(1130,710,1.3,'#7a4fd8',0,t),notes(t,1460,720,5,1.3))
SC('ads','stage|study|study',[act(480,'smug|happy|wide','hips|idle|head',look=.6,s=1.18)],[(0,.2,T_('الشركات تعرف!',960,190,150)),(1,.35,C_('قصير',1550,200,84,'#2f7fe0')),(1,.6,C_('سريع',1300,200,84,'#d8443c')),(1,.8,C_('سهل',1060,200,84,'#35a06a')),(2,.55,Sp('صابون! صابون!',560,190,104,'#fff2c0',(-.1,1)))],pre=_ads)
@scene('loop')
def loop(t,q,D):
    i=idx(t,q); env('stage',t,D); brainguy(400,935,1.2,t,('think','happy','worry')[i],.6,la=(35,30),ra=(88,4)); w=940; X0=780; T0=q(1); e_=.55
    a=0 if i==0 else PC(t,T0,T0+2.6)*e_ if i==1 else (((t-q(2))*.5)%1)*e_/.999
    if i==2: [ev('whoosh',q(2)+2*j+1.9) for j in range(3)]
    def over():
        R(X0-30,430,w+60,150,'#1a1430',9,40,sh=(-12,-10)); 
        with clip(rr(X0,456,w,98,30)): rect(X0+w*(1-a),456,w,98,lin(X0,0,X0+w,0,'#ff8a3d','#ffd84a')); rect(X0,456,w*(1-e_),98,'#5a6090')
        TX('؟ ؟ ؟',X0+w*(1-e_)/2,500,80,WH,a=.9); note_(X0+w*(1-a),470,1.4,'#ff6b9d',.1); chip('البداية',X0+w-70,680,76,'#ff8a3d',pl(t,.5)); chip('النهاية؟',X0+110,680,76,'#5a6090',pl(t,q(1,.5)))
        ti('نفس المقطع!',1240,260,140,pl(t,q(0,.4),q(1)-.1)); ti('الجزء السهل',1240,260,140,pl(t,q(1,.55),q(2)-.1),FG); ti('من البداية!',1240,260,160,pl(t,q(2,.55)),FR)
    return over
SC('test','ny',[act(620,'happy|joy|worry','open|idle|head',look=.5,s=1.22)],[(0,.1,T_('جرّب الآن!',960,160,160)),(1,.05,C_('المقطع ١',1330,360,110,'#35a06a')),(1,.2,Vv(1640,360,1.1)),(1,.55,C_('المقطع ٣',1330,560,110,'#d8443c'),2),(2,.05,T_('ممم...',620,190,150,FR)),(2,.1,lambda t,a,b:TX('؟',1640,560,190,'#ffd84a',st=11,sc=K,k=pl(t,a,b)))],pre=lambda t,q,D,i:i==0 and notes(t,1330,720,5,1,500) and None)
def _tempo(t,q,D,i):
    if i==1:
        b=abs(math.sin(t*6.5)); R(640,604,1000,40,'#c98552',9,8); R(700,640,44,290,'#8a5530',8,4); R(1540,640,44,290,'#8a5530',8,4); speaker(1420,604,.5,t); [ev('click',q(1)+.48*j) for j in range(int((q(2)-q(1))/.48))]; Fg(t,420,'joy','ptR',look=.7,s=1.18,y=940-16*b); b<.35 and [L(ell(690,600,44+30*j,30+18*j,a0=3.5,a1=5.9,n=8),7,'#ffd84a',sm=True) for j in range(2)]
    if i==2: R(760,440,900,90,'#35c46a',9,18); R(760,710,860,90,'#ffb02a',9,18); TX('الأغنية الحقيقية',1210,375,80,WH,st=9,sc=K); TX('في رأسك',1190,645,80,WH,st=9,sc=K); k=(t*.5)%1; [note_(780+850*k,y,1.3,'#ff6b9d') for y in(470,740)]
SC('tempo','stage|lab|stage',[lambda t,q,i:i!=1 and Fg(t,420,pk('wide|joy|joy',i),pk('open|ptR|ptR',i),look=.7,s=1.18)],[(0,.2,T_('عجيب!',960,220,210)),(1,.35,C_('طق طق طق',1080,420,130,'#2f7fe0')),(2,.3,T_('نفس السرعة تقريباً!',1200,180,130,FG))],pre=_tempo)
SC('good','stage|river',[act(620,'think|joy','think|up',look=.5,s=1.22)],[(0,.2,C_('سيئة؟',1330,420,160,'#a0203a')),(0,.8,Xx(1330,420,170,34)),(1,.3,Hh(1180,430,1.6)),(1,.45,T_('جميلة!',1350,220,160,FG)),(1,.8,C_('أو عادية',1390,640,100,'#5d6886'))],pre=lambda t,q,D,i:i==1 and worm(1400,900,1.0,t,'joy') and None)
def _film(t,q,D,i):
    if i==1: polaroid(1250,520,2.6,0,(sea_,pal_)[int(t/1.3)%2],1); notes(t,1620,820,4)
    if i==2: board(1150,540,980,720,1); meter(930,800,420,.42,'#8a93b0','بدون أغنية',66); meter(1370,800,420,.42+.45*eo(PC(t,q(2,.6),q(2,.9))),'#ffb02a','مع الأغنية',66)
    if i==3: brainguy(960,935,1.3,t,'joy',0,la=(70,60),ra=(70,60)); [polaroid(x,y+12*math.sin(t*2+x),1.2,r,f,pl(t,q(3,.1*j))) for j,(x,y,r,f) in enumerate(((330,360,-.1,sea_),(1590,360,.1,pal_),(300,760,.08,food_)))]; notes(t,1500,820,4)
SC('film','stage|theatre|lab|ny',[lambda t,q,i:i<3 and Fg(t,420,pk('joy|happy|joy',i),pk('up|idle|ptR',i),look=.7,s=1.18,who=None if i==0 else crowd(1))],[(0,.3,T_('ومفيدة!',960,200,190,FG)),(2,.3,T_('تذكّر الفيلم',1150,260,110)),(3,.35,T_('مراجعة!',960,170,160,LA))],pre=_film)
def _learn(t,q,D,i):
    if i==1: [chip(c,960+210*(3-j%4),330+230*(j//4)+14*math.sin(t*5+j),150,CO[(j*3)%8],pl(t,q(1,.1+.08*j))) for j,c in enumerate('أبتثجحخد')]; notes(t,1300,820,4)
    if i==2: page(1230,480,760,540,.02,pl(t,q(2),snd='paper'),[('٧ × ٨ = ٥٦',PC(t,q(2,.1),q(2,.35)))],'درس صعب:',120); t>q(2,.45) and notes(t,1230,760,6,1.2,600)
    if i==3: board(1270,500,720,560,1,lambda:(TX('٧ × ٨ = ٥٦',0,-110,120,WH),L([(-260,-10),(260,-10)],7,'#5a4f9c'),TX('لا لا لا',0,90,110,'#ffd84a'))); worm(1700,900,1.05,t,'joy',mic=True)
SC('learn','study|study|desk|hall',[act(440,'det|joy|happy|joy','hips|up|idle|up',look=.7,s=1.18)],[(0,.3,T_('للدراسة!',1100,300,200,FG)),(0,.4,lambda t,a,b:book(1100,720,-.05,'#2f7fe0',3.2*pl(t,a,b)+.01)),(2,.5,C_('× ٢',1560,800,120,'#d8263c')),(3,.45,Sp('أنا أراجع لك!',1560,160,90,'#e4ffb0',(.3,1)))],pre=_learn)
@scene('sleep')
def sleep_(t,q,D):
    i=idx(t,q)
    if i<3:
        env('room',t,D,amb='#4a4688',light=(1060,560,560,'#7a6a90',.9)); m=('worry','smile','tired')[i]; bedscene(t,m,.3,-.4); i==1 and t<q(1,.6) and speaker(1620,930,.55,t); (i==2 or (i==1 and t<q(1,.6))) and notes(t,1090,420,5)
        return lambda:(ti('انتبه!',560,180,170,pl(t,q(0,.1),q(1)-.1),FR),chip('مختبر النوم',470,230,100,'#2f7fe0',pl(t,q(1,.65),q(2)-.1)),ti('نوم أسوأ!',560,200,160,pl(t,q(2,.6),q(3)-.1),FR))
    env('street',t,D); Fg(t,620,'joy',look=.7,s=1.18,**gait(240*t,1,1.18)); notes(t,760,520,4); return lambda:(chip('في الطريق',1350,360,120,'#35a06a',pl(t,q(3,.25))),V_(t,1730,360,1.1,q(3,.35)),chip('في السرير',1350,590,120,'#a0203a',pl(t,q(3,.7))),X_(t,1350,590,130,q(3,.85),26))
SC('enough','stage',[act(480,'det|joy','hips|ptR',look=.7,s=1.2)],[(0,.3,T_('كيف تخرج؟',960,180,160)),(1,.1,T_('ثلاث حيل!',1150,170,170,FG))],pre=lambda t,q,D,i:(i==0 and worm(1400,880,1.4,t,mic=True),i==1 and _plan2(t,q)) and None)
def _plan2(t,q): [(lambda kk:kk>.02 and (R(880+310*j-120*kk,520-160*kk,240*kk,320*kk,c,9,26,sh=(-12,-10)),TX('١٢٣'[j],880+310*j,520,180*kk+1,WH,st=10,sc=K)))(pl(t,q(1,.1+.15*j))) for j,c in enumerate(('#2f7fe0','#35a06a','#d8468a'))]
@scene('full')
def full(t,q,D):
    i=idx(t,q); env('theatre' if i<2 else 'ny',t,D,light=(960,560,760,'#8a7a5a',.9)); h=q(0,.85); 
    if i==2: [Fg(t,x,'joy','idle',who=crowd(w),s=1.1,to='up',k=on(t,q(2,.4)+.12*j,.25)) for j,(x,w) in enumerate(((420,4),(780,1),(1140,3),(1500,6)))]; return lambda:(ti('نجحت معي!',960,170,150,pl(t,q(2,.45)),FG),)
    Fg(t,460,'happy' if t<h else 'joy','idle',look=.6,s=1.15,to='up',k=on(t,h,.25)); a=PC(t,.4,h)
    def over():
        rule(t,1); R(780,430,920,140,'#1a1430',9,40,sh=(-12,-10)); 
        with clip(rr(806,454,868,92,28)): rect(806+868*(1-a),454,868,92,lin(806,0,1674,0,'#35c46a','#b8f08a'))
        note_(806+868*(1-a),474,1.4,'#ff6b9d',.1); ti('النهاية!',1240,720,180,pl(t,h,q(1)-.1),FG); boomc(t,h,1240,560)
        if i==1: k=pl(t,q(1,.3)); k>.01 and R(806,454,300*k,92,'#ffcf3f',8,28); chip('الجزء الناقص',960,680,90,'#e08a1c',pl(t,q(1,.45)))
    return over
@scene('puzzle')
def puzzle(t,q,D):
    i=idx(t,q); env('desk',t,D); fig(t,x=960,y=1010,s=1.2,legs=False,shadow=False,mood=('think','bored','tired','joy')[i],look=.4,ly=.5 if i in(0,2) else 0,ra=(34,-150)); desk(850); N=[(0,'٥'),(4,'٢'),(8,'٩'),(2,'٧'),(6,'٤'),(1,'١'),(3,'٨'),(5,'٦'),(7,'٣')]
    x=lp(1500,2300,ei(on(t,q(0,.75),.6))) if i==0 else lp(2200,1500,eo(on(t,q(i,.6),.5))) if i<3 else 2300; worm(x,840,1.05,t,'worry' if i==0 else 'joy'); i in(1,2) and ev('whoosh',q(i,.6))
    def grid(k0): [R(-205+140*(j%3),-205+140*(j//3),130,130,WH,5,10) for j in range(9)]
    def over():
        rule(t,2) if i==0 else None
        if i==0: board(420,470,470,470,pl(t,.35),lambda:(grid(0),[TX(n,-140+140*(j%3),-142+140*(j//3),100,'#4a2ac0',k=pl(t,.7+.22*jj,snd='click')) for jj,(j,n) in enumerate(N)]))
        if i==1: board(420,470,470,470,1,lambda:TX('١ + ١',0,0,170,WH)); chip('سهل جداً',420,180,90,'#5d6886',pl(t,q(1,.35)))
        if i==2: board(420,470,470,470,1,lambda:[TX(w,x_,y_,z_,WH) for w,x_,y_,z_ in(('∑',-120,-110,130),('√',60,-120,150),('%',-100,90,140),('؟؟',90,90,130))]); chip('صعب جداً',420,180,90,'#d8263c',pl(t,q(2,.2)))
        if i in(1,2): speech('رجعت!',1480,430,110,'#e4ffb0',pl(t,q(i,.68)),(.2,1))
        if i==3: board(420,470,470,470,1,lambda:grid(0)); book(1480,790,0,'#e08a1c',2.2); chip('متوسط',420,180,96,'#35a06a',pl(t,q(3,.15))); V_(t,420,470,2.2,q(3,.35)); chip('أو قصة',1480,600,96,'#35a06a',pl(t,q(3,.75)))
    return over
@scene('gum')
def gum(t,q,D):
    i=idx(t,q)
    if i==0: h=q(0,.72); env('stage',t,D,floor=('#d85a9a','#7a2a6a'),shake=h); r=lp(8,150,eio(PC(t,h,D*.0+q(0,1.)+.2))) if t>h else 0; Fg(t,960,'smug' if t<h else 'joy','hips',s=1.35); gumhead(960,940,1.35,t,r); return lambda:(rule(t,3),ti('علكة!',960,170,210,pl(t,h),('#ffe0ee','#ff5a9d')))
    env('lab',t,D); r=26+34*(.5+.5*math.sin(t*2.6)); [(Fg(t,x,'smile' if i==1 else 'happy','idle',who=crowd((4,1,6)[j]),s=1.08),gumhead(x,940,1.08,t,r if i==1 else 18+10*math.sin(t*6+j))) for j,x in enumerate((430,820,1210))]; fig(t,RES,x=1650,y=935,s=1.08,mood='smile',look=-.7,coat=True,la=(35,60)); n=lp(1,.38,eio(PC(t,q(2,.2),q(2,.8))))
    def over():
        for j in range(8): x_=280+185*j; k=1-cl((j/8-n)*8+1) if j/8>n-.12 and i==2 else 1; note_(x_,350,1.6,CO[(j*3)%8],.1*math.sin(t*4+j),k); i==2 and j/8>=n and X_(t,x_+14,335,46,q(2,.2)+(1-j/8)*.9,16)
        ti('مرات أقل!',960,120,140,pl(t,q(2,.6)),FG)
    return over
def _mouth(t,q,D,i):
    EL(1250,545,400,235,'#ffe4d0',11,sh=(-14,-12)); o=.5+.5*math.sin(t*(9 if i==0 else 6)); EL(1250,540,230,40+(110 if i==0 else 50)*o,'#8a1a3a',12); i==0 and EL(1250,570+40*o,110,40*o+6,'#ff7b87',0); i==1 and EL(1250+60*math.sin(t*6),540,86,54,'#ff8fc0',9)
SC('mouth','stage',[act(420,'think|joy','think|ptR',look=.7,s=1.18)],[(0,.4,T_('فمك يغني أيضاً',1200,190,130)),(1,.2,T_('مشغول!',1200,190,160,('#ffe0ee','#ff5a9d'))),(1,.6,Sp('ممم! ممم!',1640,690,80,'#e4ffb0',(0,1)))],pre=lambda t,q,D,i:(_mouth(t,q,D,i),i==1 and worm(1640,920,.8,t,'worry')) and None)
def _dont(t,q,D,i):
    u=1+.5*PC(t,q(1),q(1,.9)) if i==1 else (1.5 if t<q(2,.45) else lp(1.5,.6,eio(PC(t,q(2,.45),q(2,.95))))) if i==2 else 1
    x=1400 if t<q(2,.7) or i<2 else lp(1400,2300,ei(PC(t,q(2,.7),q(2,1.)+.4))); i>=1 and worm(x,900,u,t,'smug' if i==1 else 'happy',mic=True)
SC('dont','stage|stage|river',[act(500,'det|angry|smile','hips|head|idle',look=.7,s=1.2)],[(0,.3,T_('خطأ واحد!',960,200,180,FR)),(1,.3,Sp('انسَ! انسَ!',540,190,130,'#ffd0c8',(-.1,1))),(2,.1,T_('أقوى...',1400,300,130,FR),2) if False else (2,.55,T_('مع السلامة!',700,190,140,FG))],pre=_dont)
SC('when','room|lab',[act(520,'worry|smile','head|idle',look=.6,s=1.2)],[(0,.5,T_('لا تتوقف أبداً؟',1100,200,130,FR)),(1,.15,Sp('كيف أساعدك؟',1330,210,100,WH,(0,1))),(1,.7,C_('نادر',960,480,120,'#35a06a'))],pre=lambda t,q,D,i:(i==0 and notes(t,1250,760,6,1.3,600),i==1 and fig(t,dict(RES),x=1380,y=940,s=1.18,mood='smile',look=-.7,coat=True,la=(70,60),hk=('open','fist'))) and None)
def _recap(t,q,D,i):
    if i==0:
        for j,(w,c,f) in enumerate((('اسمعها كاملة','#2f7fe0',.12),('اشغل دماغك','#35a06a',.42),('امضغ علكة','#d8468a',.72))): chip('١٢٣'[j],1660,300+200*j,120,c,pl(t,q(0,f))); chip(w,1230,300+200*j,110,c,pl(t,q(0,f)+.08)); V_(t,830,300+200*j,.9,q(0,f)+.35)
    else: Fg(t,1330,'shock','head',who=crowd(4),look=-.6,s=1.18); k=eio(PC(t,q(1,.45),q(1,.85))); worm(lp(760,1560,k),600-160*math.sin(math.pi*k),.75,t,'joy')
SC('recap','stage|street',[act(440,'joy|smug','ptR|ptR',look=.7,s=1.18)],[(0,0,T_('تذكّر',440,190,130)),(1,.5,Sp('خذها!',480,200,130,'#fff2c0',(-.1,1))),(1,.85,T_('لااا!',1330,190,150,FR))],pre=_recap)
@END('أغنية رأسك؟','لا لا لا لا...')
def end(t,q,D):
    env('stage',t,3,glow=(960,560,420,'#3a2a10',.7)); brainguy(960,935-jump(t,0,26),1.5,t,'joy',0,la=(110+20*math.sin(t*6),30),ra=(110-20*math.sin(t*6),30)); notes(t,420,700,4); notes(t,1500,700,4,seed=3); L(ell(960,650,300,290,a0=3.45,a1=5.97,n=14),26,K,sm=True); L(ell(960,650,300,290,a0=3.45,a1=5.97,n=14),14,'#ff3b4e',sm=True); return lambda:ti('يحب الموسيقى!',960,140,170,pl(t,q(0,.5)),FG)
