from kit import *
def phone_rec(x,y,s,t,on_=1,c='#ff4a6a'):
    with T(x,y,0,s): R(-130,-230,260,460,'#2a2f4a',10,36,sh=(-14,-10)); R(-108,-200,216,400,'#fff4f8',5,18); wave_(0,-60,180,60 if on_ else 6,t,c,24,7); EL(0,110,44,44,c,7); TX('تسجيل',0,-150,46,'#5d6886')
def skull(x,y,s,t,a=1):
    """friendly see-through head"""
    with T(x,y,0,s): EL(0,0,190,190,rad(-60,-70,340,'#ffffff','#e8ecff','#b9c4f0'),12); P(ell(0,-20,140,136,n=16),'#fffdf4',8); [EL(q,-20,34,40,'#3a3f6a',6) for q in(-54,54)]; P([(-12,34),(12,34),(0,14)],'#3a3f6a',4); R(-64,64,128,40,'#fffdf4',6,12); [L([(q,64),(q,104)],5) for q in(-32,0,32)]
def arcs(x,y,t,c,d=1,n=4,a=1): [L(ell(x,y,60+60*((i+t*1.6)%n),70+66*((i+t*1.6)%n),a0=-.7 if d>0 else 2.44,a1=.7 if d>0 else 3.84,n=8),11,c,a=a*(1-((i+t*1.6)%n)/n),sm=True) for i in range(n)]
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.05)
    if t<s2: env('study',t,D); Fg(t,560,'happy',look=.7,s=1.18); phone_rec(1240,520,1.35,t); arcs(1420,520,t,'#ff4a6a'); return lambda:speech('مرحباً، أنا...',640,215,90,'#ffe0ea',pl(t,.5),(-.4,1))
    env('stage',t-s2,2,shake=h+.1,floor=('#a83a4a','#5a1a3a')); Fg(t,700,'shock','cover',look=.6,s=1.3); phone_rec(1300,560,1.35,t); arcs(1480,560,t,'#ff4a6a'); return lambda:(ti('من هذا؟!',700,140,190,pl(t,h+.05),FR),ti('هذا أنا؟',330,420,120,pl(t,q(1,.55))))
@scene('two')
def two(t,q,D):
    s2=q(1)-.1; env('stage',t,D,light=(960,560,700,'#7a7a8a',.9)); 
    if t<s2: Fg(t,960,'joy' if int(t*6)%2 else 'happy','open',s=1.25); [arcs(960+sd*120,460,t,'#5ab0ff',sd) for sd in(-1,1)]; return lambda:ti('طريقان!',960,150,200,pl(t,q(0,.6)))
    a=on(t,q(1,.05),.2); b=on(t,q(1,.45),.2); skull(960,560,1.45,t); b>0 and [EL(960,560,290+26*((i+t*2)%3),290+26*((i+t*2)%3),None,9,col='#ffb21c',a=b*(1-((i+t*2)%3)/3)) for i in range(3)]; a>0 and [arcs(960+sd*330,560,t,'#5ab0ff',sd,a=a) for sd in(-1,1)]; GL.radial(960,560,420,'#5a3a10',b)
    return lambda:(chip('١. الهواء',360,250,110,'#2f7fe0',pl(t,q(1,.05))),chip('٢. عظام الرأس',1540,250,100,'#e08a1c',pl(t,q(1,.45))))
@scene('deep')
def deep(t,q,D):
    s2=q(1)-.1
    env('split',t,D,z=(1,1),floor=('#ffb24a','#e0562c','#4aa0c8','#1f4a7a')); Fg(t,480,'smug' if t<s2 else 'smile','hips',s=1.2); k=on(t,s2,.3); phone_rec(1440,580,1.25*lp(.01,1,back(k)),t,1) if k>0 else None
    def over():
        wave_(480,240,700,90,t*.45,'#ffe08a',30,12); t>s2 and wave_(1440,215,560,46,t*2.2,'#bfe6ff',46,8); chip('في رأسك: أعمق',480,860,76,'#b0501c',pl(t,.4)); chip('في التسجيل: أخف',1440,860,76,'#1f5a8a',pl(t,q(1,.4)))
    return over
@scene('them')
def them(t,q,D):
    env('ny',t,D,light=(960,560,900,'#6a5a6a',.9)); h=q(0,.8); Fg(t,420,'joy' if int(t*6)%2 else 'happy',look=.7,s=1.12,ra=(70,60),hk=('fist','open')); arcs(560,480,t,'#ffe08a')
    for i,x in enumerate((1000,1320,1640)): Fg(t,x,'smile' if t<h else 'joy','idle',who=crowd((4,1,6)[i]),look=-.6,s=1.08,y=940-jump(t+.2*i,h,20)); 
    return lambda:([heartp(x,330+16*math.sin(t*4+x),.7*pl(t,h+.12*i)) for i,x in enumerate((1000,1320,1640)) if t>h],ti('هذا صوتك لهم',960,140,150,pl(t,q(0,.35))))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; env('lab',t,D); me=2; W_=(4,1,None,6,3); j=min(4,int(PC(t,.4,s2)*5))
    for i in range(5): x=330+315*i; board(x,340,250,230,pl(t,.2+.1*i),lambda i=i:wave_(0,0,200,60 if (i==j and t<s2) or (i==me and t>=s2) else 16,t*(1+.2*i),CO[i],24,8),'#2a1f5c' if not(i==me and t>s2+.4) else '#1f6a4a')
    Fg(t,960,'think' if t<q(1,.3) else 'happy','think' if t<q(1,.4) else 'idle',look=(j-2)*.45 if t<s2 else 0,ly=-.6,s=1.05,to='up',k=on(t,q(1,.62),.25)); fig(t,RES,x=1560,y=935,s=1.05,mood='smile',look=-.7,coat=True,la=(35,60))
    return lambda:(ti('؟',960,600,150,pl(t,s2+.2,q(1,.55))) if False else None,chip('هذا صوته!',960,215,64,'#ff5a7a',pl(t,s2+.35)),ti('٩ / ١٠',1270,600,130,pl(t,q(1,.65)),FG))
@scene('rec')
def rec(t,q,D):
    env('room',t,D); Fg(t,520,'happy','holdR',look=.6,s=1.15); hp=handpos(520,940,1.15,35,60); phone_rec(hp[0]+60,hp[1]-60,.6,t); 
    return lambda:(rule(t,1),[cal(980+250*i,430,.95,'يوم','١٢٣'[i],CO[(i*3)%8],pl(t,q(0,.35)+.35*i)) for i in range(3)],[V_(t,980+250*i,680,1.1,q(0,.5)+.35*i) for i in range(3)],clockf(1230,860,80,0,60*PC(t,.5,D),pl(t,q(0,.4))) if False else None)
@scene('friend')
def friend(t,q,D):
    h=q(0,.5); env('stage',t,D,glow=(1240,520,460,'#3a2a50',.8)); Fg(t,560,'think' if t<h else 'joy','idle',look=.7,s=1.2,to='open',k=on(t,h,.25)); phone_rec(1240,540,1.5,t,1,'#ff4a6a' if t<h else '#35c46a'); 
    if t>h:
        with T(1240,640): eyes(70,'joy',t,0,0,'#fff4f8') if False else None
    return lambda:(rule(t,2),heartp(1540,360,1.1*pl(t,h+.2)),speech('صوت لطيف!',620,240,100,'#c8f7a8',pl(t,h+.3),(-.4,1)))
@END('تحب صوتك؟','بدأت أتعود عليه!')
def end(t,q,D):
    h=q(0,.45); env('theatre',t,3,light=(960,520,560,'#c0a070',.95)); Fg(t,960,'worry' if t<h else 'joy','idle',s=1.25,to='up',k=on(t,h+.2,.3)); L([(1130,940),(1130,560)],14,'#aab8d8'); EL(1110,540,30,38,'#3a3f5a',7); boomc(t,h+.3,960,380); return lambda:ti('فقط تعوّد عليه!',960,170,160,pl(t,h),FG)
def TH(t):
    fig(t,x=520,y=1310,s=2.0,mood='shock',look=.7,shadow=False,la=(42,158),ra=(42,158),hk=('open','open')); phone_rec(1420,600,1.9,t); [L(ell(1420,600,330+60*i,330+60*i,a0=-.6,a1=.6,n=8),16,WH,a=.8-.2*i,sm=True) for i in range(3)]; big('هذا صوتي؟!',800,150,220)
THC=('#ffe0c0','#ff7a5a','#a8245a','#200a30')
