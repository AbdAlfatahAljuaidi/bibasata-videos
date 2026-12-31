from kit import *
def shoe(x,y,s,rot=0,c='#ff4a5a'):
    with T(x,y,rot,s): P([(-90,-60),(-30,-60),(-10,-24),(70,-8),(92,20),(92,34),(-92,34)],c,9,sh=(-6,-6)); R(-96,28,192,18,WH,7,8); [L([(-16+20*i,-26+9*i),(-2+20*i,-44+9*i)],6,WH) for i in range(3)]
def months(x,y,s,t,q0,q1,n=60,miss=None,cols=12):
    u=PC(t,q0,q1)*n
    for i in range(n):
        with T(x+(i%cols-(cols-1)/2)*78*s,y+(i//cols-(n//cols-1)/2)*78*s,0,s):
            R(-34,-34,68,68,('#35c46a' if i<u and i!=miss else '#d8dcf0' if i!=miss else '#ff8a7a'),4,10)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1
    if t<s2: env('street',t,D); Fg(t,lp(200,1500,PC(t,0,s2)),'joy',look=.7,s=1.1,**gait(520*t,1,1.1)); return lambda:(chip('اليوم ١',300,170,110,'#35a06a',pl(t,.1)),ti('كل يوم!',1200,200,190,pl(t,q(0,.6))))
    env('room',t-s2,2); 
    with T(0,0): bedscene(t,'tired',.3,-.4)
    shoe(420,860,1.2,.1); web(420,800,120); dusty(300,760,260,130,.8) if False else None; return lambda:(chip('اليوم ٧',300,170,110,'#d8443c',pl(t,s2+.1)),ti('غداً...',1050,170,190,pl(t,q(1,.5)),('#dfe8ff','#7f9bff')))
@scene('myth')
def myth(t,q,D):
    s2=q(1)-.1; h=q(1,.35); env('study',t,D,shake=h); Fg(t,480,'happy' if t<h else 'shock','think' if t<h else 'open',look=.7,s=1.18); cal(1240,590,2.2,'العادة','٢١','#7a5ad8',pl(t,.3),.03); return lambda:(X_(t,1240,610,220,h,40),ti('خرافة!',1240,130,170,pl(t,h+.1),FR))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; env('lab',t,D); R(430,170,1060,560,'#2a1f5c',10,26,sh=(-14,-12)); months(960,450,1.05,t,.5 if t<s2 else -99,D-.6 if t<s2 else -98) if t<s2 else months(960,450,1.05,t,s2-3.,q(1,.7)); [Fg(t,x,'happy' if t<s2 else 'joy','idle',who=crowd(w),s=.92,y=950,look=(960-x)/900,to='up',k=on(t,q(1,.7),.25)) for x,w in((200,4),(1720,1))]; fig(t,RES,x=1540,y=960,s=.98,mood='smile',look=-.6,coat=True,la=(35,60))
    return lambda:(ti('٦٦ يوماً تقريباً!',960,820,170,pl(t,q(1,.55))),)
@scene('path')
def path(t,q,D):
    s2=q(1)-.1; u=PC(t,s2,D-.3); n=0 if t<s2 else min(3,int(u*4)); env('river',t,D,glow=(1680,140,300,'#4a4010',.8)); rect(-300,760,2500,500,lin(0,760,0,1100,'#8fd46a','#4f9d4a')); w=30+45*(u*4 if t>=s2 else .3); P([(1300,770),(1300+w*.5,770),(560+w*1.6,1130),(420-w,1130)],lin(0,760,0,1100,'#e8c890','#c99a60'),6 if t>=s2 else 0,a=.35+.65*u if t>=s2 else .3); 
    for i in range(26):
        x=150+(i*197)%1600; y=800+(i*71)%240; L([(x-12,y),(x-18,y-34)],6,'#3f8a3a'); L([(x,y),(x,y-42)],6,'#3f8a3a'); L([(x+12,y),(x+18,y-34)],6,'#3f8a3a')
    c=((t-s2)/((D-s2)/4))%1 if t>=s2 else .1; Fg(t,lp(728,1183,c),'happy' if n<2 else 'joy',look=.7,s=lp(1.15,.72,c),y=lp(1030,830,c),**gait(700*c*(1+.2*n),1,1.0)); return lambda:(ti('كل مرة أسهل!',820,190,170,pl(t,q(1,.5)),FG),chip('المرة '+'١٢٣٤'[n],300,420,84,'#e08a1c',pl(t,s2)))
@scene('miss')
def miss(t,q,D):
    h=q(0,.42); env('stage',t,D,shake=None); R(330,250,1260,470,'#2a1f5c',10,26,sh=(-14,-12)); months(960,485,1.2,t,-9,-8,48,29 if t>h else None); k=on(t,q(0,.75),.2); return lambda:(X_(t,960-(12-1)/2*93.6+5*93.6,485+.5*93.6,34,h,14),ti('يوم واحد؟ عادي!',960,150,170,pl(t,q(0,.62)),FG),brainguy(960,1010,.62,t,'joy',0))
@scene('small')
def small(t,q,D):
    env('street',t,D); h=q(0,.62); Fg(t,560,'happy' if t<h else 'joy',look=.7,s=1.15,**gait(140*t,1,1.15)); return lambda:(rule(t,1),clockf(1250,470,230,0,60*(1-PC(t,h,D+.3)*.2)+2,pl(t,.3)),chip('دقيقتان',1250,790,110,'#f2604c',pl(t,h)))
@scene('link')
def link(t,q,D):
    h=q(0,.6); env('study',t,D); 
    def cup(x,y,s):
        with T(x,y,0,s): L(ell(60,0,34,34,a0=-1.4,a1=1.4,n=8),20,K,sm=True); L(ell(60,0,34,34,a0=-1.4,a1=1.4,n=8),9,WH,sm=True); P([(-60,-60),(60,-60),(46,60),(-46,60)],WH,8,sh=(-8,0)); EL(0,-60,60,15,'#6a3a20',6); [L([(q_+8*math.sin(t*3+yy/14),yy) for yy in range(-150,-80,12)],7,WH,a=.6,sm=True) for q_ in(-22,22)]
    cup(1500,520,1.6*max(.01,pl(t,q(0,.75)))); shoe(520,540,1.7*max(.01,pl(t,.4))); k=pl(t,h)
    Fg(t,1000,'joy','up',s=1.0,y=950); 
    return lambda:(rule(t,2),[EL(lp(700,1340,i/6),lp(560,560,i/6)-60*math.sin(math.pi*i/6)-120,34,22,None,13,col='#ffcf3f',a=min(1,k)) for i in range(7)] if k>.05 else None,chip('العادة',520,760,84,'#d8443c',pl(t,.6)),chip('القهوة',1500,760,84,'#8a5a30',pl(t,q(0,.8))))
@scene('back')
def back_(t,q,D):
    h=q(0,.55); env('street',t,D); g_=PC(t,h,D); Fg(t,420+900*g_,'sad' if t<h else 'joy','idle',look=.7 if t>h else 0,s=1.12,**(gait(900*g_,1,1.12) if t>h else {})); return lambda:(rule(t,3),cal(420,230,1.0,'أمس','×','#8a93b0',pl(t,.3)),cal(1240,235,1.15,'اليوم','✓' if False else 'نعم','#35a06a',pl(t,h)))
@END('ما هي عادتك؟','المشي كل يوم')
def end(t,q,D):
    h=q(0,.62); env('river',t,3,glow=(1680,140,300,'#4a4010',.8)); u=eio(PC(t,.2,h+.6)); 
    P([(960-14,900),(960+14,900),(960+8,900-420*u),(960-8,900-420*u)],'#4f9d4a',7); [EL(960+sd*(40+50*u),900-(150+110*i)*u,60*u,28*u,'#6ad05a',7) for i,sd in enumerate((1,-1,1))]; EL(960,900-430*u,90*u,86*u,'#ff8a3d',8); EL(960,900-430*u,40*u,38*u,'#ffe08a',6); Fg(t,500,'happy' if t<h else 'joy','idle',look=.6,s=1.12,to='up',k=on(t,h,.25)); return lambda:ti('الصبر!',1400,300,200,pl(t,h),FG)
def TH(t):
    cal(1440,660,3.6,'العادة','٢١','#7a5ad8',1,.05); crossm(1440,680,330,1,56); fig(t,x=520,y=1310,s=1.95,mood='shock',look=.8,shadow=False,la=(70,85),ra=(70,85),hk=('open','open')); big('كذبوا عليك!',620,150,220)
THC=('#e0ffd0','#5ac45a','#1a6a5a','#0c2030')
