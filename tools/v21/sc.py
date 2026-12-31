from kit import *
def _face(w,t,m):
    with clip([(-120,-150),(120,-150),(120,150),(-120,150)]): bust(0,150,1.05,w,t,m)
MAN=FO('#5d7ab8','spike','#1a2140')
def frame_(x,y,s,fn,k=1,c='#c98552'):
    if k>.01:
        with T(x,y,0,s*k): R(-150,-180,300,360,c,9,12,sh=(-12,-10)); R(-124,-154,248,308,'#e8f0ff',6,6); fn()
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.6); env('street',t,D,shake=h); x=lp(1700,1300,eio(PC(t,.2,s2-.2))); Fg(t,560,'happy' if t<s2 else 'think','idle' if t<s2 else 'think',look=.7,s=1.18); Fg(t,x,'angry' if t>.2 else 'neutral',who=MAN,look=-.6,s=1.18,**(gait(x,-1,1.18) if .2<t<s2-.2 else {})); return lambda:(chip('مغرور!',1300,230,120,'#a0203a',pl(t,h)),ti('حكم سريع!',560,190,130,pl(t,h+.3),FR))
@scene('fast')
def fast(t,q,D):
    s2=q(1)-.1; h=q(1,.35); env('stage',t,D,shake=h); brainguy(560,935,1.35,t,'think' if t<s2 else 'smug',.6,la=(35,30),ra=(35,30)); [ev('click',.35*i+.2) for i in range(int(h/.35))]
    if t>h: L([(700,560),(1020,480),(980,560),(1160,500)],34,K); L([(700,560),(1020,480),(980,560),(1160,500)],18,'#ffd84a')
    return lambda:(clockf(1420,470,230,0,t*25 if t<h else h*25,1),ti('أقل من ثانية!',1000,150,170,pl(t,h),FR))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; s3=q(2)-.1; h=q(2,.4); env('lab',t,D); vis=(t%.9)<.32 if t<s2 else True; m=('angry','happy','sad')[int(t/.9)%3] if t<s2 else 'angry'
    Fg(t,330,'wide' if t<s2 else 'think','idle' if t<s2 else 'think',who=crowd(4),look=.7,s=1.08); fig(t,RES,x=1640,y=940,s=1.08,mood='smile',look=-.7,coat=True,la=(70,60),hk=('open','fist'))
    frame_(970,500,1.5,lambda:(_face((MAN,crowd(1),crowd(3))[int(t/.9)%3] if t<s2 else MAN,t,m) if vis else TX('؟',0,0,220,'#8a93b0')))
    [ev('shutter',.05+.9*i) for i in range(int(s2/.9)+1)]
    return lambda:(clockf(1370,330,90,0,60*PC(t,s2,s3),pl(t,s2+.1)),t<h and chip('غاضب!',330,250,90,'#a0203a',pl(t,.9)),chip('ما زال غاضباً!',470,250,84,'#a0203a',pl(t,h)) if t>h else None)
@scene('wrong')
def wrong(t,q,D):
    a=q(0,.4); b=q(0,.72); env('split',t,D,z=(1,1)); Fg(t,480,'angry','hips',who=MAN,s=1.2); Fg(t,1440,'tired','idle',who=MAN,s=1.2); t>b and [TX('Z',1560+50*i,430-70*i,60+18*i,WH,WH,'L',8,K,a=.9) for i in range(3)]; return lambda:(chip('ما تراه',480,200,100,'#a0203a',pl(t,a)),chip('الحقيقة',1440,200,100,'#35a06a',pl(t,b)),speech('لم أنم!',1200,420,90,WH,pl(t,b+.4),(.8,.6)))
@scene('know')
def know(t,q,D):
    h=q(0,.45); env('street',t,D); Fg(t,560,'think' if t<h else 'smile','think',look=.6,s=1.18); Fg(t,1320,'angry',who=MAN,look=-.4,s=1.18); return lambda:(rule(t,1),X_(t,1320,250,90,h+.3) if False else None,chip('مغرور!' if t<h else 'لا أعرفه بعد',1320,240,96,'#a0203a' if t<h else '#2f7fe0',1))
@scene('askq')
def askq(t,q,D):
    h=q(0,.4); b=q(0,.72); env('street',t,D); Fg(t,560,'happy',look=.7,s=1.18,ra=(60,85),hk=('fist','open')); Fg(t,1320,'neutral' if t<b else 'joy','idle',who=MAN,look=-.6,s=1.18,to='wave',k=on(t,b,.25)); return lambda:(rule(t,2),speech('كيف كان يومك؟',560,230,96,WH,pl(t,h),(0,1)),speech('طويل! شكراً لك',1280,230,90,'#c8f7a8',pl(t,b),(.1,1)))
@END('من ظلمته بنظرة؟','جاري الجديد!')
def end(t,q,D):
    h=q(0,.72); env('study',t,3); o=eio(on(t,h,.6)); Fg(t,420,'think' if t<h else 'joy','ptR',look=.7,s=1.15); ev('paper',h)
    with T(1200,560,0,1.0):
        R(-230,-310,460,620,'#fffdf4',9,8,sh=(-12,-10)); 
        if o>.4: [L([(-180,-230+70*i),(180,-230+70*i)],7,'#c8d0e8') for i in range(3)]; heartp(0,90,1.7); star(-120,220,34); star(120,220,34)
        w=460*(1-o)+30*o; P([(-230,-310),(-230+w,-310-50*o),(-230+w,310+50*o),(-230,310)],'#5d6886',9); w>250 and (TX('ممنوع',-230+w/2,-140,110,'#ffd84a'),EL(-230+w/2,80,90,90,'#a0203a',8),R(-230+w/2-60,64,120,32,WH,0,4))
    return lambda:ti('افتحه!',420,220,150,pl(t,h),FG)
def TH(t):
    fig(t,MAN,x=1420,y=1310,s=2.0,mood='angry',look=-.6,shadow=False,la=(40,-95),ra=(40,-95)); fig(t,x=500,y=1310,s=1.95,mood='worry',look=.8,shadow=False,la=(42,158),ra=(42,158),hk=('open','open')); big('حكمت عليه؟!',960,150,240); chip('أقل من ثانية',960,980,120,'#a0203a')
THC=('#e0e8ff','#6a8ae8','#3a3a9a','#100c38')
