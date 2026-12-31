from kit import *
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.55); env('room',t,D,light=(960,560,760,'#8a7a6a',.95),shake=h if t>s2 else None)
    if t<s2: Fg(t,680,'joy','phone',look=.5,s=1.2); ph_(680,940,1.2); return lambda:(speech('خمس دقائق فقط!',700,230,100,WH,pl(t,.2),(0,1)),clockf(1350,440,190,8,0,1))
    d=1 if math.cos((t-s2)*3)>0 else -1; x=700+200*math.sin((t-s2)*3); Fg(t,x,'scared',look=.7*d,s=1.2,**gait(200*math.sin((t-s2)*3),d,1.2)); return lambda:(clockf(1350,440,190,8.5,30*eio(PC(t,s2,s2+.7)),1),ti('أين حذائي؟!',760,170,160,pl(t,h),FR))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; env('street' if t>=s2 else 'stage',t,D)
    if t<s2: brainguy(480,935,1.25,t,'joy',.6,la=(35,30),ra=(35,30)); cloudp([(1050,470,170),(1250,360,190),(1480,370,180),(1630,480,160),(1430,590,180),(1200,590,180)]); [EL(800+60*i,640-50*i,18+7*i,16+6*i,WH,6) for i in range(3)]; carp(1330,600,.75,t,1,HERO,'joy',c='#35c46a'); return lambda:ti('طريق فارغ!',1330,265,84,pl(t,q(0,.5)),FG)
    for i in range(4): carp(260+500*i,960,.8,t,.1,crowd((4,1,3,6)[i]),'angry',c=CO[(i*3)%8])
    r=q(1,.8); t>r and [L([(x,((t*900+x*7)%1000)),(x-14,((t*900+x*7)%1000)+50)],6,'#9ad0ff',a=.8) for x in range(60,1900,90)]
    return lambda:[chip(w,x,y,100,c,pl(t,q(1,f))) for w,x,y,c,f in(('زحام',420,300,'#d8443c',.3),('مفاتيح؟',960,220,'#e08a1c',.55),('مطر',1500,300,'#2f7fe0',.82))]
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; a=q(1,.2); b=q(1,.72)
    if t<s2: env('lab',t,D); fig(t,RES,x=420,y=940,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); [Fg(t,x,'happy','read',who=crowd(w),s=1.0,look=-.4) for x,w in((1000,4),(1330,1),(1660,3))]; [book(x,770,0,CO[(i*3)%8],1.3) for i,x in enumerate((1000,1330,1660))]; return lambda:speech('متى تنتهون؟',470,220,96,WH,pl(t,q(0,.4)),(0,1))
    env('lab',t,D,shake=b); u1=eo(PC(t,a,a+.6)); u2=eo(PC(t,b,b+.7)); R(480,240,1300,150,'#1a1430',9,30); R(480,470,1300,150,'#1a1430',9,30); u1>.02 and R(496,256,620*u1,118,'#35c46a',0,20); u2>.02 and R(496,486,1140*u2,118,'#ff5a4a',0,20); Fg(t,960,'happy' if t<b else 'shock','idle',who=crowd(4),s=.75,y=1000-20) if False else None; return lambda:(TX('توقعوا',300,315,100,WH,k=pl(t,a),st=10,sc=K),TX('احتاجوا',300,545,100,WH,k=pl(t,b),st=10,sc=K),TX('شهر',800,315,90,WH,k=pl(t,a+.3),st=8,sc=K),TX('شهران تقريباً',1060,545,90,WH,k=pl(t,b+.4),st=8,sc=K),ti('مفاجأة!',960,780,170,pl(t,b+.3),FR))
@scene('last')
def last(t,q,D):
    h=q(0,.4); env('study',t,D); Fg(t,560,'think','think',look=.7,s=1.18); return lambda:(rule(t,1),polaroid(1250,480,2.2,.05,lambda:(clockf(-6,-14,64,8,40,1)),pl(t,h)),chip('المرة الماضية',1250,830,90,'#7a4fd8',pl(t,h+.3)))
@scene('add')
def add(t,q,D):
    h=q(0,.5); env('stage',t,D); Fg(t,420,'happy' if t<h else 'joy','ptR',look=.7,s=1.18); k=eo(PC(t,h,h+.6)); R(700,430,1020,170,'#1a1430',10,36,sh=(-12,-10)); R(720,450,560,130,'#2f7fe0',0,24); k>.03 and R(1290,450,410*k,130,'#ffb21c',0,24); return lambda:(rule(t,2),TX('وقتك',1000,512,96,WH),TX('+ زيادة',1495,512,92,K,k=pl(t,h+.3)),ti('للمفاجآت!',1290,740,140,pl(t,h+.4)))
@scene('cut')
def cut(t,q,D):
    h=q(0,.4); env('stage',t,D,floor=('#4a8a5a','#1f4a3a'),shake=h); g_=70*eo(PC(t,h,h+.5)); [ (P(rr(560+200*i+(i-1.5)*g_,400,200,230,14),CO[(i*3+1)%8] if t>h else '#e08a1c',9),TX('١٢٣٤'[i],660+200*i+(i-1.5)*g_,515,130,WH,k=pl(t,h+.15*i),st=9,sc=K)) for i in range(4)]; t<h and TX('عمل كبير',960,515,140,WH,st=10,sc=K); return lambda:(rule(t,3),[V_(t,660+200*i+(i-1.5)*70,740,.9,h+.5+.22*i) for i in range(4)])
@END('كم دقيقة تتأخر؟','نصف ساعة... فقط!')
def end(t,q,D):
    h=q(0,.5); env('river',t,3,glow=(1680,140,300,'#4a4010',.8)); Fg(t,960,'worry' if t<h else 'joy','idle',s=1.25,to='open',k=on(t,h,.25)); return lambda:(chip('مهمل',500,330,120,'#a0203a',pl(t,.3)),X_(t,500,330,110,q(0,.3)),ti('متفائل!',1430,330,170,pl(t,h),FG))
def TH(t):
    clockf(1420,640,360,8,38); fig(t,x=540,y=1310,s=1.95,mood='scared',look=.8,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); big('خمس دقائق فقط!',820,145,215)
THC=('#ffe8d0','#ff8a4a','#b02a4a','#26082a')
