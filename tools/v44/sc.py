from extra import *
def road(t,v,c='#5d6484'): rect(-MX,850,W+2*MX,140,c); L([(-MX,850),(W+MX,850)],8); [L([(((i*240-v)%2400)-240,922),(((i*240-v)%2400)-120,922)],12,'#ffe98a') for i in range(10)]
def drive(t,x,d,mood,mood2,s=1.15,v=1):
    g.c.save(); 
    with T(x,975,0,-s*d if True else s,s): bust(95,-150,.66,crowd(4),t,mood2,-.3); carp(0,0,1,t,v,HERO,mood,'#35a0e0')
    g.c.restore()
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.5); env('river',t,D)
    if t<s2: road(t,t*300); drive(t,820+10*math.sin(t*2),1,'bored','tired'); return lambda:(chip('الذهاب',960,130,110,'#d8443c',pl(t,.15)),speech('هل وصلنا؟',720,400,110,WH,pl(t,q(0,.62)),(.1,1)),clockf(1560,330,150,0,60*PC(t,0,s2)*3,pl(t,.2)))
    road(t,-t*900); drive(t,lp(1500,900,eo(PC(t,s2,h))),-1,'joy','joy'); return lambda:(chip('العودة',960,130,110,'#35a06a',pl(t,s2+.05)),ti('وصلنا!',900,390,170,pl(t,h),FG),clockf(1560,330,150,0,12,pl(t,s2+.05)))
@scene('same')
def same(t,q,D):
    a=q(0,.25); b=q(0,.7); env('stage',t,D)
    for y,c in((400,'#d8443c'),(700,'#35a06a')): L([(420,y),(1500,y)],60,K); L([(420,y),(1500,y)],42,'#8a93b0'); [L([(480+130*i,y),(540+130*i,y)],8,WH) for i in range(8)]
    return lambda:(chip('البيت',260,400,84,'#2f7fe0',1),chip('البيت',260,700,84,'#2f7fe0',1),chip('البحر',1680,400,84,'#2f7fe0',1),chip('البحر',1680,700,84,'#2f7fe0',1),chip('٢ ساعة' if False else 'ساعة واحدة',960,290,84,'#d8443c',pl(t,b)),chip('ساعة واحدة',960,810,84,'#35a06a',pl(t,b+.15)),ti('=',960,555,260,pl(t,a),FG))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.55); env('lab',t,D); fig(t,RES,x=340,y=940,s=1.15,mood='smile' if t<h else 'wide',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open'))
    if t<s2: [Fg(t,x,'smile','idle',who=crowd(w),s=1.05,look=-.5) for x,w in((960,4),(1290,1),(1620,3))]; suit(1120,935,.5); suit(1460,935,.5,'#9a6bff'); return lambda:speech('كيف كان الطريق؟',520,210,88,WH,pl(t,q(0,.4)),(-.1,1))
    board(1150,520,1080,680,pl(t,s2)); g1=eo(PC(t,s2+.1,s2+.7)); g2=.6*eo(PC(t,h,h+.6)); g1>.02 and R(700,400,800*g1+1,110,'#ff5a4a',9,18); g2>.02 and R(700,680,800*g2+1,110,'#35c46a',9,18); return lambda:(TX('الذهاب',1150,330,90,WH,k=pl(t,s2+.1),st=8,sc=K),TX('العودة',1150,610,90,WH,k=pl(t,h),st=8,sc=K),ti('أقصر!',1360,740,120,pl(t,h+.5),FG))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; a=q(0,.35); b=q(0,.85); c=q(1,.35); h=q(1,.8); env('stage',t,D); f=t<s2; m=('think' if t<b else 'shock') if f else ('think' if t<h else 'joy'); brainguy(430,935,1.15,t,m,.7,la=(35,30),ra=(70,60)); k1=pl(t,a) if f else pl(t,c); k2=eo(PC(t,b-.3,b+.3)) if f else eo(PC(t,h-.3,h+.3)); w1,w2=(300,800) if f else (800,480); k1>.02 and R(900,330,w1*k1+1,110,'#8a93b0',9,18); k2>.02 and R(900,620,w2*k2+1,110,'#ff5a4a' if f else '#35c46a',9,18)
    return lambda:(chip('الذهاب' if f else 'العودة',430,210,100,'#d8443c' if f else '#35a06a',1),TX('توقعت',1060 if f else 1300,270,84,WH,k=k1,st=8,sc=K),TX('وجدت',1300 if f else 1140,560,84,WH,k=pl(t,(b if f else h)-.3),st=8,sc=K),ti('أوه!' if f else 'بسرعة!',1300,840,130,pl(t,b if f else h),FR if f else FG))
@scene('life')
def life(t,q,D):
    env('study',t,D); h=q(0,.55); Fg(t,400,'tired' if t>h else 'smile','idle',look=.7,s=1.18); IT=(('مدرسة جديدة','#2f7fe0'),('لغة جديدة','#e08a1c'),('رياضة جديدة','#35a06a')); return lambda:([chip(w,1180,300+190*i,110,c,pl(t,.3+.45*i),.02*(i-1)) for i,(w,c) in enumerate(IT)],ti('البداية أطول!',420,200,110,pl(t,h),FR))
@scene('plan')
def plan(t,q,D):
    h=q(0,.55); env('river',t,D); Fg(t,620,'think' if t<h else 'det','think' if t<h else 'hips',look=.6,s=1.2); return lambda:(rule(t,1),speech('سأحتاج وقتاً',680,210,100,'#c8f7a8',pl(t,h),(-.1,1)),cal(1330,520,1.8,'يوم',ar(1),'#7a4fd8',pl(t,.3)))
@scene('parts')
def parts(t,q,D):
    a=q(0,.4); env('river',t,D); pts=[(1620,880),(1380,760),(1560,620),(1260,520),(1460,380)][::1]; L(pts,58,K,sm=True); L(pts,42,'#e8c890',sm=True); [flag(x,y,CO[(i*3)%8],ar(i+1)) for i,(x,y) in enumerate(pts) if t>a+.28*i]; [ev('pop',a+.28*i) for i in range(5)]; Fg(t,560,'happy' if t<a+1 else 'joy','ptR',look=.7,s=1.2); return lambda:(gtitle('٢',160,150,200,pl(t,.25)))
@END('أطول طريق مشيته؟','إلى بيت جدي!')
def end(t,q,D):
    h=q(0,.6); env('street',t,3); d=1 if t>h-.4 else -1; x=760+60*(t if d<0 else 0) if False else 900; Fg(t,x,'tired' if t<h-.4 else 'joy',look=.7*d,s=1.22,**gait(260*t,d,1.22)); return lambda:(chip('البداية',300,300,100,'#5d6886',pl(t,.1)),X_(t,300,300,110,h-.4,22),chip('الأسهل',1560,300,120,'#35a06a',pl(t,h)),star(1560,470,50*pl(t,h+.15)+.1))
def TH(t):
    rect(0,960,W,200,'#5d6484'); [L([(60+260*i,1030),(200+260*i,1030)],14,'#ffe98a') for i in range(8)]
    with T(1250,1010,0,-1.5,1.5): bust(95,-150,.66,crowd(4),t,'tired',-.3); carp(0,0,1,t,0,HERO,'bored','#35a0e0')
    big('هل وصلنا؟!',900,160,260); clockf(330,620,210,4,20)
THC=('#fff6d0','#ffc84a','#e0783a','#3a1a14')
