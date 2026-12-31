from kit import *
def lines(x,y,s,hi=None,t=0):
    R(x-430*s,y-250*s,860*s,480*s,'#fffdf4',9,14,sh=(-12,-10)); L([(x-300*s,y+140*s),(x-300*s,y-110*s)],16,'#2f7fe0'); L([(x-150*s,y+190*s),(x-150*s,y-210*s)],6,'#c8d0e8')
    for i,h in enumerate((150,250,330)): xx=x+(0+150*i)*s; L([(xx,y+140*s),(xx,y+(140-h)*s)],16,'#ff4a5a' if hi!=i else '#35c46a'); TX('١٢٣'[i],xx,y+190*s,60*s,'#3a3f6a')
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.6); env('street',t,D); [Fg(t,x,'wide',who=crowd(w),s=1.05,ly=-1,look=.1,tilt=-.12) for x,w in((260,4),(560,1),(1360,6),(1660,3))]; k=t>s2+.2; Fg(t,960,'neutral' if not k else ('wide' if t<h else 'worry'),'idle' if t<h else 'open',look=.6 if not k else 0,ly=-1 if k and t<h else 0,s=1.15); return lambda:(ti('؟',960,200,200,pl(t,q(0,.5),h),FR),ti('لا شيء!',960,190,190,pl(t,h),FR))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; s3=q(2)-.1; env('lab',t,D,shake=q(1,.5) if s2<t<s3 else None); lines(900,285,.8,1,t); X0=(300,620,940,1260); h=q(1,.35); g_=q(2,.3)
    for i,x in enumerate(X0): Fg(t,x,'smile' if t<s2 else 'happy','idle',who=crowd((4,1,3,2)[i]),s=.86,y=960,to='wave',k=on(t,h+.12*i,.2)*(t<s3))
    Fg(t,1640,'happy' if t<s2 else 'shock' if t<s3 else 'worry','idle',s=1.0,y=960,look=-.6,to='wave',k=on(t,g_,.3)); return lambda:([chip('٣',x,500,62,'#a0203a',pl(t,h+.12*i)) for i,x in enumerate(X0)],speech('هي ٢!',1640,370,84,WH,pl(t,q(1,.7),s3),(0,1)),chip('حسناً... ٣',1600,410,78,'#a0203a',pl(t,g_+.2)))
@scene('why')
def why(t,q,D):
    h=q(0,.5); env('stage',t,D,amb='#5a5688'); [Fg(t,x,'joy',who=crowd(w),s=.8,y=900) for x,w in((1120,4),(1310,1),(1500,3),(1690,6))]; brainguy(480,935,1.15,t,'sad' if t<h else 'scared',.7,la=(35,30),ra=(88,4)); return lambda:(ti('وحدي؟!',480,250,160,pl(t,h),FR),chip('الجميع',1400,420,100,'#2f7fe0',pl(t,.4)))
@scene('one')
def one(t,q,D):
    h=q(0,.35); b=q(0,.72); env('stage',t,D,glow=(400,520,320,'#6a5a18',on(t,h,.3))); X0=(720,1000,1280,1560); Fg(t,400,'det' if t<h else 'joy','up' if t>h else 'idle',look=.5,s=1.2); [Fg(t,x,'worry' if t<b+.15*i else 'joy','idle',who=crowd((4,1,3,6)[i]),s=1.0,look=-.6,to='up',k=on(t,b+.15*i,.25)) for i,x in enumerate(X0)]; return lambda:(speech('الجواب ٢!',430,220,110,'#fff2c0',pl(t,h),(0,1)),[TX('وأنا!',x,380,80,'#b8f08a','#35c46a','L',12,K,k=pl(t,b+.2+.15*i)) for i,x in enumerate(X0)])
@scene('write')
def write(t,q,D):
    env('desk',t,D); fig(t,x=420,y=1010,s=1.2,legs=False,shadow=False,mood='det',look=.7,ly=.3,ra=(60,40)); desk(850); a=q(0,.3); page(1170,500,820,660,.02,pl(t,.15,snd='paper'),[('الجواب هو ٢',PC(t,a,a+.9))],'رأيي أنا:',116); return lambda:(gtitle('١',1760,150,200,pl(t,.25)),V_(t,1170,640,2.0,a+1.1))
@scene('askm')
def askm(t,q,D):
    a=q(0,.5); b=q(0,.8); env('room',t,D,light=(960,560,760,'#8a7a6a',.95)); R(860,200,620,720,'#c98552',12,40,sh=(-14,-10)); 
    with clip(rr(895,235,550,650,26)): rect(880,220,600,700,lin(900,220,1500,900,'#dff4ff','#9fd0f0')); fig(t,x=1170,y=1080,s=1.35,mood='think' if t<b else 'worry',look=-.5,shadow=False,la=(34,-150))
    Fg(t,480,'think' if t<b else 'worry','think',look=.7,s=1.18); return lambda:(gtitle('٢',1720,150,220,pl(t,.25)),chip('موافق؟',480,200,96,'#35a06a',pl(t,a)),chip('خائف؟',480,340,96,'#d8443c',pl(t,b)) if False else chip('أم خائف؟',1170,300,96,'#d8443c',pl(t,b)))
@END('رأي مختلف؟','قلت لا للجميع!')
def end(t,q,D):
    h=q(0,.6); env('theatre',t,3,light=(960,520,560,'#c0a070',.95)); Fg(t,960,'neutral' if t<h else 'joy','idle',s=1.25,to='up',k=on(t,h,.3)); L([(1130,940),(1130,560)],14,'#aab8d8'); EL(1110,540,30,38,'#3a3f5a',7); return lambda:(ti('الصوت الأول!',960,170,170,pl(t,h)),boomc(t,h,960,380))
def TH(t):
    [fig(t,crowd(w),x=x,y=1310,s=1.5,mood='wide',ly=-1,shadow=False,tilt=-.12) for x,w in((230,4),(620,1),(1320,6),(1700,3))]; fig(t,x=970,y=1330,s=1.85,mood='worry',shadow=False,la=(70,85),ra=(70,85),hk=('open','open')); big('ماذا يرون؟!',960,150,240)
THC=('#e8e0ff','#9a7aff','#4a2ac0','#150a45')
