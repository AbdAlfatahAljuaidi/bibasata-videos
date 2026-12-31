from kit import *
def rope(x0,x1,y,t,sag=0): p=[(x0+(x1-x0)*i/12,y+sag*math.sin(math.pi*i/12)+2*math.sin(t*20+i)) for i in range(13)]; L(p,24,K,sm=True); L(p,13,'#d8a860',sm=True)
def puller(t,x,who,m,s=.95): Fg(t,x,m,who=who,look=.7,s=s,la=(70,20),ra=(80,8),tilt=0,y=940)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; env('hall',t,D,light=(960,560,900,'#5a5050',.8)); X0=(960,300,560,1380,1640); W_=(None,4,1,6,3); w=t>=s2
    for i,x in enumerate(X0[1:],1): Fg(t,x,'happy' if not w else ('bored','joy','tired','smug')[i-1],'idle' if not w else ('hips','open','idle','hips')[i-1],who=crowd(W_[i]),s=.98,look=(960-x)/800)
    if w: Fg(t,960,'tired','read',s=1.05,ly=.6); [R(860,770-46*i,200,42,CO[(i*3)%8],7,5) for i in range(1+min(3,int((t-s2)*3)))]; [EL(960+sd*90,430+70*((t*1.5+.5*(sd>0))%1),9,15,'#7ad0ff',4) for sd in(-1,1)]
    else: Fg(t,960,'happy',s=1.05)
    return lambda:(ti('مشروع جماعي!',960,170,150,pl(t,.4,s2)),ti('واحد يعمل؟!',960,160,160,pl(t,q(1,.35)),FR))
@scene('rope')
def rope_(t,q,D):
    s2=q(1)-.1; env('river',t,D,glow=(1680,140,300,'#4a4010',.8)); 
    if t<s2: rope(700,2100,690,t); puller(t,680,crowd(4),'det',1.15); return lambda:(meter(275,820,520,.95*PC(t,.4,1.2),'#35c46a','القوة',84),ti('شخص واحد',1000,220,150,pl(t,q(0,.4))))
    n=min(5,2+int((t-s2)/((D-s2)/4))); [ev('step',s2+(D-s2)/4*i) for i in range(4)]; rope(600,2100,720,t); [puller(t,640+225*i,crowd((4,1,6,3,2)[i]),'det' if n<3 else 'bored' if i else 'det') for i in range(n)]; return lambda:(meter(275,820,520,lp(.9,.45,(n-2)/3),mix('#35c46a','#ff4a3c',(n-2)/3),'القوة',84),chip(ar(n)+' أشخاص',1050,220,120,'#2a1f5c',1))
@scene('why')
def why(t,q,D):
    h=q(0,.5); env('stage',t,D); X0=(330,750,1170,1590); [Fg(t,x,'smug' if t>h else 'smile','idle',who=crowd((4,1,6,3)[i]),s=1.05,look=(.7 if i<3 else -.7) if t>h else 0,ra=(88,4) if t>h and i<3 else (9,7),la=(88,4) if t>h and i==3 else (9,7),hk=('point' if i==3 and t>h else 'fist','point' if i<3 and t>h else 'fist')) for i,x in enumerate(X0)]; return lambda:([speech('هو!',x,260,100,WH,pl(t,h+.15*i),(0,1)) for i,x in enumerate(X0)])
@scene('clap')
def clap(t,q,D):
    env('theatre',t,D,light=(960,560,900,'#8a6a5a',.9)); c=18*abs(math.sin(t*11)); 
    for i,x in enumerate((360,680,1000,1320,1640)): Fg(t,x,'bored' if i else 'joy','idle',who=crowd((4,1,6,3,2)[i]),s=1.0,la=(62-c*(1 if i==0 else .3),-118),ra=(62-c*(1 if i==0 else .3),-118),hk=('open','open'))
    [ev('slap',.4+.57*i) for i in range(int(D/.6))]; return lambda:(ti('طق! طق!',360,300,120,pl(t,.4)),[TX('تك',x,340+8*math.sin(t*6+x),60,'#c8d0e8','#97a2c0','L',8,K,k=pl(t,q(0,.6)+.1*i)) for i,x in enumerate((680,1000,1320,1640))])
@scene('task')
def task(t,q,D):
    env('hall',t,D,light=(960,560,900,'#5a5050',.8)); h=q(0,.4); X0=(330,750,1170,1590); [Fg(t,x,'smile' if t<h+.25*i else 'joy',who=crowd((4,1,6,3)[i]),s=1.02,to='up',k=on(t,h+.25*i+.1,.2)) for i,x in enumerate(X0)]; return lambda:(chip('الخطوة ١',200,110,60,'#e08a1c',pl(t,.25)),[chip(w,X0[i],270,84,CO[(i*3+1)%8],pl(t,h+.25*i)) for i,w in enumerate(('يكتب','ترسم','تبحث','يعرض'))])
@scene('small')
def small(t,q,D):
    h=q(0,.55); env('stage',t,D); k=ei(on(t,h,.6)); ev('whoosh',h); [Fg(t,x+d*900*k,'bored',who=crowd(w),s=.95,look=d) for x,w,d in((180,1,-1),(420,2,-1),(1500,6,1),(1740,5,1))]; [Fg(t,x,'happy' if t<h else 'joy','idle',who=w,s=1.08,to='up',k=on(t,h+.3,.25)) for x,w in((700,crowd(4)),(960,HERO),(1220,crowd(3)))]; return lambda:(rule(t,2),ti('ثلاثة أقوياء!',960,160,160,pl(t,h+.4),FG))
@scene('show')
def show(t,q,D):
    env('study',t,D); a=q(0,.35); board(1180,470,900,620,pl(t,.2)); Fg(t,420,'joy','ptR',look=.7,s=1.18); return lambda:(gtitle('٣',180,170,200,pl(t,.25)),TX('إنجاز اليوم',1180,240,96,'#ffd84a'),[(TX(w,1230,380+125*i,84,WH,k=pl(t,a+.35*i)),V_(t,860,380+125*i,.75,a+.35*i+.2)) for i,w in enumerate(('كتبنا المقدمة','رسمنا الغلاف','جهزنا العرض'))])
@END('من أنت في الفريق؟','أنا من يعمل دائماً!')
def end(t,q,D):
    h=q(0,.6); env('ny',t,3,light=(960,560,900,'#8a7a5a',.95)); [Fg(t,x,'happy' if t<h else 'joy','idle',who=w,s=1.08,y=940-jump(t+x*.01,h,20),to='up',k=on(t,h+.1*i,.25)) for i,(x,w) in enumerate(((420,crowd(4)),(780,HERO),(1140,crowd(1)),(1500,crowd(3))))]; return lambda:(ti('فريق حقيقي!',960,150,170,pl(t,h),FG),boomc(t,h,960,420))
def TH(t):
    [fig(t,crowd(w),x=x,y=1310,s=1.45,mood=m,shadow=False,la=(40,-95),ra=(40,-95),look=l) for x,w,m,l in((210,4,'smug',.6),(560,1,'bored',.6),(1370,6,'joy',-.6),(1720,3,'smug',-.6))]; fig(t,x=960,y=1330,s=1.75,mood='tired',shadow=False,la=(28,-70),ra=(28,-70)); [R(790,1010-80*i,340,74,CO[(i*3)%8],9,8) for i in range(2)]; big('واحد يعمل فقط!',960,150,225)
THC=('#fff0c0','#ffb040','#c0503c','#2c0c28')
