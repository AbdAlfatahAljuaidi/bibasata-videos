from kit import *
def sand(x,y,s):
    if s>.02:
        with T(x,y,0,s): food_()
def stom(x,y,s,t,mood='sad'):
    with T(x,y,0,s*(1+.03*math.sin(t*9))): P([(-30,-190),(30,-190),(40,-110),(130,-90),(160,20),(90,120),(-40,130),(-120,70),(-110,0),(-60,-20),(-40,-90)],'#ff9ab0',9,sm=True,sh=(-10,-8)); eyes(80,mood,t,0,0,'#ff9ab0'); mouth(80,mood,t,0,0)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; b=q(1,.3); h=q(1,.72); env('street',t,D); W_=(4,1,3); m=t<b
    [Fg(t,x,'smile' if m or t<h else 'joy','idle',who=crowd(w),s=1.0,look=.6,to='open',k=on(t,h,.3)) for x,w in zip((960,1290,1620),W_)]; Fg(t,430,'angry' if m else 'joy','hips' if m else 'idle',look=.6 if t>.3 else 0,s=1.25); not m and sand(600,690,1.5*pl(t,b)*(1-.6*PC(t,b+.4,h)))
    return lambda:([chip('مزعج!',x,300,88,'#d8263c',pl(t,q(0,.25)+.25*i,s2),.05*(i-1)) for i,x in enumerate((960,1290,1620))],[heartp(x,320+10*math.sin(t*4+x),.9*pl(t,h+.12*i)+.01) for i,x in enumerate((960,1290,1620))] if t>h else None,ti('لطفاء!',430,190,150,pl(t,h),FG))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; h=q(1,.6); env('stage',t,D,shake=h if t>s2 else None)
    if t<s2: a=q(0,.45); stom(480,640,1.5,t); brainguy(1400,935,1.15,t,'think' if t<q(0,.8) else 'worry',-.6,la=(35,30),ra=(35,30)); u=(t*1.1)%1; t>a and [EL(lp(760,1120,(u+i/4)%1),560,18,18,'#ffcf3f',5) for i in range(4)]; return lambda:(bell(480,300,1.3*pl(t,a)+.01,.3*math.sin(t*22)),ti('إنذار!',940,300,150,pl(t,a),FR))
    brainguy(560,935,1.3,t,'think' if t<h else 'angry',.7,la=(35,30),ra=(88,4)); [Fg(t,x,'smile' if t<h else 'wide',who=crowd(w),s=.95,y=920,look=-.6) for x,w in((1250,4),(1580,1))]; return lambda:(speech('؟؟',560,260,130,WH,pl(t,s2+.1,h),(0,1)),speech('أنتم السبب!',620,230,120,'#ffd0c8',pl(t,h),(0,1)))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(0,.35); b=q(1,.35)
    if t<s2: env('lab',t,D,shake=h); Fg(t,560,'neutral' if t<h else 'wide','idle',who=crowd(3),look=.7,s=1.15); desk_=R(960,760,720,40,'#c98552',8,6); R(1010,800,40,130,'#8a5530',8,4); R(1590,800,40,130,'#8a5530',8,4); laptop(1320,755,1.0,lambda:rect(-300,-400,600,400,'#7ad0ff' if t<h else '#2a2f6a')); return lambda:(X_(t,1320,600,90,h,24),ti('تعطّل!',1320,260,150,pl(t,h),FR),chip('جائع',560,240,100,'#e08a1c',pl(t,q(0,.7))))
    env('split',t,D,z=(1,1),floor=('#ff8a5a','#c0303c','#5ac0a0','#1f6a6a')); j=5*math.sin(t*40)*(t>b); Fg(t,480+j,'worry' if t<b else 'angry','idle',who=crowd(3),s=1.2,to='head',k=on(t,b,.2)); Fg(t,1440,'smile','idle',who=crowd(4),s=1.2); return lambda:(chip('جائعون',480,160,110,'#a0203a',pl(t,s2+.1)),chip('أكلوا',1440,160,110,'#35a06a',pl(t,q(1,.55))),ti('آآآه!',770,430,100,pl(t,b),FR))
@scene('but')
def but(t,q,D):
    h=q(0,.45); env('ny',t,D,light=(960,560,800,'#7a6a5a',.95)); Fg(t,960,'think' if t<q(0,.75) else 'smile','think' if t<q(0,.75) else 'idle',s=1.25); return lambda:(speech('أنا متوتر الآن...',960,200,96,WH,pl(t,h,q(0,.78)),(0,1)),ti('هدوء',960,190,170,pl(t,q(0,.8)),FG))
@scene('ask')
def ask(t,q,D):
    a=q(0,.55); b=q(0,.8); env('street',t,D); Fg(t,960,'think','think',s=1.22,look=-.6 if t<b else .6); b<t and sand(1420,640,1.7*pl(t,b)); return lambda:(rule(t,1),chip('غاضب؟',480,430,130,'#d8263c',pl(t,a)),chip('جائع؟',1420,430,130,'#35a06a',pl(t,b)))
@scene('stop')
def stop(t,q,D):
    h=q(0,.4); b=q(0,.8); env('room',t,D); Fg(t,480,'angry' if t<h else 'think' if t<b else 'happy','phone',look=.6,s=1.2); ph_(480,940,1.2); return lambda:(gtitle('٢',160,150,200,pl(t,.25)),speech('أنت مزعج!!',1230,350,110,'#ffd0c8',pl(t,.2),(-1,.2)),X_(t,1230,350,150,h,34),sand(1230,730,2.0*pl(t,b)))
@scene('bag')
def bag(t,q,D):
    h=q(0,.5); env('study',t,D); Fg(t,460,'happy' if t<h else 'joy','ptR',look=.7,s=1.18); L(ell(1250,470,110,120,a0=math.pi,a1=2*math.pi,n=12),34,K,sm=True); L(ell(1250,470,110,120,a0=math.pi,a1=2*math.pi,n=12),18,'#a0203a',sm=True); yy=lp(150,560,eio(PC(t,h,h+.5))); t>h and (EL(1190,yy,62,58,'#ff4a4a',8),L([(1190,yy-52),(1204,yy-92)],9),P([(1204,yy-84),(1250,yy-110),(1244,yy-70)],'#5ac45a',6,sm=True),EL(1320,yy+10,40,64,'#ffcf3f',8)); R(1020,470,460,450,'#d8344a',10,50,sh=(-14,-12)); R(1090,650,320,200,'#b02438',8,30); return lambda:(rule(t,3),V_(t,1250,750,1.2,h+.6))
@END('ماذا تأكل عندما تغضب؟','شوكولاتة!')
def end(t,q,D):
    h=q(0,.62); env('stage',t,3); Fg(t,560,'angry' if t<h else 'joy','idle',s=1.25,look=.5); stom(1330,620,1.5,t,'smile' if t<h else 'joy'); return lambda:(chip('الناس؟',560,190,120,'#5d6886',pl(t,.15,h)),speech('أنا السبب!',1330,240,110,'#ffe0ea',pl(t,h),(0,1)))
def TH(t):
    fig(t,x=540,y=1310,s=2.0,mood='angry',look=.7,shadow=False,la=(40,-95),ra=(40,-95)); stom(1430,680,1.9,t,'sad'); big('لست غاضباً!',900,150,240); chip('أنت جائع',1430,985,130,'#35a06a')
THC=('#fff0c8','#ffa04a','#d03a3a','#380a18')
