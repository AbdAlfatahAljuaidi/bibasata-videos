from longkit import *
_s=open('../v12/sc.py').read(); _c=lambda a,b:_s[_s.index(a):_s.index(b)]
exec(_c('def phone_rec(',"@scene('hook')"))
LA=('#ffe98a','#ff9d1c'); NC=('#2f7fe0','#35a06a','#d8468a','#e08a1c','#7a4fd8')
def num(i): return lambda t,a,b:chip('١٢٣٤'[i],1720,170,140,NC[i],pl(t,a,1e9))
_Fg=Fg
def Fg(t,x,mood='neutral',pose='idle',*a,**k):
    _Fg(t,x,mood,pose,*a,**k)
    if pose=='phone': ph_(x,k.get('y',940),k.get('s',1.12))
def talk(x,s=1.2,look=.6,who=None,pose='idle',mood=('joy','happy'),only=None):
    def f(t,q,i):
        if only is None or i in only: Fg(t,x,mood[int(t*6)%2],pose,look=look,s=s,who=who)
    return f
def vmsg(x,y,k,t,w=620,c='#c8f7a8',dead=0):
    if k<.02: return
    with T(x,y,0,k): R(-w/2,-70,w,140,mix(c,'#8a93b0',dead),9,34,sh=(-12,-10)); EL(-w/2+70,0,42,42,'#35a06a' if not dead else '#5d6886',7); P([(-w/2+56,-20),(-w/2+92,0),(-w/2+56,20)],WH,0); wave_(40,0,w-240,34*(1-dead),t,'#2a6a4a',24,8)
exec(_c("@scene('hook')","@scene('two')"))
SC('del','room|room|stage',[act(440,'happy|angry|smug','ptR|ptR|open',s=1.18)],[(0,.5,T_('رسالة صوتية',1230,170,140)),(1,.25,Xx(1230,440,200,40)),(1,.35,T_('حذف!',1230,170,170,FR)),(2,.2,T_('معك أيضاً؟',1230,430,190,LA))],pre=lambda t,q,D,i:i<2 and (phonep(1230,600,3.0,0,'#e8f0ff'),vmsg(1230,440,pl(t,.4) if i==0 else 1-eo(PC(t,q(1,.45),q(1,.6))),t,300),i==1 and t>q(1,.6) and (R(1100,560,260,110,'#c8f7a8',7,24),TX('مرحباً، أنا...',1230,615,40,K))) and None)
def _plan(t,q,D,i):
    if i==1: skull(1230,540,1.25,t); [L(ell(1230,540,280+34*((j+t*2)%3),280+34*((j+t*2)%3),n=18),9,'#ffb21c',a=1-((j+t*2)%3)/3,sm=True) for j in range(3)]
    if i==2: [Fg(t,x,'happy','idle',who=crowd(w),s=1.0,look=-.6) for x,w in((1100,4),(1380,1),(1660,3))]; arcs(620,480,t,'#ffe08a')
    if i==3: [(lambda kk:kk>.02 and (R(880+230*j-100*kk,560-140*kk,200*kk,280*kk,NC[j],9,24,sh=(-10,-8)),TX('١٢٣٤'[j],880+230*j,560,160*kk+1,WH,st=10,sc=K)))(pl(t,q(3,.2)+.14*j)) for j in range(4)]
SC('plan','river|stage|ny|stage',[act(440,'happy|think|joy|joy','open|think|ptR|ptR',s=1.18)],[(0,.25,T_('لست وحدك!',1200,300,170,FG)),(0,.65,T_('صوتك جيد!',1200,560,170,LA)),(1,.4,T_('لماذا غريب؟',1230,130,140)),(2,.3,T_('ماذا يسمعون؟',1100,170,150)),(3,.3,T_('أربع خطوات',1230,250,160,FG))],pre=_plan)
def gram(x,y,s,t):
    with T(x,y,0,s): R(-130,-60,260,120,'#8a5530',9,12,sh=(-12,-10)); EL(0,-76,110,26,'#2a2f4a',8); EL(0,-80,24,7,'#e0483c',4); L(Q_((70,-84),(120,-150),(90,-190)),16,K,sm=True); P([(70,-180),(110,-200),(230,-330),(120,-400),(-10,-390),(-20,-290)],lin(-20,-400,230,-180,'#ffe08a','#d98a1c'),9,sm=True); notes_(t,160,-420)
def notes_(t,x,y): [note_(x+30*((t*.8+j/3)%1)*4,y-90*((t*.8+j/3)%1),1.1,CO[(j*3)%8],0,1-((t*.8+j/3)%1)) for j in range(3)]
OLD=dict(FO('#d8b48a','curly','#8a6a4a'),top='#7a5a48')
SC('old','stage|study|study',[act(440,'think|wide|shock','think|idle|head',who=OLD,s=1.18)],[(0,.1,lambda t,a,b:(year_(1230,540,2.0,'١٥٠',pl(t,a,b),'قبل'),TX('سنة',1230,740,100,'#2a1f3d',k=pl(t,a,b)))),(1,.5,T_('أول تسجيل!',1000,170,150)),(2,.45,Sp('هذا أنا؟!',470,190,120,WH,(0,1)))],pre=lambda t,q,D,i:i>0 and gram(1230,860,1.35,t) and None)
SC('name','stage|split',[lambda t,q,i:i==0 and Fg(t,960,'wide','open',s=1.2),lambda t,q,i:i==1 and (Fg(t,480,'wide','idle',s=1.2,look=.7),Fg(t,1440,'smile','idle',s=1.2,look=-.7,to='wave',k=on(t,q(1,.5),.25)))],[(0,.5,T_('مواجهة الصوت',960,160,170,LA)),(1,.4,Sp('مرحباً، أنا أنت!',1440,200,92,'#e4ffb0',(0,1)))])
def cords(x,y,s,t,on_=1):
    with T(x,y,0,s): P([(-60,-380),(60,-380),(80,-120),(190,-40),(210,320),(-210,320),(-190,-40),(-80,-120)],'#ffd9c0',11,sh=(-14,-12)); R(-44,-330,88,420,'#ff9aa8',8,30); d=16*abs(math.sin(t*30)) if on_ else 20; [L([(sd*44,-130),(sd*(4+d),-90),(sd*44,-50)],16,'#c8385a',sm=True) for sd in(-1,1)]; [L([(-16+16*j,60-((t*240+j*60)%300)),(-16+16*j,20-((t*240+j*60)%300))],8,'#8fe0ff',a=.9) for j in range(3)]; EL(-90,200,70,90,'#ff9aa8',8); EL(90,200,70,90,'#ff9aa8',8)
SC('how','stage',[act(440,'happy|wide|joy','open|ptR|idle',s=1.18)],[(0,.3,T_('كيف يخرج؟',1230,430,170)),(1,.15,C_('هواء',1610,800,100,'#2f9ad8')),(1,.5,C_('أحبال صوتية',1590,440,84,'#c8385a')),(2,.5,T_('مثل الأوتار!',1230,160,150,LA))],pre=lambda t,q,D,i:(i==1 and cords(1200,560,1.05,t),i==2 and (guitar(1230,640+4*math.sin(t*60),1.9,.15),[L(ell(1230,640,300+60*((j+t*2)%3),240+50*((j+t*2)%3),n=18),9,'#ffe08a',a=1-((j+t*2)%3)/3,sm=True) for j in range(3)])) and None)
SC('touch','stage',[lambda t,q,i:Fg(t,620,('happy','joy')[int(t*6)%2] if i==0 else 'wide',look=.3,s=1.35,la=(9,7),ra=(60,-150),hk=('fist','open'))],[(0,.1,T_('جرّب الآن!',1280,190,150,LA)),(0,.65,Sp('آآآه...',1050,420,170,WH,(-1,.4))),(1,.1,T_('يهتز!',1280,200,190,FR))],pre=lambda t,q,D,i:[L(ell(620+2*math.sin(t*50),600,90+50*((j+t*2.5)%3),60+40*((j+t*2.5)%3),n=16),8,'#ffb21c',a=(1-((j+t*2.5)%3)/3)*(t>q(0,.6)),sm=True) for j in range(3)] and None)
exec(_c("@scene('two')","@scene('deep')"))
SC('air','stage|ny',[talk(480,1.3,.8,only=(0,)),lambda t,q,i:i==1 and (Fg(t,420,('joy','happy')[int(t*6)%2],'idle',s=1.15,look=.7),[Fg(t,x,'smile','idle',who=crowd(w),s=1.08,look=-.6) for x,w in((1060,4),(1360,1),(1660,3))])],[(0,.05,C_('١. الهواء',1300,200,130,NC[0])),(0,.6,T_('ثم أذنك',1250,760,140)),(1,.3,T_('الكل يسمعه',1100,180,150))],pre=lambda t,q,D,i:(arcs(640 if i==0 else 560,500,t,'#8fd0ff'),i==0 and t>q(0,.55) and L(Q_((1000,420),(760,150),(540,420),14),12,'#8fd0ff',sm=True,a=.9)) and None)
SC('bone','stage|ny',[act(360,'wide|smug','open|idle',s=1.05)],[(0,.05,C_('٢. سرّي!',380,200,130,NC[3])),(0,.55,T_('داخل رأسك',1230,130,140,LA)),(1,.3,T_('أنت فقط!',1230,140,160,FR))],pre=lambda t,q,D,i:(skull(1230,580,1.4,t),[L(ell(1230,620,90+70*((j+t*2)%3),90+70*((j+t*2)%3),n=18),10,'#ffb21c',a=1-((j+t*2)%3)/3,sm=True) for j in range(3)]) and None)
exec(_c("@scene('deep')","@scene('them')"))
def bowl(x,y,s,t,salt=1):
    with T(x,y,0,s): EL(0,-60,150,44,'#ff9a5c',9); P([(-150,-60),(150,-60),(96,50),(-96,50)],lin(0,-60,0,50,WH,'#c4cbe8'),9,sh=(-12,-10)); EL(0,-60,126,30,'#ffb25a',0); warm(0,-110,60,t,WH,3,90)
def shaker(x,y,s,rot=0):
    with T(x,y,rot,s): R(-44,-70,88,130,WH,8,16,sh=(-8,-6)); R(-36,-104,72,40,'#aab4d0',8,10); TX('ملح',0,0,44,K)
SC('soup','hall',[act(440,'joy|wide|think','open|head|idle',s=1.18)],[(0,.6,C_('مع الملح',1230,250,120,NC[1])),(1,.55,T_('بدون ملح!',1230,230,160,FR)),(2,.1,C_('ليس سيئاً',1230,200,120,NC[1])),(2,.55,C_('لم تتعود عليه',1230,390,110,NC[3]))],pre=lambda t,q,D,i:(R(900,800,680,40,'#c98552',9,8),R(940,840,40,110,'#8a5530',7,4),R(1500,840,40,110,'#8a5530',7,4),bowl(1200,750,1.3,t),i==0 and (shaker(1380,500+16*math.sin(t*12),1.2,2.5),[EL(1330+14*math.sin(j*3),580+((t*240+j*30)%110),5,5,WH,2) for j in range(5)]),i==1 and (shaker(1480,500,1.2),X_(t,1480,500,110,q(1,.5)))) and None)
EA=((120,120),(120,120))
SC('ears','stage',[lambda t,q,i:Fg(t,620,'think' if i==0 else ('joy','happy')[int(t*6)%2] if i==1 else 'wide',look=0 if i else .5,s=1.35,la=(9,7) if i==0 else (106,88),ra=(9,7) if i==0 else (106,88),hk=('fist','fist'))],[(0,.3,T_('الصوت السري',1300,420,150)),(1,.05,T_('أغلق أذنيك!',1300,200,140,FR)),(1,.65,Sp('مرحباً!',1150,460,150,WH,(-1,.3))),(2,.1,T_('عميق!',1300,200,190,LA))],pre=lambda t,q,D,i:i==2 and (EL(1300,620,260,70,'#8a93b0',11),EL(1300,620,210,50,'#14102e',8),P([(1040,620),(1560,620),(1530,860),(1070,860)],'#6a7490',10),EL(1300,620,260,70,'#8a93b0',11),EL(1300,620,210,50,'#14102e',8),wave_(1300,480,360,50,t*.5,'#ffe08a',22,11)) and None)
SC('cup','stage|study',[act(440,'think|happy','think|ptR',s=1.18)],[(0,.4,T_('كما يسمعك الناس؟',1230,420,130)),(1,.3,T_('قريب من الحقيقة',1230,140,130,FG))],pre=lambda t,q,D,i:i==1 and (phone_rec(1230,580,1.35,t),arcs(1420,580,t,'#ff4a6a')) and None)
exec(_c("@scene('them')","@scene('study')"))
def globe(x,y,r): EL(x,y,r,r,rad(x-60,y-60,r*1.3,'#8fe0ff','#3a8af0','#1f4fb0'),11,sh=(-14,-12)); [P([(x+a*r+w*r*math.cos(z),y+b*r+h*r*math.sin(z)) for z in np.linspace(0,5.9,9)],'#6ad07a',5,sm=True) for a,b,w,h in((-.4,-.3,.35,.24),(.3,.18,.37,.28),(.26,-.56,.22,.13))]
SC('fun','stage|split',[lambda t,q,i:i==0 and Fg(t,1230,'worry','head',s=.84,y=505),lambda t,q,i:i==1 and [Fg(t,x,'joy','idle',who=crowd(w),s=1.0,look=0) for x,w in((240,4),(480,1),(720,3),(1200,6),(1440,2),(1680,5))]],[(0,.1,T_('الوحيد في العالم!',560,200,120,FR)),(0,.7,Sp('صوتي غريب!',1560,170,96,WH,(-1,.2))),(1,.2,T_('نعرفه من أول يوم!',960,190,130,FG))],pre=lambda t,q,D,i:i==0 and globe(1230,800,300) and None)
SC('duo','street|street|split',[lambda t,q,i:Fg(t,480,'joy' if i<2 else ('worry' if t>q(2,.55) else 'happy'),'idle' if i<1 else 'holdR' if i==1 else 'ptR',look=.7,s=1.15),lambda t,q,i:Fg(t,1440,'joy' if i<2 else ('worry' if t>q(2,.55) else 'happy'),'idle' if i<2 else 'ptL',look=-.7,s=1.15,who=crowd(1))],[(0,.3,T_('لعبة!',960,180,190,LA)),(2,.25,Sp('صوتك عادي!',480,210,100,'#e4ffb0',(0,1)),) if False else (2,.2,C_('أنت: عادي',960,300,110,NC[1])),(2,.6,C_('أنا: غريب!',960,500,120,'#d8263c'))],pre=lambda t,q,D,i:i==1 and (phone_rec(960,560,1.0,t),arcs(600,480,t,'#8fd0ff'),arcs(1320,480,t,'#8fd0ff',-1)) and None)
SC('but','stage',[act(480,'sad','think',s=1.2)],[(0,.25,C_('مختلف',1230,300,140,NC[0])),(0,.6,T_('لماذا نكرهه؟',1230,580,170,FR))])
SC('hab','stage',[act(360,'happy|think','ptR|idle',s=1.08)],[(0,.05,C_('١',1720,170,140,NC[0])),(0,.5,T_('يحب المألوف',1150,170,150)),(1,.15,lambda t,a,b:meter(1000,800,520,eio(PC(t,a,a+1.)),'#35a06a','القديم',80)),(1,.3,C_('ملايين',1000,210,96,NC[1])),(1,.65,lambda t,a,b:meter(1400,800,520,.06*PC(t,a,a+.4),'#ff4a6a','الجديد',80)),(1,.75,C_('قليلة',1400,210,96,'#d8263c'))],pre=lambda t,q,D,i:i==0 and brainguy(1200,935,1.35,t,'joy',-.3,la=(70,60),ra=(70,60)) and None)
def pic(x,y,s,flip,k=1,t=0):
    if k<.02: return
    with T(x,y,0,s*k): R(-150,-180,300,360,WH,9,10,sh=(-12,-10)); rect(-126,-156,252,250,lin(0,-156,0,94,'#8fd0ff','#ffe6c0')); bust(0,90,1.15,FO(WH,'flat','#5a3a7a') if False else HERO,t,'smile'); EL(-50 if flip else 50,-20,9,9,'#8a4a3a',0); TX('مرآة' if flip else 'الناس',0,138,48,K)
SC('mirror','room|lab|lab|split',[lambda t,q,i:i in(0,) and Fg(t,500,'wide','open',look=.6,s=1.18),lambda t,q,i:i in(1,2) and fig(t,RES,x=360,y=940,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')),lambda t,q,i:i==3 and (Fg(t,270,'joy','ptR',s=1.05),t>q(3,.5) and Fg(t,1650,'joy','ptL',who=crowd(4),s=1.05,look=-.6))],[(0,.3,T_('ووجهك أيضاً!',960,160,150)),(1,.4,T_('صورتان',1150,150,150)),(3,.1,Hh(740,250,1.1)),(3,.55,Hh(1210,250,1.1))],pre=lambda t,q,D,i:((i==0 and mirror(1300,520,380,560,lambda:bust(1300,760,1.9,HERO,t,'wide'))) if False else i==0 and pic(1300,560,1.5,True,pl(t,.5),t),i in(1,2) and (pic(920,560,1.25,True,pl(t,q(1,.4) if i==1 else -1)*(1.12 if i==2 and t<q(2,.5) else 1),t),pic(1420,560,1.25,False,pl(t,q(1,.6) if i==1 else -1)*(1.12 if i==2 and t>q(2,.5) else 1),t)),i==3 and (pic(740,560,1.15,True,1,t),pic(1210,560,1.15,False,1,t))) and None)
SC('info','stage|stage',[act(440,'wide|worry','idle|head',s=1.18)],[(0,.05,C_('٢',1720,170,140,NC[1])),(0,.55,T_('يكشفك!',1200,170,170,FR)),(1,.05,C_('خائف',1000,300,120,'#7a4fd8')),(1,.35,C_('متعب',1450,300,120,'#5d6886')),(1,.65,T_('تسمع كل شيء!',1230,760,130))],pre=lambda t,q,D,i:(phone_rec(1200,600,1.2,t) if i==0 else wave_(1230,530,760,70,t*2,'#ff4a6a',50,11)) and None)
SC('crit','stage|split',[lambda t,q,i:i==0 and (Fg(t,560,'sad','idle',look=.5,s=1.15),Fg(t,1300,'angry','ptL',look=-.7,s=1.15)),lambda t,q,i:i==1 and (Fg(t,480,'smile','idle',who=crowd(4),s=1.15,look=0),Fg(t,1440,'angry','head',s=1.15,look=0))],[(0,.05,C_('٣',1720,170,140,NC[2])),(0,.45,T_('أقسى ناقد!',930,170,160,FR)),(1,.1,Sp('كلام جميل',480,230,110,'#e4ffb0',(0,1))),(1,.55,Sp('خطأ! خطأ!',1440,230,110,'#ffd0c8',(0,1)))])
SC('quiz','ny',[act(480,'think|smug','ptR|hips',s=1.18)],[(0,.55,T_('أين صوتك؟',1230,190,160)),(1,.1,T_('سهل؟',1230,190,170,FG)),(1,.6,T_('انتظر!',1230,780,160,FR))],pre=lambda t,q,D,i:[(R(880+250*j-105,400,210,220,'#2a1f5c',9,20,sh=(-10,-8)),wave_(880+250*j,510,160,46,t*(1+.2*j),CO[(j*3)%8],18,8)) for j in range(4)] and None)
exec(_c("@scene('study')","@scene('rec')").replace("chip('هذا صوته!',960,215,64,'#ff5a7a',pl(t,s2+.35))","chip('صوته!',960,200,64,'#ff5a7a',pl(t,s2+.35))"))
SC('means','stage|split|stage',[act(480,'think|happy|wide','open|idle|ptR',s=1.18),lambda t,q,i:i==1 and t>q(1,.0) and None],[(0,.3,T_('فهمت؟',1200,430,210)),(1,.25,Sp('صوت جميل!',560,210,120,'#e4ffb0',(0,1))),(1,.5,Hh(1440,480,2.2)),(2,.1,C_('الصوت',1100,330,130,NC[1])),(2,.15,Vv(1420,330,1.2)),(2,.6,T_('كلمة: أنا!',1230,620,190,FR))])
def finger(x,y,s,t,k=1):
    with T(x,y,0,s): R(-110,-190,220,380,'#ffe0c8',10,100,sh=(-14,-12)); [L(ell(0,-50,22+24*j,30+28*j,a0=2.6,a1=2.6+4.6*k,n=14),9,'#c86a4a',sm=True) for j in range(4)]
SC('print','stage',[act(440,'happy|wide|joy','ptR|open|hips',s=1.18)],[(0,.5,T_('بصمة!',1230,150,160)),(1,.05,C_('فمك',1100,300,120,NC[0])),(1,.25,C_('أنفك',1400,480,120,NC[1])),(1,.45,C_('رقبتك',1100,660,120,NC[2])),(2,.4,T_('لا يتكرر!',1230,300,180,LA))],pre=lambda t,q,D,i:(i==0 and finger(1230,560,1.5,t,PC(t,.4,q(0,.9))),i==2 and wave_(1230,600,800,90,t,'#ffcf3f',50,13)) and None)
MOM=dict(crowd(5),top='#d8468a')
SC('baby','stage|room',[lambda t,q,i:Fg(t,480,'joy' if i==0 else ('joy','happy')[int(t*6)%2],'up' if i==0 else 'open',s=1.18,who=None if i==0 else MOM,look=.6)],[(0,.4,T_('أقوى!',1230,420,220,FG)),(1,.4,Sp('حبيبي!',560,210,110,'#ffe0ea',(0,1))),(1,.65,T_('يعرفها!',1300,150,140,FG))],pre=lambda t,q,D,i:i==1 and (baby(1300,930,1.25,t),arcs(640,500,t,'#ffb0d0'),t>q(1,.6) and heartp(1620,400+12*math.sin(t*4),.9)) and None)
GR=dict(crowd(1))
SC('mom','hall|split|split|ny',[lambda t,q,i:i==0 and [Fg(t,x,'worry','head' if j==1 else 'idle',who=crowd(w),s=1.1) for j,(x,w) in enumerate(((480,1),(960,5),(1440,6)))],lambda t,q,i:i in(1,2) and Fg(t,480,'worry' if i==1 and t<q(1,.6) else 'joy','phone',who=GR,s=1.15,look=0),lambda t,q,i:i==2 and Fg(t,1440,'worry','holdR',who=crowd(6),s=1.15,look=0),lambda t,q,i:i==3 and Fg(t,960,'joy','phone',s=1.2)],[(0,.4,T_('اختبار صعب!',960,160,150,FR)),(1,.3,C_('صوت الأم',480,230,110,NC[2]),2),(1,.65,Hh(800,420,1.1),2),(2,.1,C_('رسالة مكتوبة',1440,230,100,'#5d6886')),(3,.3,T_('صوت من تحب',960,170,160,LA))],pre=lambda t,q,D,i:i==2 and phonep(1610,620,.8) and None)
SC('hello','split|split|stage',[lambda t,q,i:i<2 and (Fg(t,480,'sad','phone',s=1.15),Fg(t,1440,'smile' if i==0 else 'worry','phone',who=MOM,s=1.15,look=-.4)),lambda t,q,i:i==2 and Fg(t,960,'joy','hips',s=1.25)],[(0,.7,Sp('ألو...',480,220,140,WH,(0,1))),(1,.2,Sp('ماذا حدث؟!',1440,220,120,'#ffe0ea',(0,1))),(2,.2,T_('كلمة واحدة!',960,160,170,FG))])
SC('now','stage',[act(440,'joy','ptR',s=1.18)],[(0,.5,T_('أربع خطوات!',1230,230,160,FG))],pre=lambda t,q,D,i:[(lambda kk:kk>.02 and (R(880+230*j-100*kk,560-140*kk,200*kk,280*kk,NC[j],9,24,sh=(-10,-8)),TX('١٢٣٤'[j],880+230*j,560,160*kk+1,WH,st=10,sc=K)))(pl(t,q(0,.5)+.14*j)) for j in range(4)] and None)
exec(_c("@scene('rec')","@scene('friend')").replace("@scene('rec')","").replace("def rec(","def rec0("))
@scene('rec')
def rec(t,q,D):
    i=idx(t,q)
    if i==0: return rec0(t,q,q(1)-.1)
    env('study' if i==1 else 'stage',t,D); Fg(t,480,('joy','happy')[int(t*6)%2] if i==1 else 'joy','read' if i==1 and t>q(1,.45) else 'idle' if i==1 else 'up',look=.5,s=1.18)
    if i==1: phone_rec(1300,540,1.3,t); t>q(1,.45) and book(480,700,0,'#e08a1c',1.1)
    else: wave_(1230,620,760,lp(130,50,eio(PC(t,q(2),q(2,.8)))),t*lp(2.5,.8,PC(t,q(2),q(2,.8))),mix('#ff4a6a','#6aff9a',PC(t,q(2),q(2,.8))),46,13)
    return lambda:(chip('يومك',900,300,100,NC[0],pl(t,q(1,.05),q(2)-.1)),chip('صفحة كتاب',860,460,90,NC[1],pl(t,q(1,.45),q(2)-.1)),chip('بعد أسبوعين',1230,230,120,NC[4],pl(t,q(2,.1))),ti('عادي!',1230,420,180,pl(t,q(2,.65)),FG))
exec(_c("@scene('friend')","@END(").replace("@scene('friend')","").replace("def friend(","def friend0("))
@scene('friend')
def friend(t,q,D):
    if t<q(1)-.1: return friend0(t,q,q(1)-.1)
    env('street',t,D); Fg(t,520,'happy',look=.7,s=1.15); Fg(t,1400,'sad' if t<q(1,.5) else 'joy',who=crowd(3),look=-.6,s=1.15); return lambda:(speech('صوتك فظيع!',560,210,110,'#ffd0c8',pl(t,q(1,.25)),(0,1)),X_(t,560,210,130,q(1,.5),28))
SC('slow','stage|stage|ny',[lambda t,q,i:Fg(t,480,pk('smile|scared|joy',i) if not(i==2 and t<q(2,.5)) else 'det',pk('idle|head|up',i) if not(i==2 and t<q(2,.5)) else 'hips',look=.5,s=1.18)],[(0,.05,num(2),2),(0,.4,T_('أبطأ',1150,250,210)),(1,.1,C_('خوف',1000,250,110,'#7a4fd8')),(1,.35,C_('سرعة',1260,250,110,'#d8263c')),(1,.65,T_('أعلى!',1150,780,150,FR)),(2,.05,C_('نفس واحد',1150,250,130,'#2f9ad8')),(2,.55,T_('يغير كل شيء!',1150,780,130,FG))],pre=lambda t,q,D,i:wave_(1150,540,700,(60,110,60)[i],t*(.6,4.,.6)[i],('#8fe0ff','#ff4a3c','#6aff9a')[i],46,12) and None)
SC('smile','stage|split',[lambda t,q,i:Fg(t,480,('joy','happy')[int(t*6)%2],'idle' if i==0 else 'phone',look=.5,s=1.2),lambda t,q,i:i==1 and Fg(t,1440,'smile' if t<q(1,.5) else 'joy','phone',who=crowd(3),look=-.5,s=1.2)],[(0,.05,num(3)),(0,.4,T_('ابتسم!',1200,430,220,LA)),(1,.2,C_('يسمعونها!',1440,230,120,NC[1]))])
def glass(x,y,s):
    with T(x,y,0,s): P([(-120,-170),(120,-170),(90,170),(-90,170)],'#e8f6ff',10,sh=(-12,-8)); P([(-108,-70),(108,-70),(84,158),(-84,158)],'#6ac8ff',0)
SC('water','study|lab',[act(480,'happy|worry','ptR|cover',s=1.18),lambda t,q,i:i==1 and fig(t,RES,x=1380,y=940,s=1.18,mood='smile',look=-.7,coat=True,la=(70,60),hk=('open','fist'))],[(0,.35,C_('ماء',1050,260,120,'#2f9ad8')),(0,.65,Xx(1480,560,150)),(0,.6,C_('صراخ',1480,260,120,'#d8263c')),(1,.1,C_('٣ أسابيع؟',960,210,110,'#d8263c')),(1,.7,T_('إلى الطبيب',960,420,110,FG))],pre=lambda t,q,D,i:i==0 and (glass(1050,580,1.1),t>q(0,.6) and (bust(1480,660,1.2,crowd(7),t,'angry'))) and None)
SC('star','theatre|theatre',[lambda t,q,i:Fg(t,960,'worry' if i==0 else 'joy','cover' if i==0 and t>q(0,.5) else 'open' if i==0 else 'up',s=1.25,look=0,who=crowd(2))],[(0,.5,T_('هذا صوتي؟!',960,160,150,FR)),(1,.2,lambda t,a,b:chip('× '+ar(int(300*PC(t,a,a+1.5))),1480,400,140,NC[1],pl(t,a,b))),(1,.65,T_('تعوّدوا!',960,160,170,FG))],pre=lambda t,q,D,i:(L([(1160,940),(1160,560)],14,'#aab8d8'),EL(1140,540,30,38,'#3a3f5a',7)) and None)
def _recap(t,q,D,i):
    if i==0: [(chip(w,1230,250+170*j,105,NC[j],pl(t,q(0,f))),V_(t,830,250+170*j,.9,q(0,f)+.3)) for j,(w,f) in enumerate((('سجّل',.12),('اسمع كصديق',.3),('أبطئ',.55),('ابتسم',.78)))]
    else: phonep(1230,600,3.0,0,'#e8f0ff'); vmsg(1230,lp(700,440,eo(PC(t,q(1,.4),q(1,.55)))),pl(t,q(1,.2)),t,300); V_(t,1400,300,1.3,q(1,.8))
SC('recap','stage|room',[act(440,'joy|joy','ptR|ptR',s=1.18)],[(0,0,T_('تذكّر',440,190,130)),(1,.45,T_('أرسلها!',1230,150,160,FG))],pre=_recap)
exec(_s[_s.index("@END("):])
