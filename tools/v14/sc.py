from kit import *
def key_(x,y,s,rot=0,c='#ffcf3f'):
    with T(x,y,rot,s): EL(-50,0,36,36,c,8); EL(-50,0,14,14,'#8a6a1a',5); R(-16,-10,110,20,c,7,4); R(58,8,14,24,c,6,3); R(80,8,14,18,c,6,3)
PICS=[lambda:key_(0,0,.9),lambda:heartp(0,0,.7),lambda:star(0,0,52),lambda:food_(),lambda:road_(),lambda:book(0,14,-.1,'#ff4a6a',.7),lambda:note_(0,10,.9),lambda:EL(0,0,44,44,'#6ad05a',6),lambda:P([(-50,44),(0,-50),(50,44)],'#5ab0ff',6)]
def grid(x,y,s,hi=None,n=4,m=3):
    for i in range(n*m):
        j=(i*4+3)%9; j=j if j else 7; j=0 if i==hi[0] else j
        with T(x+(i%n-(n-1)/2)*200*s,y+(i//n-(m-1)/2)*170*s,0,s):
            R(-88,-76,176,152,WH if not(i==hi[0] and hi[1]) else '#ffb21c',6,16); PICS[j]()
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; s3=q(2)-.1; env('room',t,D,light=(960,560,700,'#7a6a5a',.9),shake=q(2,.1) if t>s3 else None)
    if t<s2: x=960+330*math.sin(t*1.5); d=1 if math.cos(t*1.5)>0 else -1; Fg(t,x,'worry',look=.8*d,ly=.5,**gait(330*math.sin(t*1.5),d,1.12)); return lambda:(speech('أين المفاتيح؟',x,250,100,WH,pl(t,.2),(0,1)),)
    if t<s3: Fg(t,1000,'shock',look=-.5,s=1.2); catp(420,900,1.4,t-s2,.7,mood='neutral'); return lambda:speech('مع من تتكلم؟',500,290,100,'#ffe0b0',pl(t,s2+.1),(-.3,1))
    Fg(t,1000,'joy','ptR',look=0,s=1.2,la=(40,-95)); return lambda:ti('مع نفسي!',960,160,210,pl(t,s3+.15))
@scene('normal')
def normal(t,q,D):
    a=q(0,.35); b=q(0,.72); env('stage',t,D,shake=b); brainguy(960,935-jump(t,b,24),1.45,t,'worry' if t<b else 'joy',0,la=(40,-95),ra=(125,20)); return lambda:(chip('جنون',420,420,130,'#d8443c',pl(t,a)),X_(t,420,420,110,a+.5),ti('ذكاء!',1500,400,200,pl(t,b),FG),V_(t,1500,620,1.8,b+.2))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; env('lab',t,D); f=q(1,.72); g_=t>=f; 
    R(470,190,980,580,'#2a1f5c',10,26,sh=(-14,-12)); 
    Fg(t,250,'think' if t<s2 else ('joy' if g_ else 'happy'),'think' if t<s2 else 'idle',who=crowd(4),look=.7,s=1.08,to='ptR',k=on(t,f,.2)); Fg(t,1680,'think','think',who=crowd(6),look=-.7,s=1.08)
    grid(960,480,1.12,(6,g_)); return lambda:(speech('مفتاح! مفتاح!',240,330,64,'#fff2c0',pl(t,s2+.2),(0,1)),ti('وجدتها!',960,850,130,pl(t,f),FG),chip('صامت',1690,330,70,'#5d6886',pl(t,s2+.6)),ti('؟',1690,200,120,pl(t,f+.2),FR))
@scene('why')
def why(t,q,D):
    h=q(0,.5); env('stage',t,D); k=on(t,h,.3); brainguy(1120,935,1.4,t,'tired' if k<.5 else 'joy',-.5,la=(110,30) if k>.5 else (35,30),ra=(35,30)); Fg(t,430,'joy' if int(t*6)%2 else 'happy',look=.7,ra=(75,60),hk=('fist','open')); [L(ell(560,480,60+60*((i+t*2)%4),70+60*((i+t*2)%4),a0=-.6,a1=.6,n=8),11,'#ffe08a',a=1-((i+t*2)%4)/4,sm=True) for i in range(4)]; k>0 and GL.radial(1120,300,360,'#6a5a18',k)
    return lambda:(k>.01 and key_(1100,250-10*math.sin(t*4),2.3*pl(t,h),.1*math.sin(t*5)),ti('مفتاح!',430,220,130,pl(t,.4)))
@scene('bad')
def bad(t,q,D):
    s2=q(1)-.1; h=q(1,.38); env('stage',t,D,shake=q(0,.05) if t<s2 else h,floor=('#a83a4a','#5a1a3a')); 
    if t<s2: Fg(t,960,'neutral','open',s=1.25); return lambda:(ti('انتبه!',960,150,200,pl(t,.15),FR),[ear for ear in ()])
    Fg(t,480,'sad' if t>h else 'angry','idle',look=.7,s=1.18); brainguy(1330,935,1.25,t,'happy' if t<h+.5 else 'sad',-.6,la=(35,30),ra=(35,30)); u=eio(PC(t,h,h+.6)); return lambda:(chip('أنا فاشل',lp(620,1330,u),lp(250,420,u),lp(90,120,u),'#a0203a',pl(t,q(1,.2))),ti('صدّقت!',1330,190,150,pl(t,h+.75),FR))
@scene('coach')
def coach(t,q,D):
    env('street',t,D); h=q(0,.62); Fg(t,500,'happy' if t<h else 'joy','idle',look=.7,to='up',k=on(t,h+.3,.25),y=940-jump(t,h+.3,26)); fig(t,FO('#f2604c','cap','#8a1f2a'),x=1380,y=940,s=1.2,mood='det' if int(t*5)%2 else 'joy',look=-.7,la=(88,4),ra=(40,-95),hk=('point','fist')); return lambda:(rule(t,1),speech('يا أحمد، أنت قادر!',1100,250,98,'#fff2c0',pl(t,q(0,.35)),(.8,1)),chip('مدرّبك أنت',1380,1000-120,74,'#a0203a',pl(t,q(0,.75))))
@scene('friend')
def friend(t,q,D):
    env('room',t,D,light=(960,560,760,'#8a7a6a',.95)); R(880,200,620,720,'#c98552',12,40,sh=(-14,-10)); 
    with clip(rr(915,235,550,650,26)): rect(900,220,600,700,lin(900,220,1500,900,'#dff4ff','#9fd0f0')); fig(t,x=1190,y=1080,s=1.35,mood='joy',look=-.5,shadow=False,la=(120+14*math.sin(t*9),25),ra=(9,7),hk=('open','fist'))
    Fg(t,520,'happy','wave',look=.7,s=1.18); return lambda:(rule(t,2),speech('أحسنت اليوم!',640,220,100,'#c8f7a8',pl(t,q(0,.45)),(-.4,1)),heartp(1480,240,1.0*pl(t,q(0,.8))))
@END('ماذا تقول لنفسك؟','اليوم سيكون جميلاً!')
def end(t,q,D):
    h=q(0,.68); env('ny',t,3,light=(960,560,700,'#7a6a70',.9)); Fg(t,960,'neutral' if t<h else 'joy','idle',s=1.25,to='up',k=on(t,h,.3)); return lambda:([heartp(960+sd*330,420+20*math.sin(t*4+sd),1.1*pl(t,h+.1)) for sd in(-1,1)],ti('كن لطيفاً معك!',960,140,160,pl(t,h),FG))
def TH(t):
    fig(t,x=460,y=1300,s=1.95,mood='joy',look=.8,shadow=False,la=(40,-95),ra=(75,60),hk=('fist','open')); fig(t,x=1460,y=1300,s=1.95,mood='happy',look=-.8,shadow=False,la=(75,60),ra=(40,-95),hk=('open','fist')); big('مع من تتكلم؟!',960,150,230); speech('أنا!',960,480,130,WH,1,(-1,.6))
THC=('#fff0b0','#ffa83c','#d0503c','#3a0c30')
