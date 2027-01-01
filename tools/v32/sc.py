from kit import *
def feather(x,y,s=1,rot=0,c='#ff6b9d'):
    with T(x,y,rot,s): P([(0,0),(40,-60),(46,-150),(10,-230),(-36,-150),(-34,-60)],c,8,sm=True); L([(0,60),(0,-190)],8); [L([(0,-40-40*i),(24*sd,-66-40*i)],5) for i in range(4) for sd in(-1,1)]
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.6); env('stage',t,D,shake=h if t>s2 else None); w=14*math.sin(t*16) if t<s2 and t>.4 else 0; Fg(t,960,('happy' if t<q(0,.7) else 'think') if t<s2 else 'bored','idle',s=1.3,y=960,la=(34+w*.4,-128+w) if t<s2 else (9,7),ra=(34-w*.4,-128-w) if t<s2 else (9,7),hk=('open','open') if t<s2 else ('fist','fist')); return lambda:(ti('دغدغ نفسك!',960,160,170,pl(t,q(0,.35),s2)),ti('لا شيء!',960,170,190,pl(t,h-.5),('#e8ecf8','#97a2c0')),[TX('...',x,480,150,WH,k=pl(t,h),st=9,sc=K) for x in(560,1360)] if t>h else None)
@scene('friend')
def friend(t,q,D):
    h=q(0,.45); env('river',t,D); j=6*math.sin(t*40) if t>h else 0; Fg(t,1240,'smile' if t<h else 'joy','idle',look=-.5,s=1.25,x=None,**{}) if False else Fg(t,1240+j,'smile' if t<h else 'joy','idle',look=-.5,s=1.25,to='up',k=on(t,h,.15),tilt=.06*math.sin(t*18) if t>h else 0); Fg(t,lp(420,720,eio(PC(t,.1,h))),'smug' if t<h else 'joy','ptR',who=crowd(4),look=.7,s=1.18); fx=lp(420,720,eio(PC(t,.1,h)))+215; feather(fx+20,640,.95,1.35+.25*math.sin(t*22)*(t>h)); return lambda:([ti(w,x,y,z,pl(t,h+d),FG) for w,x,y,z,d in(('هاهاها!',1240,190,170,.05),('ههه!',1610,380,110,.35),('هه!',900,300,90,.6))])
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; h=q(1,.6); env('stage',t,D,shake=h if t>s2 else None); m='smug' if t<s2 else 'think' if t<h else 'shock'; brainguy(760,935,1.4,t,m,.5,la=(35,30),ra=(35,30)); t>s2 and feather(lp(2050,1230,eo(PC(t,h-.25,h+.1))),560,1.5,-1.2+.2*math.sin(t*20)); return lambda:(speech('أعرف ماذا ستفعل!',900,210,96,WH,pl(t,q(0,.35),s2),(-.2,1)),ti('مفاجأة!',760,190,190,pl(t,h),FR))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; b=q(1,.38); h=q(1,.75); env('lab',t,D); R(1220,430,380,300,'#8a93b0',9,24,sh=(-12,-10)); R(1260,470,190,110,'#7af0c0',6,10); [EL(1500+44*i,520,15,15,('#ff5a4a','#ffd84a')[i],5) for i in range(2)]; R(1290,730,60,200,'#5d6886',8,4); R(1470,730,60,200,'#5d6886',8,4)
    on_=t<s2 or t>h; a=.22*math.sin(t*18)*on_; L([(1220,600),(1000,560)],34,K); L([(1220,600),(1000,560)],20,'#aab4d0'); feather(1000,562,.75,-1.5+a); Fg(t,600,'bored' if t<h else 'joy','idle',who=crowd(3),look=.6,s=1.2,ra=(76,20),hk=('fist','open'),tilt=.05*math.sin(t*18) if t>h else 0); fig(t,RES,x=250,y=940,s=1.1,mood='think' if t<h else 'happy',look=.7,coat=True,la=(28,-70),ra=(28,-70)); return lambda:(chip('آلة الدغدغة',1410,330,92,'#7a4fd8',pl(t,q(0,.4))),chip('تأخير قليل',1410,330-150,84,'#e08a1c',pl(t,b)),ti('هاهاها!',640,200,150,pl(t,h),FG))
@scene('good')
def good(t,q,D):
    s2=q(1)-.1; h=q(1,.7); env('stage',t,D); brainguy(960,935,1.4,t,'happy' if t<s2 else 'wide' if t<h else 'joy',0 if t<s2 else -.7 if t<h else .7,la=(35,30),ra=(35,30)); return lambda:(bulb(960,220,1.5,1,0,pl(t,q(0,.6),s2)),chip('أعرفه',390,480,120,'#5d6886',pl(t,s2+.2)*(1-.25*on(t,h,.4))),chip('جديد!',1530,480,140,'#e08a1c',pl(t,h)),star(1530,300,70*pl(t,h+.15)+.1))
@scene('use')
def use(t,q,D):
    s2=q(1)-.1; a=q(1,.15); b=q(1,.62)
    if t<s2: h=q(0,.7); env('room',t,D); Fg(t,700,'bored' if t<h else 'joy','idle',s=1.25,to='up',k=on(t,h,.25)); gift(1330,900,1.7,'#ff4a6a',eo(PC(t,h,h+.4)),t); return lambda:ti('فاجئه!',720,170,170,pl(t,h),FG)
    env('split',t-s2,3,floor=('#8fe08a','#3f9d5a','#ff9a5a','#c0403c')); u=t-s2; [P([(330,940),(630,940),(520,560),(440,560)],'#e8c890',8)]; Fg(t,480,'happy',look=.6,s=1.1,**gait(200*u,1,1.1)); Fg(t,1300,'wide' if t<b+.6 else 'joy','idle',look=.5,s=1.15)
    with T(1650,640,0,2.2*pl(t,b)+.01): food_()
    return lambda:(chip('طريق جديد',480,170,110,'#35a06a',pl(t,a)),chip('طعام جديد',1440,170,110,'#a0203a',pl(t,b)))
@END('أين تضحك أكثر؟','تحت ذقني!')
def end(t,q,D):
    h=q(0,.55); env('theatre',t,3,light=(960,520,700,'#c0a070',.95)); brainguy(1330,935,1.2,t,'bored',-.6,la=(35,30),ra=(35,30)); Fg(t,560,'joy' if t<h else 'worry','open',look=.7,s=1.18); return lambda:(speech('كان هناك دجاجة...',620,200,90,WH,pl(t,.15),(0,1)),speech('أعرفها!',1330,330,110,'#ffe0ea',pl(t,h),(0,1)))
def TH(t):
    fig(t,x=560,y=1310,s=2.0,mood='bored',look=.6,shadow=False,la=(34,-128),ra=(34,-128),hk=('open','open')); feather(1380,860,3.0,-.5); big('دغدغ نفسك!',900,150,245); chip('أتحداك',1560,980,120,'#7a4fd8')
THC=('#ffe8f8','#ff9ad8','#a03ab0','#2a0a40')
