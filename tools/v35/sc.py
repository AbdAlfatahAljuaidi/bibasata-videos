from kit import *
GM=dict(crowd(5),skin='#ffd0b0',arm='#8a6ad0',top='#8a6ad0',leg='#5a4a9a',hc='#dfe4f2',glasses=True)
def smell(x,y,w,t,c='#ffe9a8',n=3,h=170): [L([(x+(i-(n-1)/2)*w+16*math.sin(j*.9+t*4+i),y-h*j/8) for j in range(9)],10,c,sm=True,a=.85) for i in range(n)]
def bread(x,y,s):
    with T(x,y,0,s): EL(0,0,120,62,'#e0a050',8,sh=(-10,-8)); [L([(-60+50*i,-34),(-36+50*i,18)],9,'#a8642c') for i in range(3)]
def pot(x,y,s,c='#d8443c'):
    with T(x,y,0,s): R(-130,-120,260,130,c,9,24,sh=(-10,-8)); R(-160,-90,40,26,c,7,8); R(120,-90,40,26,c,7,8); R(-140,-140,280,30,lite(c,.25),8,10)
def pens(x,y,s):
    with T(x,y,0,s): [ (R(-110+46*i,-150-14*(i%2),36,150,CO[(i*3)%8],6,4),P([(-110+46*i,-150-14*(i%2)),(-92+46*i,-190-14*(i%2)),(-74+46*i,-150-14*(i%2))],CO[(i*3)%8],6)) for i in range(5)]; R(-130,-70,260,120,'#ffcf3f',9,10,sh=(-10,-8))
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.4)
    if t<s2: a=q(0,.35); env('street',t,D); R(1150,700,460,36,'#a86a3c',8,6); R(1180,736,40,200,'#8a5530',8,4); R(1540,736,40,200,'#8a5530',8,4); bread(1300,650,1.0); bread(1470,660,.9); smell(1380,570,80,t); [EL(lp(1230,700,((t*.6+i/5)%1)),500-40*math.sin(((t*.6+i/5)%1)*3.1),14,14,'#ffe9a8',0,a=.8) for i in range(5) if t>a]; Fg(t,560,'smile' if t<a else 'wide','idle',look=.7,s=1.2); return lambda:chip('مخبز',1380,250,120,'#e08a1c',pl(t,.15))
    env('study',t-s2,3,light=(960,560,900,'#c09a5a',.95),shake=h); Fg(t,1300,'happy','idle',who=GM,look=-.6,s=1.12,to='open',k=on(t,h,.3)); Fg(t,760,'wide' if t<h else 'joy','idle',look=.6,s=1.18-.5*eo(PC(t,h,h+.35)),to='up',k=on(t,h+.3,.25)); t>h and (R(900,880-60,230,24,'#a86a3c',7,6),R(920,844,24,90,'#8a5530',6,3),R(1086,844,24,90,'#8a5530',6,3),bread(1015,785,.75)); return lambda:(ti('بيت جدتي!',960,180,170,pl(t,h),FG),ti('بوف!',760,420,120,pl(t,h,h+.6)))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; h=q(1,.5); env('stage',t,D); brainguy(1180,935,1.4,t,'happy' if t<h else 'joy',-.4,la=(35,30),ra=(35,30)); bread(330,720,1.2); smell(330,630,70,t,n=3,h=130)
    P_=[(480,600),(600,520),(720,520),(840,600),(940,640)]; L(P_,40,K,sm=True); L(P_,24,'#ffcf3f',sm=True); [EL(*P_[int(u*4)] if False else (lp(480,940,u),600-90*math.sin(math.pi*min(1,u*1.15))),17,17,WH,5) for u in [((t*1.2+i/4)%1) for i in range(4)]]
    return lambda:(chip('طريق قصير!',700,370,100,'#e08a1c',pl(t,q(0,.4))),heartp(1050,250,1.2*pl(t,h)+.01),polaroid(1350,240,1.0,.1,pal_,pl(t,h+.3)))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.5); b=q(0,.62); env('split' if t<s2 else 'lab',t,D,z=(1,1))
    if t<s2: Fg(t,300,'smile',who=crowd(4),look=.6,s=1.05); Fg(t,1240,'smile' if t<b else 'wide',who=crowd(1),look=.6,s=1.05); t>b and (pens(1640,800,1.15),smell(1640,560,70,t,'#fff4c8',3,150)); polaroid(680,600,2.0,.05,lambda:pens(0,40,.36),pl(t,q(0,.25))); return lambda:(chip('صورة',480,170,120,'#2f7fe0',pl(t,q(0,.25))),chip('رائحة',1440,170,120,'#e08a1c',pl(t,b)))
    Fg(t,360,'happy' if t<h else 'joy',who=crowd(1),look=.6,s=1.12); g1=.45*eo(PC(t,s2+.2,s2+.9)); g2=.88*eo(PC(t,h,h+.8)); board(1090,510,980,680,pl(t,s2+.05)); meter(870,800,460,g1,'#5ab0ff','صورة',90); meter(1310,800,460,g2,'#ffb02a','رائحة',90); return lambda:(ti('قوة المشاعر',1090,255,96,pl(t,s2+.25)),heartp(1090,560,1.3*pl(t,h+.5)+.01))
@scene('book')
def book_(t,q,D):
    h=q(0,.45); env('river',t,D,glow=(1680,140,300,'#4a4010',.8)); Fg(t,700,'happy' if t<h else 'joy','idle',look=.6,s=1.2,to='open',k=on(t,h,.3)); [ (L([(1250+130*i,930),(1250+130*i,760-40*(i%2))],12,'#2f8a4a'),[EL(1250+130*i+38*math.cos(a*1.26+.3),760-40*(i%2)+38*math.sin(a*1.26+.3),28,28,CO[(i*5)%8],6) for a in range(5)],EL(1250+130*i,760-40*(i%2),22,22,'#ffd84a',5)) for i in range(4)]; smell(1440,620,110,t); return lambda:(gtitle('١',200,170,220,pl(t,.25)),ti('أحبها!',700,200,150,pl(t,h),FG))
@scene('calm')
def calm(t,q,D):
    a=q(0,.2); h=q(0,.6); env('room',t,D,light=(960,560,820,'#a08a5a',.3+.65*on(t,h,.6))); Fg(t,600,'sad' if t<h else 'happy','idle',look=.5,s=1.2); b=1210; R(b-60,770,120,150,'#7ad0c0',9,18,sh=(-10,-8)); R(b-34,735,68,40,'#5a6a8a',7,6); smell(b,710,50,t,'#ffe0f0',3,150*on(t,a,.3)+1); return lambda:(gtitle('٢',1720,150,200,pl(t,.25)),polaroid(1500,430,1.6,.08,sea_,pl(t,h)))
@scene('make')
def make(t,q,D):
    h=q(0,.55); env('study',t,D); Fg(t,520,'happy','idle',who=GM,look=.6,s=1.05,y=900); Fg(t,1400,'happy' if t<h else 'joy','idle',look=-.6,s=1.05,y=900,to='up',k=on(t,h,.3)); Fg(t,960,'joy','idle',who=crowd(4),s=1.0,y=870); desk(800); pot(960,850,1.35); smell(960,690,90,t,'#fff4d8',3,80); bread(560,850,.85); return lambda:(gtitle('٣',1760,150,200,pl(t,.25)),[heartp(740+220*i,200+10*math.sin(t*4+i),.7*pl(t,h+.12*i)+.01) for i in range(3)])
@END('أي رائحة تعيدك طفلاً؟','رائحة المطر!')
def end(t,q,D):
    h=q(0,.65); env('split',t,3); polaroid(480,560,2.4,-.05,pal_,1); Fg(t,1440,'wide' if t<h else 'joy','idle',s=1.2-.45*eo(PC(t,h,h+.35)),to='up',k=on(t,h+.2,.3)); smell(1720,800,50,t); return lambda:(chip('تذكّرك',480,190,120,'#2f7fe0',pl(t,.1)),chip('تعيدك!',1440,190,130,'#e08a1c',pl(t,h)))
def TH(t):
    bread(1420,850,2.9); smell(1420,640,170,t,n=3,h=300); fig(t,x=520,y=1310,s=1.95,mood='wide',look=.8,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); big('رائحة أعادتك طفلاً!',960,150,205)
THC=('#fff4d0','#ffc060','#c86a3a','#30140c')
