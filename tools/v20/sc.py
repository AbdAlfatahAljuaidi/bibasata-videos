from kit import *
STR=FO('#35b0a0','bob','#2a4a5a') if False else crowd(6)
def cabin(t,D,speed=1):
    env('stage',t,D); rect(-300,-200,2600,1300,lin(0,0,0,1080,'#ffd9a0','#e89a6a'))
    for i in range(3):
        x=130+600*i; R(x-20,130,500,330,'#8a4a3a',10,26); 
        with clip(rr(x,150,460,290,18)):
            rect(x,150,460,290,lin(0,150,0,440,'#8fd0ff','#dff4ff')); [EL(x+((j*230-t*260*speed)%920)-200,470,170,110,'#6ac46a',6) for j in range(4)]; [cloudp([(x+((j*330-t*90*speed)%990)-200,215,26),(x+((j*330-t*90*speed)%990)-170,205,32),(x+((j*330-t*90*speed)%990)-135,217,24)]) for j in range(3)]
    R(-100,560,2200,60,'#c96a4a',9,10); rect(-300,900,2600,400,lin(0,900,0,1100,'#8d4f33','#5a2f22')); L([(-300,900),(2300,900)],7); L([(-100,70),(2100,70)],16,'#8a93b0'); [(L([(x,70),(x,120)],8),EL(x,146,26,26,None,9,col='#ffcf3f')) for x in(200,760,1330,1880)]; AMB('#9a9088'); LI.radial(960,460,1000,'#5a5040',.8)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; cabin(t,D); Fg(t,760,'neutral' if t<s2 else 'worry','idle',look=.5 if t<s2 else -.6,s=1.18,to='phone',k=on(t,s2+.1,.2)); t>s2+.3 and ph_(760,940,1.18); Fg(t,1220,'neutral','idle',who=STR,look=-.5 if t<s2 else .6,s=1.18); return lambda:(ti('؟',1220,230,170,pl(t,q(0,.6)),FR),ti('...',960,430,170,pl(t,q(1,.7)),('#e8ecf8','#97a2c0')))
@scene('fear')
def fear(t,q,D):
    h=q(0,.4); env('stage',t,D,shake=h,floor=('#a83a4a','#5a1a3a')); brainguy(620,935,1.35,t,'scared',.5,la=(110,30),ra=(110,30)); Fg(t,1380,'bored',who=STR,look=-.6,s=1.15); return lambda:(ti('لا تتكلم!',620,170,180,pl(t,h),FR),speech('مزعج!',1380,240,110,WH,pl(t,q(0,.8)),(0,1)))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; s3=q(2)-.1; h=q(2,.35)
    if t<s2: cabin(t,D); [Fg(t,x,'smile','idle',who=w,look=l,s=1.05) for x,w,l in((420,crowd(4),.6),(760,crowd(1),-.6),(1240,crowd(3),.6))]; fig(t,RES,x=1600,y=940,s=1.05,mood='smile',look=-.7,coat=True,la=(70,60),hk=('open','fist')); return lambda:speech('تكلم معه!',1540,240,92,'#fff2c0',pl(t,q(0,.4)),(.2,1))
    if t<s3: env('lab',t,D); [Fg(t,x,'worry','think',who=w,s=1.1) for x,w in((420,crowd(4)),(960,crowd(1)),(1500,crowd(3)))]; return lambda:[ti('سيئة!',x,240,140,pl(t,q(1,.45)+.15*i),FR) for i,x in enumerate((420,960,1500))]
    cabin(t,D); [Fg(t,x,'joy','open' if t>h else 'idle',who=w,look=l,s=1.08,y=940-jump(t+x,h,16)) for x,w,l in((360,crowd(4),.6),(740,crowd(5),-.6),(1200,crowd(1),.6),(1580,crowd(3),-.6))]; return lambda:(ti('أجمل رحلة!',960,230,190,pl(t,h),FG),boomc(t,h,960,420))
@scene('why')
def why(t,q,D):
    b=q(0,.55); env('split',t,D,z=(1,1)); Fg(t,480,'worry','idle',look=.7,s=1.18); Fg(t,1440,'worry','idle',who=STR,look=-.7,s=1.18); return lambda:(speech('هل أبدأ؟',480,240,110,WH,pl(t,q(0,.2)),(0,1)),speech('هل يبدأ؟',1440,240,110,'#d6f0ff',pl(t,b),(0,1)),chip('خجولان!',960,560,110,'#ff5a7a',pl(t,b+.5)))
@scene('smile')
def smile(t,q,D):
    h=q(0,.55); cabin(t,D); k=on(t,h+.5,.25); Fg(t,680,'neutral' if t<h else 'joy','idle',look=.7,s=1.2); Fg(t,1240,'neutral' if k<.5 else 'joy','idle',who=STR,look=-.7,s=1.2); return lambda:(gtitle('١',1760,230,190,pl(t,.25)),heartp(960,420,.9*pl(t,h+.6)))
@scene('q')
def q_(t,q,D):
    h=q(0,.35); cabin(t,D); Fg(t,680,'happy',look=.7,s=1.2,ra=(60,85),hk=('fist','open')); Fg(t,1240,'happy' if t>h+.8 else 'smile','idle',who=STR,look=-.7,s=1.2); return lambda:(gtitle('٢',1760,230,190,pl(t,.25)),speech('هل هذا القطار سريع؟',560,250,70,WH,pl(t,h),(.3,1)),speech('نعم! أين تذهب؟',1340,250,70,'#c8f7a8',pl(t,h+.85),(-.3,1)) if t>h+.8 else None)
@scene('busy')
def busy(t,q,D):
    h=q(0,.6); cabin(t,D); Fg(t,680,'worry' if t<h else 'happy','idle',look=.7,s=1.2,to='open',k=on(t,h,.25)); Fg(t,1240,'bored','read',who=STR,ly=.8,s=1.2); book(1240,730,0,'#5ab0ff',1.6); return lambda:(gtitle('٣',1760,230,190,pl(t,.25)),chip('لا بأس!',680,240,110,'#35a06a',pl(t,h)))
@END('كيف تعرفتما؟','في الحافلة!')
def end(t,q,D):
    h=q(0,.5); env('ny',t,3,light=(960,560,800,'#7a6a70',.9)); d=lp(560,130,eio(PC(t,.3,h+.3))); Fg(t,960-d,'neutral' if t<h else 'joy','idle',look=.6,s=1.18,la=(125,30) if t>h else (9,7),hk=('open','fist')); Fg(t,960+d,'neutral' if t<h else 'joy','idle',who=STR,look=-.6,s=1.18,ra=(125,30) if t>h else (9,7),hk=('fist','open')); return lambda:(ti('غريب = صديق',960,150,180,pl(t,h),FG),heartp(960,340,.9*pl(t,h+.3)))
def TH(t):
    fig(t,x=480,y=1310,s=1.95,mood='worry',look=.8,shadow=False,la=(9,7),ra=(60,-168)); phonep(*(lambda h:(h[0],h[1]-20))(handpos(480,1310,1.95,60,-168)),1.0,.2,'#7ad0ff'); fig(t,STR,x=1420,y=1310,s=1.95,mood='neutral',look=-.8,shadow=False); big('لا تتكلم معه!',960,150,235); big('؟',950,540,300,'#ff6a5a')
THC=('#d8fff4','#35c0a8','#1a5a8a','#0c1c40')
