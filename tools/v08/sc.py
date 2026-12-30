from kit import *
def door_(x,y,s,o,c='#b5703a',lit='#ffe9a8'):
    """free-standing door, o=open 0..1"""
    with T(x,y,0,s):
        R(-150,-610,300,610,'#7a4a2e',10,8,sh=(-14,-8)); rect(-124,-586,248,586,lin(0,-586,0,0,lit,lite(lit,.3)) if o>.03 else '#4a2a1c')
        w=248*(1-.86*o); P([(-124,-586),(-124+w,-586+40*o),(-124+w,40*o),(-124,0)],lin(-124,0,-124+w,0,lite(c,.15),dark(c,.15)),8); w>90 and (P([(-124+w*.16,-540+10*o),(-124+w*.84,-540+30*o),(-124+w*.84,-330+20*o),(-124+w*.16,-330)],dark(c,.12),5),P([(-124+w*.16,-270),(-124+w*.84,-270+20*o),(-124+w*.84,-60+30*o),(-124+w*.16,-60)],dark(c,.12),5)); EL(-124+w*.88,-290+20*o,12,12,'#ffd84a',5)
def think_(x,y,k,fn):
    if k>.01:
        with T(x,y,0,k): cloudp([(-110,0,78),(-40,-40,86),(50,-36,88),(120,4,74),(20,34,84),(-60,36,70)]); fn()
        [EL(x-90*k-26*i,y+110+36*i,17-5*i,15-5*i,WH,5) for i in(0,1)]
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; s3=q(2)-.1
    if t<s2:
        env('study',t,D); clockx=pl(t,.3); x=lp(420,900,eio(PC(t,.9,s2))); Fg(t,x,'happy',look=.8,**(gait(x,1,1.12) if t>.9 else {})); think_(x+330,330,pl(t,.35),lambda:book(0,30,-.1,'#ff4a6a',1.5)); return
    if t<s3:
        env('stage',t-s2,2,floor=('#8a5ac8','#4a2a90')); o=eio(PC(t,q(1,.15),q(1,.5))); ev('door',q(1,.12)); door_(960,930,1.12,o); g_=PC(t,q(1,.5),s3); Fg(t,lp(520,960,eio(g_)),'happy',look=.7,s=lp(1.12,1.0,g_),**(gait(440*g_,1) if 0<g_<1 else dict(ra=(88,4)) if g_==0 else {})); GL.radial(960,600,420,'#6a5a20',o); return
    a=q(2)+.05; env('room',t-s3,2.5,z=(1.04,1.12),shake=a+.3,light=(960,560,600,'#8a7a5a',.9)); Fg(t,960,'shock' if t<a+1.3 else 'worry','open',look=.7*math.sin(t*3),s=1.25)
    return lambda:(ti('؟',560,380,300,pl(t,a+.35),FR),ti('؟',1370,360,340,pl(t,a+.6),FR),ti('ماذا أريد؟',960,150,190,pl(t,q(2,.45))))
@scene('normal')
def normal(t,q,D):
    s2=q(1)-.1
    if t<s2: env('stage',t,D); brainguy(960,935,1.5,t,'happy',0,la=(40,-95),ra=(125,20)); V_(t,1440,520,2.2,q(0,.75)); return lambda:ti('ذاكرتك بخير!',960,150,180,pl(t,q(0,.6)),FG)
    h=q(1,.25); env('stage',t,D,shake=h+.1,floor=('#a83a4a','#5a1a3a'),light=(1130,560,560,'#9a5a4a',.9)); door_(1150,930,1.15,0,'#c8543a'); 
    with T(1150,560): eyes(105,'worry',t,-.6,0,'#c8543a'); 
    Fg(t,600,'angry','idle',look=.8,to='ptR',k=on(t,h,.2)); return lambda:ti('هو السبب!',560,180,190,pl(t,h+.1),FR)
@scene('film')
def film(t,q,D):
    s2=q(1)-.1; A_=[('المطبخ','#ff8a3d',lambda:(food_())),('الشارع','#4db6ff',road_),('الغرفة','#9a6bff',lambda:book(0,20,-.1,'#ff4a6a',.8))]
    if t<s2:
        env('stage',t,D); x0=-260*eio(PC(t,1.2,s2)); R(-200,300,2400,470,'#1a1430',10,8); [R(-160+130*i+(x0*1.0)%130,322,70,44,WH,0,8) for i in range(18)]; [R(-160+130*i+(x0*1.0)%130,704,70,44,WH,0,8) for i in range(18)]
        for i in range(5):
            w,c,fn=A_[i%3]; x=1560-470*i-x0+130; R(x-205,390,410,290,c,8,14); 
            with clip(rr(x-200,395,400,280,12)): 
                with T(x,535,0,1.7): fn()
        return lambda:ti('يومك = فيلم',960,170,180,pl(t,q(0,.62)))
    h=q(1,.5); env('stage',t,D,shake=h); c=eo(on(t,h-.15,.15)); ev('slap',h); k=back(on(t,s2,.3))
    with T(960,560,0,k*1.55):
        R(-250,-110,500,290,'#2a2f4a',9,12,sh=(-12,-10)); TX('مشهد جديد',0,0,92,WH); TX('٢',0,110,96,'#ffd84a')
        with T(-250,-116,-.42*(1-c)): R(0,-66,500,62,'#1a1430',8,6); [P([(20+100*i,-64),(70+100*i,-64),(40+100*i,-6),(-10+100*i,-6)],WH,0,amp=0) for i in range(1,5)]
    return lambda:ti('أكشن!',960,130,170,pl(t,h+.05),FR)
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; env('lab',t,D,light=(960,560,900,'#5a5a5a',.8)); L([(960,180),(960,930)],9,'#8a93b0',a=.6); v=150
    g_=PC(t,.4,s2+.2); xa=lp(1000,1560,eio(g_)); xb=lp(120,760,eio(g_)); door_(440,930,.98,1 if t>.6 else 0,'#6a8ac8'); r=t>s2
    Fg(t,xa,'smile' if not r else 'joy','idle',look=.6,who=crowd(4),s=1.0,to='up',k=on(t,q(1,.55),.25),**(gait(xa,1) if 0<g_<1 else {})); Fg(t,xb,'smile' if not r else 'worry','idle',look=.6,who=crowd(6),s=1.0,to='think',k=on(t,s2+.2,.25),**(gait(xb,1) if 0<g_<1 else {}))
    return lambda:(chip('بدون باب',1440,190,80,'#35a06a',pl(t,.5)),chip('عبر باباً',480,190,80,'#4a6bd8',pl(t,.9)),ti('تذكّر',1560,400,140,pl(t,q(1,.5)),FG),ti('نسي!',760,420,170,pl(t,q(1,.6)),FR))
@scene('say')
def say_(t,q,D):
    env('street',t,D); x=lp(420,1150,PC(t,0,D)); Fg(t,x,'joy' if int(t*4)%2 else 'happy',look=.8,**gait(x,1,1.12)); a=q(0,.35)
    return lambda:(rule(t,1),speech('أريد كتابي!',x+80,240,100,'#fff2c0',pl(t,a,q(0,.62)),(-.6,1)),speech('كتابي! كتابي!',x+60,240,100,'#c8f7a8',pl(t,q(0,.64)),(-.6,1)))
@scene('back')
def back_(t,q,D):
    s2=q(1)-.1; h=q(0,.45)
    env('study',t,D); 
    if t<h: Fg(t,1250,'think','think',look=-.4)
    else: x=lp(1250,560,eio(PC(t,h,s2))); Fg(t,x,'det' if t<s2 else 'joy','idle',look=-.7 if t<s2 else 0,to='up',k=on(t,s2+.15,.25),**(gait(x,-1,1.12) if t<s2 else {}))
    t>s2 and (GL.radial(560,300,360,'#6a5a18',.9),); return lambda:(rule(t,2),chip('هنا بدأت',300,560,70,'#4a6bd8',pl(t,.5)),bulb(560,230,1.2,1,0,pl(t,s2+.2,snd='ding')),book(900,430,-.1,'#ff4a6a',2.6*pl(t,s2+.35)) if t>s2+.4 else None)
@scene('cup')
def cup(t,q,D):
    h=q(0,.62); env('room',t,D); x=lp(300,900,eio(PC(t,0,h))); a=(35,60); hp=handpos(x,940,1.12,*a); Fg(t,x,'smile' if t<h else 'joy','holdR',look=.6,**(gait(x,1,1.12) if t<h else {}))
    with T(hp[0]+16,hp[1]-20,.05,1.15): L(ell(40,0,26,26,a0=-1.4,a1=1.4,n=8),18,K,sm=True); L(ell(40,0,26,26,a0=-1.4,a1=1.4,n=8),8,'#ff6b9d',sm=True); P([(-40,-46),(40,-46),(32,46),(-32,46)],'#ff6b9d',8,sh=(-8,0)); EL(0,-46,40,10,'#5a2438',5)
    return lambda:(rule(t,3),speech('آه! أريد ماءً!',1330,300,110,'#d6f0ff',pl(t,h+.5),(-.8,1)))
@END('ماذا نسيت؟','دخلت الغرفة و...')
def end(t,q,D):
    h=q(0,.5); env('stage',t,3,glow=(960,560,420,'#3a2a10',.7)); door_(1330,930,1.05,.9); Fg(t,700,'worry' if t<h else 'joy','think',look=.5,to='up',k=on(t,h,.25)); return lambda:(ti('ذاكرتك بخير',960,150,170,pl(t,.4,h),FG),ti('غيّرت المشهد فقط!',960,150,160,pl(t,h),FG))
def TH(t):
    door_(1400,1080,1.65,.85); fig(t,x=560,y=1300,s=1.9,mood='shock',look=.7,shadow=False,la=(110,40),ra=(110,40),hk=('open','open')); big('لماذا دخلت؟',700,150,215); big('؟',1000,470,300,'#ff6a5a'); big('؟',150,480,260,'#ff6a5a')
THC=('#fff0b0','#ff9a3c','#8a3a9a','#1c0f48')
