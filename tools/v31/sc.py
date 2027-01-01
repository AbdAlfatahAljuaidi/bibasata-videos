from kit import *
def mount(x,y,s,c='#7a6ad0'): P([(x-560*s,y),(x-60*s,y-720*s),(x+60*s,y-690*s),(x+560*s,y)],lin(x,y-720*s,x,y,lite(c,.2),dark(c,.2)),9); P([(x-150*s,y-590*s),(x-60*s,y-720*s),(x+60*s,y-690*s),(x+160*s,y-560*s),(x+70*s,y-600*s),(x,y-545*s),(x-70*s,y-605*s)],WH,7)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.5); env('room',t,D,shake=h if t>s2 else None); n=min(30,1+int(30*PC(t,.2,q(0,.45)))); Fg(t,560,'tired' if t<s2 else 'wide','head' if t<s2 and t>q(0,.5) else 'idle',look=.6,s=1.2); cal(1360,520,2.1,'يناير',ar(n),'#d8263c',1); return lambda:(ti('صفر؟!',600,180,170,pl(t,q(0,.6),s2),FR),ti('غير صحيح!',620,180,160,pl(t,h),FG))
@scene('blind')
def blind(t,q,D):
    h=q(0,.62); env('river',t,D); mount(1430,860,.92); brainguy(390,935,1.1,t,'scared' if t<h else 'think',.7,la=(35,30),ra=(35,30)); [EL(640+75*i,925-6*i,17,10,mix('#ffd84a','#8fd46a',0 if t>h+.12*i else 1),4) for i in range(5)]; return lambda:(chip('الجبل',1430,330,110,'#7a4fd8',pl(t,.3)),chip('خطواتك',800,800,90,'#e08a1c',pl(t,h)))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.55); env('lab',t,D); fig(t,RES,x=380,y=940,s=1.15,mood='think' if t<h else 'happy',look=.7,coat=True,la=(28,-70),ra=(28,-70)); book(380,700,0,'#2f7fe0',1.4)
    if t<s2: n=1+int(11*PC(t,.2,D*.45)); [book(840+300*(i%4)+0,860-90*(i//4),.02*((i*7)%5-2),CO[(i*3)%8],2.3) for i in range(min(n,12))]; return lambda:ti('آلاف الصفحات!',1200,260,120,pl(t,q(0,.4)))
    board(1220,500,980,640,pl(t,s2)); p=[(800+140*i,700-[20,60,40,110,90,170,250][i]) for i in range(7)]; k=PC(t,s2+.2,h+.3); n=1+int(6*k); L(p[:max(2,n+1)],22,K); L(p[:max(2,n+1)],12,'#5af08a'); return lambda:(chip('تقدم صغير',1050,320,96,'#35a06a',pl(t,h)),star(1640,450,60*pl(t,h+.3)+.1))
@scene('one')
def one(t,q,D):
    h=q(0,.55); env('study',t,D,shake=h); Fg(t,420,'smile' if t<h else 'wide','ptR',look=.7,s=1.18); n=1+int(13*PC(t,q(0,.2),h)); 
    if t<h: [paper(1270+6*((i*5)%7),830-24*i,.03*((i*3)%5-2),2.6) for i in range(n)]
    k=eo(PC(t,h,h+.35)); t>h and (R(1040,890-520*k,460,520*k+1,'#d8263c',10,14,sh=(-16,-12)),R(1040,890-520*k,60,520*k+1,'#a01a2c',8,8)); return lambda:(chip('صفحة كل يوم',1270,220,100,'#2f7fe0',pl(t,.3)),TX('٣٦٥',1300,600,170,WH,'#ffd84a','L',12,K,k=pl(t,h+.25)),TX('صفحة',1300,750,90,WH,k=pl(t,h+.35),st=9,sc=K))
@scene('write')
def write(t,q,D):
    env('room',t,D,light=(960,560,760,'#8a7a6a',.95)); a=q(0,.5); Fg(t,480,'happy','ptR',look=.7,s=1.18); page(1180,500,820,560,.02,pl(t,.15,snd='paper'),[('قرأت ٥ صفحات',PC(t,a,a+.9))],'اليوم:',116); return lambda:(rule(t,1),V_(t,1180,660,1.7,a+1.1))
@scene('look')
def look_(t,q,D):
    h=q(0,.55); env('split',t,D,z=(1,1)); fig(t,x=1440,y=940,s=.85,mood='worry'); Fg(t,480,'happy' if t<h else 'joy','hips',s=1.3); return lambda:(chip('قبل شهر',1440,200,100,'#5d6886',pl(t,h)),chip('الآن',480,170,110,'#35a06a',pl(t,.3)),gtitle('٢',960,180,200,pl(t,.25)))
@scene('party')
def party(t,q,D):
    h=q(0,.35); env('stage',t,D); [Fg(t,x,'joy','up',who=w,s=1.1,y=940-jump(t+x*.01,h,30)) for x,w in((520,crowd(4)),(960,HERO),(1400,crowd(1)))]; return lambda:(rule(t,3),ti('أحسنت!',960,170,190,pl(t,h),FG),boomc(t,h,960,420))
@END('ما إنجازك الصغير؟','أنهيت كتاباً!')
def end(t,q,D):
    h=q(0,.5); env('river',t,3,glow=(1680,140,300,'#4a4010',.8)); k=eio(PC(t,h,q(0,.98))); [R(300+k*0,930-70*i,60,8,'#8a5530',0) for i in range(0)]; tree(1380,935,.5+.9*k,'#5ac45a'); Fg(t,700,'smile' if t<h else 'joy','idle',look=.6,s=1.05+.2*k,to='open',k=on(t,h,.4)); return lambda:ti('أنت تكبر!',860,180,170,pl(t,h),FG)
def TH(t):
    mount(1340,1080,1.15,'#8a5ad8'); fig(t,x=500,y=1310,s=1.95,mood='tired',look=.7,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); big('لم أنجز شيئاً؟',860,150,225)
THC=('#ffe8f4','#ff8ac0','#9a3a8a','#280a34')
