from kit import *
def tread(x,y,s,t,v=1):
    with T(x,y,0,s): R(-260,-34,520,60,'#2a2f4a',9,26,sh=(-10,-8)); [L([(-230+((i*90-t*260*v)%480),-30),(-250+((i*90-t*260*v)%480),20)],6,'#6a7492') for i in range(6)]; L([(220,-30),(270,-360)],26,K); L([(220,-30),(270,-360)],13,'#8a93b0'); R(200,-440,150,90,'#3a4066',8,12); R(216,-424,118,56,'#7ad0ff',4,6)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.55); 
    if t<s2: env('stage',t,s2,glow=(960,460,420,'#5a4a18',.9)); a=t*.8; [star(960+430*math.cos(i*.9+a),480+260*math.sin(i*.9+a),24) for i in range(7)]; Fg(t,960,'joy','up',s=1.12,y=960); phonep(960,215-10*math.sin(t*4),1.15,.05,'#7ad0ff'); return
    env('room',t-s2,3); Fg(t,560,'bored','phone',look=.7,s=1.18); ph_(560,940,1.18,'#8a93b0'); R(960,170,700,520,'#1a1430',10,20,sh=(-14,-12)); phonep(1310,420,1.7*(.95+.05*math.sin(t*5)),0,'#ff6bb0'); return lambda:(chip('الأحدث!',1310,740,120,'#d8263c',pl(t,h)),ti('بعد شهر...',560,190,140,pl(t,s2+.1)))
@scene('run')
def run(t,q,D):
    s2=q(1)-.1; h=q(1,.55); env('stage',t,D); tread(860,935,1.3,t,1 if t<s2 else 1.7); v=300 if t<s2 else 520; Fg(t,840,'happy' if t<s2 else 'tired',look=.7,s=1.08,y=900,**gait(v*t,1,1.08)); u=(t*.9)%1; return lambda:(EL(1560,360+14*math.sin(t*3),110,110,'#ffcf3f',8),[EL(1560+q_*36,340+14*math.sin(t*3),11,16,K,0) for q_ in(-1,1)],L(ell(1560,370+14*math.sin(t*3),52,40,a0=.4,a1=2.7,n=8),9,sm=True),chip('السعادة',1560,540,90,'#e08a1c',pl(t,q(0,.2))),ti('نفس المكان!',760,170,160,pl(t,h),FR))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.45)
    if t<s2: env('theatre',t,D,light=(960,500,760,'#c0a060',.95)); Fg(t,960,'joy','up',who=crowd(3),s=1.2,y=940-jump(t,.3,26)); trophy(1380,900,1.5); trophy(540,900,1.5); boomc(t,q(0,.6),960,360); return lambda:ti('ربحت!!',960,170,200,pl(t,q(0,.5)))
    env('lab',t,D); g1=.62*eo(PC(t,h,h+.8)); g2=.58*eo(PC(t,h+.2,h+1.)); Fg(t,380,'smile',who=crowd(3),look=.6,s=1.1); Fg(t,1560,'smile',who=crowd(4),look=-.6,s=1.1); board(970,520,720,640,pl(t,s2+.1)); meter(790,770,420,g1,'#ffcf3f','الفائز',76); meter(1150,770,420,g2,'#5ab0ff','غيره',76); return lambda:(ti('السعادة',970,265,96,pl(t,s2+.3)),ti('=',970,520,170,pl(t,h+1.1)))
@scene('why')
def why(t,q,D):
    h=q(0,.5); env('study',t,D); brainguy(620,935,1.3,t,'joy' if t<h else 'bored',.6,la=(35,30),ra=(88,4)); k=eio(PC(t,h,h+.6)); GL.radial(1330,560,300,'#6a5a18',1-k); gift(1330,760,2.0,mix('#ff4a6a','#8a93b0',k),.0,t); return lambda:(ti('واو!',620,230,160,pl(t,.2,h),FG),ti('عادي...',620,230,150,pl(t,h),('#e8ecf8','#97a2c0')))
@scene('wait')
def wait(t,q,D):
    env('street',t,D); h=q(0,.4); n=1+int(6*PC(t,h,D-.3)); Fg(t,480,'think' if n<6 else 'smile','think',look=.7,s=1.18); [ev('click',h+(D-.3-h)*i/6) for i in range(1,6)]; return lambda:(rule(t,1),cal(1020,480,1.9,'يوم',ar(n),'#7a5ad8',pl(t,.3)),speech('هل ما زلت أريده؟',1000,860,80,WH,pl(t,D-1.0),(-1,-.2)) if False else None,phonep(1500,480,1.5,.1,mix('#ff6bb0','#8a93b0',n/7)))
@scene('trip')
def trip(t,q,D):
    env('river',t,D,glow=(1680,140,300,'#4a4010',.8)); [Fg(t,x,'joy','up',who=w,s=1.1,y=940-jump(t+x*.01,.2,26)) for x,w in((620,crowd(4)),(960,HERO),(1300,crowd(5)))]; return lambda:(rule(t,2) if False else gtitle('٢',200,170,220,pl(t,.25)),polaroid(1620,560,1.5,.08,pal_,pl(t,q(0,.7)))) 
@scene('list')
def list_(t,q,D):
    env('desk',t,D,amb='#6a6a9a'); fig(t,x=420,y=1010,s=1.2,legs=False,shadow=False,mood='happy',look=.7,ly=.3,ra=(60,40)); desk(850); a=q(0,.4); page(1170,500,820,680,.02,pl(t,.15,snd='paper'),[('عائلتي',PC(t,a,a+.5)),('صحتي',PC(t,a+.5,a+1.)),('أصدقائي',PC(t,a+1.,a+1.5))],'عندي:',110); return lambda:(gtitle('٣',1760,150,200,pl(t,.25)),[heartp(850,425+145*i,.55*pl(t,a+.5+.5*i)) for i in range(3)])
@END('ما الذي يسعدك؟','ضحكة أمي')
def end(t,q,D):
    h=q(0,.55); env('ny',t,3,light=(960,560,900,'#8a7a5a',.95)); [Fg(t,x,'smile' if t<h else 'joy','idle',who=w,s=1.1,look=l) for x,w,l in((480,crowd(4),.6),(1440,FR1,-.6))]; Fg(t,960,'sad' if t<h else 'joy','idle',s=1.18,look=-.7 if t>h and int(t*1.5)%2 else .7,to='open',k=on(t,h,.25)); return lambda:([heartp(x,310+14*math.sin(t*4+x),.9*pl(t,h+.1*i)) for i,x in enumerate((480,1440))],ti('حولك!',960,170,190,pl(t,h),FG))
def TH(t):
    tread(980,1130,2.1,t); fig(t,x=900,y=1230,s=1.75,mood='tired',look=.8,shadow=False,**gait(150,1,1.75)); EL(1680,420,160,160,'#ffcf3f',12); [EL(1680+q_*52,395,16,24,K,0) for q_ in(-1,1)]; L(ell(1680,440,78,60,a0=.4,a1=2.7,n=8),14,sm=True); big('لا يكفي أبداً!',720,150,225)
THC=('#fff0c0','#ffb040','#c0503c','#2c0c28')
