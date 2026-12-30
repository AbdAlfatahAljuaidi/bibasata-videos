from kit import *
def _c(w,t,m):
    with clip([(-226,-226),(226,-226),(226,226),(-226,226)]): bust(0,235,1.35,w,t,m)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; a=q(0,.25); b=q(0,.62)
    if t<s2: env('room',t,D,shake=b+.35); ev('paper',a); chat(1300,560,1.1,[('كيف حالك؟',1,a-.2),('نلتقي غداً؟',1,a+.25)],t); Fg(t,560,'happy' if t<b else 'worry','phone',look=.7,s=1.18); ph_(560,940,1.18); return lambda:([L([(1150+24*i,690),(1162+24*i,704),(1184+24*i,672)],9,'#2f7fe0') for i in(0,1)] if t>b else None,chip('شوهدت',1300,790,84,'#2f7fe0',pl(t,b)),ti('ولم يرد!',560,250,160,pl(t,q(0,.8)),FR))
    env('theatre',t-s2,2,light=(960,460,700,'#a0a0b0',.95)); R(480,170,960,520,'#e8ecf8',12,10,sh=(-12,-10)); TX('فيلم الرعب',960,330,130,'#a0143c'); TX('بطولة: دماغك',960,520,90,'#3a3f6a'); [soft(960,900,700,60)]; brainguy(960,1010,.8,t,'smug',0,la=(110,30),ra=(110,30)); return
@scene('film')
def film(t,q,D):
    s2=q(1)-.1; h=(q(0,.1),q(0,.55),q(1,.1)); env('stage',t,D,shake=h[2],floor=('#a83a4a','#5a1a3a'),amb='#605a88'); Fg(t,960,'worry' if t<h[1] else 'scared','idle' if t<h[1] else 'head',look=math.sin(t*5)*.8,s=1.15)
    k=pl(t,h[0]); 
    if k>.01:
        with T(370,560,-.05,k): R(-230,-230,460,460,'#5a1f2a',9,24,sh=(-14,-10)); _c(FO('#ff5a4a','cap','#4a2a2a'),t,'angry')
    k=pl(t,h[1])
    if k>.01:
        with T(1550,560,.05,k): R(-230,-230,460,460,'#3a2a5a',9,24,sh=(-14,-10)); _c(HERO,t,'dead')
    return lambda:(ti('غاضب؟',370,220,130,pl(t,h[0]+.2),FR),ti('أخطأت؟',1550,220,130,pl(t,h[1]+.2),FR),ti('النهاية!!',960,170,200,pl(t,h[2]),FR),heartp(960,330,.01))
@scene('truth')
def truth(t,q,D):
    h=q(0,.3); env('study',t,D,shake=None); Fg(t,1000,'joy',who=FR1,s=1.2,la=(28,-70),ra=(28,-70),y=960,look=0); R(700,740,620,40,'#c98552',8,8); [L([(x,780),(x,960)],14) for x in(740,1280)]; 
    with T(1000,660,0,1.6): food_()
    phonep(1620,330,.9,.1,'#5a6090'); R(1520,440,220,24,'#8d5a3b',6,6); [note_(500+90*i,430-60*((t*.6+i*.4)%1),1.2,CO[(i*3)%8],.1) for i in range(2)]; ev('gasp',h) if False else None; return lambda:(ti('الحقيقة:',960,140,170,pl(t,.15,h)),ti('يأكل فقط!',1000,150,190,pl(t,h),FG),speech('صامت',1620,150,70,WH,pl(t,q(0,.75)),(0,1)))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; env('stage',t,D); f=0 if t<s2 else eio(PC(t,q(1,.1),q(1,.75))); brainguy(470,935,1.3,t,'worry' if t<s2 else 'scared',.7,la=(35,30),ra=(88,4)); 
    R(840,250,880,560,'#fffdf4',11,20,sh=(-16,-14)); L([(860,790),(1700,790)],1); 
    if f>0:
        with clip([(850,260),(850+860*f,260),(850+860*f,800),(850,800)]): rect(840,250,880,560,'#3a0f2a'); [P([(900+190*i,800),(960+190*i,500-60*(i%2)),(1030+190*i,800)],'#6a1f3a',6) for i in range(4)]; EL(930,380,50,50,'#ff6a4a',6); [EL(x,560,20,26,'#ffcf3f',5) for x in(1240,1330)]; TX('غاضب مني!',1280,380,130,'#ff8a7a')
        f<1 and with_pencil(850+860*f,540)
    return lambda:(ti('فراغ',1280,530,200,pl(t,.5,s2+.2),('#e8ecf8','#97a2c0')),ti('أسوأ قصة!',1280,150,170,pl(t,q(1,.6)),FR))
def with_pencil(x,y):
    with T(x,y,.5,1.6): P([(0,0),(-14,-34),(-14,-200),(14,-200),(14,-34)],'#ff4a3c',7); P([(0,0),(-14,-34),(14,-34)],'#ffe6c0',5)
@scene('study')
def study_(t,q,D):
    a=q(0,.35); b=q(0,.66); env('lab',t,D,light=(960,560,900,'#5a5a5a',.8)); Fg(t,330,'worry' if t<a else 'scared','cover' if t>a else 'idle',who=crowd(4),look=.5,s=1.05,x_=0) if False else Fg(t,330,'worry' if t<a else 'scared','idle',who=crowd(4),look=.5,s=1.05,to='head',k=on(t,a,.25)); Fg(t,1590,'neutral' if t<b else 'bored','idle',who=crowd(6),look=-.5,s=1.05)
    board(960,540,760,640,pl(t,.2),lambda:None); g1=eo(PC(t,a,a+.8)); g2=eo(PC(t,b,b+.8)); meter(780,790,440,.92*g1,'#ff4a3c','ربما',74); meter(1140,790,440,.5*g2,'#4db6ff','أكيد',74); return lambda:(chip('ربما يحدث',330,340,72,'#d8443c',pl(t,a)),chip('سيحدث حتماً',1590,340,72,'#2f7fe0',pl(t,b)),ti('مقياس التوتر',960,285,90,pl(t,.4)))
@scene('list')
def list_(t,q,D):
    env('desk',t,D); fig(t,x=420,y=1010,s=1.2,legs=False,shadow=False,mood='think' if t<D-.8 else 'happy',look=.7,ra=(34,-150)); desk(850); a=q(0,.3); page(1160,520,860,700,.02,pl(t,.15,snd='paper'),[('مشغول الآن',PC(t,a,a+.6)),('نائم',PC(t,a+.7,a+1.1)),('نسي أن يرد',PC(t,a+1.2,a+1.8))],'لماذا تأخر؟',92); return lambda:(rule(t,1),[V_(t,800,455+140*i,.7,a+.6+.6*i) for i in range(3)])
@scene('away')
def away(t,q,D):
    h=q(0,.52); env('river',t,D,glow=(1680,140,300,'#4a4010',.8)); g_=eio(PC(t,.4,h)); 
    if t<h: x=lp(600,820,g_); Fg(t,x,'det','holdR',look=.8,**gait(220*g_,1,1.12)); hp=handpos(x,940,1.12,35,60); phonep(hp[0],hp[1]-20,.55,.1,'#7ad0ff')
    else: phonep(1640,820,.7,.2,'#5a6090'); u=(t-h); Fg(t,700,'joy',s=1.12,y=940-jump(t,h,20),to='up',k=on(t,h+.2,.2)); ball(700+60*math.sin(t*3),470-abs(math.sin(t*4))*130,0,1.1,t)
    return lambda:(rule(t,2),chip('بعيد!',1640,640,84,'#5d6886',pl(t,h)),ti('وقتك لك!',800,130,160,pl(t,h+.4),FG))
@scene('call')
def call(t,q,D):
    h=q(0,.62); env('split',t,D,z=(1,1)); Fg(t,480,'think' if t<h else 'happy','phone',look=.6,s=1.18); ph_(480,940,1.18); k=on(t,h+.3,.2); Fg(t,1440,'smile' if k<.5 else 'joy','idle',who=FR1,look=-.6,s=1.18,to='phone',k=k); k>.6 and ph_(1440,940,1.18); t<h+.6 and bell(1440,250,1.0,.3*math.sin(t*26)*(h-.3<t<h+.5)); ev('note',h-.2); ev('note',h); ev('note',h+.2); return lambda:(rule(t,3),speech('آسف! كنت نائماً',1300,225,88,'#fff2c0',pl(t,h+.7),(.5,1)))
@END('كم دقيقة تنتظر؟','دقيقتان فقط!')
def end(t,q,D):
    h=q(0,.42); env('stage',t,3,glow=(960,560,420,'#3a2a10',.7)); chat(1280,560,1.0,[('نلتقي غداً؟',1,-1),('آسف، كنت مشغولاً',0,h+.5)],t); Fg(t,560,'worry' if t<h+.5 else 'joy','phone',look=.7,s=1.18); ph_(560,940,1.18); return lambda:(ti('الصمت ليس رسالة',960,-900,10,.01) if False else None,ti('مشغول فقط!',560,190,150,pl(t,h),FG))
def TH(t):
    chat(1400,600,1.35,[('أين أنت؟',1,-1),('لماذا لا ترد؟',1,-1),('؟؟؟',1,-1)],t,.06); fig(t,x=500,y=1300,s=1.95,mood='scared',look=.8,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); big('لماذا لم يرد؟!',560,150,190); chip('شوهدت ١٠:٤٢',1400,1000,90,'#2f7fe0')
THC=('#d0ffe8','#36b08a','#1a5a7a','#0c1f40')
