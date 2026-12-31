from kit import *
BOSS=FO('#9a7ae0','spike','#2a1a4a')
def kettle(x,y,s,t,p,mood='worry'):
    """teapot, p = pressure 0..1"""
    j=5*p*math.sin(t*50)
    with T(x+j,y,0,s):
        L([(150,-120),(235,-190),(255,-230)],52,K,sm=True); L([(150,-120),(235,-190),(255,-230)],36,mix('#5ab0ff','#ff4a3c',p),sm=True); L(ell(0,-230,130,120,a0=3.4,a1=6.02,n=10),30,K,sm=True); L(ell(0,-230,130,120,a0=3.4,a1=6.02,n=10),14,'#3a3f5a',sm=True)
        EL(0,-110,190,140,rad(-50,-160,280,lite(mix('#5ab0ff','#ff4a3c',p),.35),mix('#5ab0ff','#ff4a3c',p),dark(mix('#5ab0ff','#ff4a3c',p),.15)),10,sh=(-14,-10)); 
        with T(0,-240-26*p*abs(math.sin(t*20))): EL(0,0,90,24,'#3a5a9a',8); EL(0,-26,18,18,'#ffcf3f',6)
        with T(0,-110): eyes(100,mood,t,0,0,'#5ab0ff'); mouth(100,mood,t,0,0)
    if p>.75: [EL(x+s*(270+60*((t*2+i*.33)%1)),y-s*(250+130*((t*2+i*.33)%1)),(20+46*((t*2+i*.33)%1))*s,(18+40*((t*2+i*.33)%1))*s,WH,0,a=.8*(1-((t*2+i*.33)%1))) for i in range(3)]
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.5); env('hall',t,D,shake=h if t>s2 else None,light=(960,560,900,'#5a5050',.8)); 
    Fg(t,420,'angry','ptR',who=BOSS,look=.6,s=1.2,la=(40,-95)); [Fg(t,x,'worry',who=crowd(w),s=1.0,look=-.6) for x,w in((960,4),(1660,6))]; 
    Fg(t,1310,'neutral' if t<s2 else 'worry' if t<h else 'joy','idle',look=-.5 if t<s2 else 0,s=1.05,to='cover',k=on(t,s2+.1,.25)*(1-on(t,h+.5,.2)),y=940-jump(t,h,8)); return lambda:(ti('...',960,220,220,pl(t,.4,s2)),speech('هههه!',1310,250,140,'#fff2c0',pl(t,h),(0,1)),ti('!',420,260,200,pl(t,h+.4),FR))
@scene('why')
def why(t,q,D):
    a=q(0,.25); b=q(0,.6); env('stage',t,D,shake=b); Fg(t,560,'worry' if t<b else 'scared','cover',s=1.22,look=.3); meter(1300,820,560,min(1,.25+.75*PC(t,.3,b+.4)),'#ff4a3c','الضغط',90); return lambda:(chip('قلة أدب',560,230,100,'#8a93b0',pl(t,a)),X_(t,560,230,90,a+.4),ti('ضغط!',1300,150,180,pl(t,b),FR))
@scene('pot')
def pot(t,q,D):
    s2=q(1)-.1; h=q(1,.62); p=.15*PC(t,0,s2) if t<s2 else lp(.2,1,PC(t,s2,h)); env('study',t,D,shake=h); fire(960,935,1.1,t); R(760,900,400,30,'#3a3f5a',8,8); kettle(960,890,1.55,t,p,'happy' if t<s2 else 'worry' if t<h else 'scared'); ev('whoosh',h); return lambda:(ti('تصفيييير!',960,150,180,pl(t,h),FR),chip('دماغك',470,500,110,'#ff6bb0',pl(t,q(0,.3),s2+.3)))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.6); 
    if t<s2: env('street',t,D); [Fg(t,x,'joy',who=crowd(w),s=.98,look=l,y=940-jump(t+x,0,12)) for x,w,l in((760,4,.6),(1020,1,-.6),(1420,6,.6),(1690,3,-.6))]; fig(t,RES,x=300,y=950,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(34,60)); return lambda:([TX('هههه',x+20*math.sin(t*3+x),300-20*((t*2+x)%1),80,'#ffe08a','#ffb21c','L',10,K,a=.95) for x in(890,1550)],chip('ضحكات: '+ar(int(1200*eo(PC(t,.3,s2)))),420,180,96,'#2a1f5c',pl(t,.2)))
    env('lab',t,D,shake=h); u=eio(PC(t,s2+.1,h)); R(420,250,1080,120,'#1a1430',9,40); 
    with clip(rr(438,268,1044,84,28)): rect(438,268,1044,84,'#5ab0ff'); rect(1482-1044*.18*u,268,1044*.18*u,84,'#ffcf3f')
    Fg(t,700,'think' if t<h else 'wide','think',s=1.08,look=0); fig(t,RES,x=1200,y=940,s=1.08,mood='joy',look=-.6,coat=True,la=(70,85),ra=(70,85),hk=('open','open')); return lambda:(chip('نكتة',1400,185,76,'#d8a01c',pl(t,s2+.4)),chip('بدون نكتة',800,185,76,'#2f7fe0',pl(t,h-.2)))
@scene('social')
def social(t,q,D):
    b=q(0,.62); env('split',t,D,z=(1,1)); 
    for x,w,l in((330,0,.5),(630,4,-.5)): Fg(t,x,'joy',who=HERO if w==0 else crowd(w),look=l,s=1.08,y=940-jump(t+x,.3,14))
    Fg(t,1440,'worry' if t<b else 'joy','cover' if t>b else 'idle',s=1.12); t>b and [EL(1440+sd*130,480+50*((t*1.4+i*.5)%1),9,15,'#7ad0ff',4) for sd in(-1,1) for i in(0,1)]
    return lambda:(speech('أنا معك!',480,270,110,'#c8f7a8',pl(t,q(0,.35)),(0,1)),speech('أنا متوتر!',1440,270,110,'#ffd8d0',pl(t,b),(0,1)))
@scene('breath')
def breath(t,q,D):
    env('river',t,D,glow=(1680,140,300,'#4a4010',.8)); u=.5+.5*math.sin(t*1.9-1.4); Fg(t,960,'smile','idle',s=1.2+.03*u); EL(960,560,330+110*u,330+110*u,None,14,col='#ffffff',a=.7); EL(960,560,250+90*u,250+90*u,None,8,col='#bfe6ff',a=.7); return lambda:(rule(t,1),ti('شهيق...' if u>.5 and math.cos(t*1.9-1.4)>0 or u<.5 and math.cos(t*1.9-1.4)>0 else 'زفير...',960,150,150,pl(t,.4),('#dff4ff','#4db6ff')))
@scene('wall')
def wall(t,q,D):
    env('stage',t,D); R(1000,120,1100,800,'#c8b8a8',9,4); [[R(1000+130*i-(65 if j%2 else 0),120+89*j,126,85,mix('#c98a6a','#b87858',((i*7+j*3)%5)/5),4,4) for i in range(9)] for j in range(9)]; EL(1390,945,600,40,'#3c2a90',0); Fg(t,560,'bored' if t>q(0,.6) else 'worry','idle',look=.8,s=1.2); return lambda:(rule(t,2) if False else gtitle('٢',200,170,220,pl(t,.25)),ti('ممل جداً...',1420,480,170,pl(t,q(0,.62)),('#e8ecf8','#97a2c0')))
@scene('sorry')
def sorry(t,q,D):
    h=q(0,.45); env('hall',t,D,light=(960,560,900,'#5a5050',.8)); k=on(t,h+.9,.25); Fg(t,560,'angry' if k<.5 else 'smile','hips' if k<.5 else 'idle',who=BOSS,look=.6,s=1.2); Fg(t,1300,'smile','idle',look=-.6,s=1.15,la=(35,30),ra=(28,-70)); return lambda:(rule(t,3),speech('آسف، أنا متوتر',1230,230,100,WH,pl(t,h),(.4,1)),speech('لا بأس',560,230,100,'#c8f7a8',pl(t,h+1.0),(0,1)))
@END('متى ضحكت؟','في درس الرياضيات!')
def end(t,q,D):
    h=q(0,.55); env('stage',t,3,glow=(960,560,420,'#3a2a10',.7)); brainguy(620,935,1.2,t,'tired' if t<h else 'joy',.5); kettle(1330,930,1.15,t,.9 if t<h else .05,'worry' if t<h else 'happy'); return lambda:ti('جسمك يرتاح!',960,150,170,pl(t,h),FG)
def TH(t):
    fig(t,BOSS,x=1480,y=1310,s=2.0,mood='angry',look=-.8,shadow=False,la=(88,4),ra=(40,-95),hk=('point','fist')); fig(t,x=520,y=1310,s=2.0,mood='joy',look=.4,shadow=False,la=(42,158),ra=(42,158),hk=('open','open')); big('لا تضحك!!',960,150,250); big('هههه',240,480,150,'#ff9a5a',rot=-.2)
THC=('#ffe0e0','#ff6a6a','#a0205a','#260a2a')
