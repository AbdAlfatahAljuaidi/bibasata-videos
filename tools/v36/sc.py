from kit import *
def keys(x,y,s,rot=0):
    with T(x,y,rot,s):
        L(ell(0,0,46,46,a1=2*math.pi*1.12,n=16),14,K,sm=True); L(ell(0,0,46,46,a1=2*math.pi*1.12,n=16),7,'#c8d0e8',sm=True)
        for r,c in((-.35,'#ffcf3f'),(.3,'#ff8a3d')):
            with T(0,40,r): EL(0,30,34,34,c,8); EL(0,24,12,12,'#2a2050',0); R(-10,60,20,100,c,7,3); R(8,110,26,16,c,6,2); R(8,138,20,16,c,6,2)
F1,F2,F3='#5f74a8','#465a8c','#c3cfe8'
def ape(t,x,mood='happy',s=1.0,y=940,wave=0,step=None):
    """a big cartoon gorilla costume: round fur body, small ears, light muzzle, zipper"""
    b=8*math.sin(step*.022) if step is not None else 0; l=24*math.sin(step*.03) if step is not None else 0
    with T(x,y+abs(b)*-1,.03*b/8,s):
        for sd in(-1,1): EL(sd*74+l*sd,-34,64,44,F2,9)
        w=.5+.25*math.sin(t*9)
        L(base.Q((-150,-330),(-250,-210),(-206,-70)),88,K,sm=True); L(base.Q((-150,-330),(-250,-210),(-206,-70)),70,F2,sm=True); EL(-204,-58,44,38,F3,8)
        ra=base.Q((150,-330),(280,-330),(lp(206,250,wave)+30*w*wave,lp(-70,-500,wave))); L(ra,88,K,sm=True); L(ra,70,F2,sm=True); EL(ra[-1][0],ra[-1][1]-(10 if wave else -10),44,38,F3,8)
        EL(0,-210,178,200,F1,9); EL(0,-180,112,132,F3,0); L([(0,-300),(0,-70)],8,'#8a96b8'); [L([(-12,-290+34*i),(12,-290+34*i)],6,'#8a96b8') for i in range(7)]; R(-13,-306,26,34,'#ffcf3f',5,4)
        for sd in(-1,1): EL(sd*138,-470,38,42,F1,8); EL(sd*138,-470,18,22,F3,0)
        P([(-130,-420),(-120,-530),(-60,-600),(0,-630),(60,-600),(120,-530),(130,-420),(80,-370),(-80,-370)],F1,9,sm=True); EL(0,-486,98,56,F3,0); EL(0,-412,104,66,F3,7)
        for sd in(-1,1): EL(sd*38,-490,22,25,WH,5); EL(sd*38+6,-487,10,13,K,0); L([(sd*70,-532),(sd*18,-524)],13); EL(sd*14,-436,8,6,K,0)
        L(base.Q((-52,-398),(0,-362),(52,-398)),8,sm=True)
def bball(x,y,r=44): EL(x,y,r,r,'#ff8a3d',7); L([(x-r,y),(x+r,y)],5); L([(x,y-r),(x,y+r)],5)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.5); env('room',t,D,shake=h if t>s2 else None)
    if t<s2: v=math.sin(t*2.6); d=1 if math.cos(t*2.6)>0 else -1; Fg(t,960+380*v,'worry',look=.8*d,s=1.2,**gait(380*v,d,1.2)); return lambda:ti('أين مفاتيحي؟!',960,170,160,pl(t,q(0,.3)),FR)
    Fg(t,960,'worry' if t<h else 'shock','head' if t<h else 'idle',s=1.25); keys(1130,330+6*math.sin(t*5),1.3,.1*math.sin(t*4)); return lambda:ti('هنا!!',620,230,190,pl(t,h),FG)
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.2); env('hall',t,D,light=(960,560,900,'#6a6050',.85)); X0=(420,960,1500); u=(t*1.1)%3; i=int(u); f=u-i; a,b=X0[i],X0[(i+1)%3]; [Fg(t,x,'happy','idle',who=crowd(w),s=1.05,look=.5*(1-j),la=(60,30),ra=(60,30),hk=('open','open')) for j,(x,w) in enumerate(zip(X0,(4,1,3)))]
    if t>s2: x=lp(-150,1500,PC(t,h,D+.6)); ape(t,x,s=.98,step=x)
    bball(lp(a,b,f),640-270*math.sin(math.pi*f)); return lambda:(chip('عدّ الرميات: '+ar(1+int(t*1.1)),960,95,84,'#2f7fe0',1),ti('غوريلا؟!',lp(-150,1500,PC(t,h,D+.6)),235,110,pl(t,q(1,.55)),FR) if t>s2 else None)
@scene('half')
def half(t,q,D):
    h=q(0,.4); env('stage',t,D); ape(t,960,s=1.05,wave=1); [Fg(t,x,'think' if i%2 else 'wide' if t>h else 'think','idle' if i%2 else 'idle',who=crowd(w),s=.95,look=-.7 if x>960 and not i%2 else .7 if not i%2 else 0,y=960) for i,(x,w) in enumerate(((230,4),(500,1),(1690,3),(1420,6)))]; return lambda:([chip(('رأيته!','أي غوريلا؟')[i%2],x,(400,290)[i%2],(70,66)[i%2],('#35a06a','#a0203a')[i%2],pl(t,h+.12*i)) for i,x in enumerate((230,500,1690,1420))],)
@scene('why')
def why(t,q,D):
    h=q(0,.55); env('stage',t,D,glow=(1240,420,230,'#6a5a18',on(t,h,.4))); brainguy(480,935,1.2,t,'wide' if t<h else 'smug',.7,la=(35,30),ra=(35,30) if t<h else (88,4)); f=1-.72*on(t,h,.4); 
    IT=((1000,300,'#ff6b9d'),(1240,420,''),(1500,280,'#36c7b0'),(1060,620,'#9a6bff'),(1560,560,'#4db6ff'),(1330,720,'#8fd14f'))
    for i,(x,y,c) in enumerate(IT):
        if i==1: bball(x,y,64+16*on(t,h,.3))
        else: g.c.push_group(); (star(x,y,64,c,8) if i%2 else gift(x,y+50,.8,c)); g.c.pop_group_to_source(); g.c.paint_with_alpha(f)
    return lambda:(speech('هذا فقط!',560,250,110,'#ffe0ea',pl(t,h+.1),(-.1,1)))
@scene('phone')
def phone_(t,q,D):
    h=q(0,.55); env('street',t,D,shake=h); x=lp(420,760,PC(t,0,h)); Fg(t,x,'happy' if t<h else 'shock','phone',look=.3,ly=.4 if t<h else 0,s=1.15,**(dict() if t>h else {k:v for k,v in gait(x,1,1.15).items() if k not in('la','ra')})); t<h and ph_(x,940,1.15); carp(lp(2300,1330,eo(PC(t,h-.6,h+.1))),960,1.15,t,-1 if False else 1,crowd(3),'shock'); return lambda:(ti('انتبه!!',860,190,190,pl(t,h),FR),)
@scene('say')
def say(t,q,D):
    h=q(0,.55); env('study',t,D); v=math.sin(t*2); d=1 if math.cos(t*2)>0 else -1; Fg(t,700+130*v,'think' if t<h else 'happy',look=.7*d,s=1.18,**gait(130*v,d,1.18)); return lambda:(rule(t,1),speech('مفاتيح... مفاتيح...',800,210,96,WH,pl(t,h),(-.2,1)),keys(1500,480,1.2*pl(t,q(0,.8))+.01,.1*math.sin(t*4)))
@scene('place')
def place(t,q,D):
    h=q(0,.55); env('study',t,D); R(1060,330,520,150,'#a86a3c',10,16,sh=(-12,-10)); [L(base.Q((1150+170*i,440),(1150+170*i,520),(1190+170*i,490)),16) for i in range(3)]; yy=eo(PC(t,h,h+.35)); keys(lp(760,1335,yy),lp(560,530,yy),1.15,.12*math.sin(t*4)*yy); Fg(t,560,'happy' if t<h else 'joy','ptR',look=.7,s=1.18); return lambda:(gtitle('٢',1760,150,200,pl(t,.25)),chip('المفاتيح',1320,260,90,'#7a4fd8',pl(t,.3)),V_(t,1335,850,1.3,h+.5))
@END('ماذا تضيّع دائماً؟','جهاز التحكم!')
def end(t,q,D):
    h=q(0,.7); env('ny',t,3,light=(960,560,900,'#8a7a5a',.95)); ape(t,1330,s=1.05,wave=1); Fg(t,760,'think' if t<h else 'shock','think' if t<h else 'head',look=-.6 if t<h else .8,s=1.15); return lambda:ti('خلفك!',760,190,180,pl(t,h),FR)
def TH(t):
    ape(t,1400,s=1.42,y=1270,wave=1); fig(t,x=520,y=1310,s=1.75,mood='think',look=-.7,shadow=False,la=(9,7),ra=(34,-150)); big('ألم تره؟!',820,150,260)
THC=('#e0fff0','#4ad8a0','#1a6a8a','#0a1c40')
