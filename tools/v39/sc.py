from extra import *
def tiles(x,y,ch,s=150,k=1,hi=0):
    for i,c in enumerate(ch): xx=x+(len(ch)-1)*s*.56-i*s*1.12; R(xx-s/2,y-s/2,s,s,'#35a06a' if hi and i==0 else '#fff4dc',9,18,sh=(-10,-8)); TX(c,xx,y+4,s*.62,WH if hi and i==0 else '#3a3f6a')
def actor(t): fig(t,dict(HERO,hs='curly',hc='#3a2a5a',top='#a0203a',arm='#a0203a',glasses=True),x=0,y=190,s=.5,mood='smug',shadow=False)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.5); env('room',t,D); R(1060,300,640,420,'#2a2f4a',11,26,sh=(-14,-12)); 
    with clip(rr(1086,326,588,368,12)): rect(1086,326,588,368,lin(0,326,0,694,'#ffcf8a','#ff7a5a')); [EL(1160+140*i,360,26,26,'#fff2a8',0,a=.7) for i in range(4)]; fig(t,dict(HERO,hs='curly',hc='#3a2a5a',top='#a0203a',arm='#a0203a',glasses=True),x=1380,y=900,s=1.15,mood='smug',shadow=False,la=(40,-95),ra=(40,-95))
    R(1340,720,80,60,'#2a2f4a',8,4); R(1240,776,280,26,'#2a2f4a',8,6)
    Fg(t,560,'happy' if t<q(0,.5) else 'think' if t<h else 'worry','ptR' if t<s2 else 'think' if t<h else 'head',look=.6,s=1.22); return lambda:(ti('من هذا؟',560,190,160,pl(t,.25,s2)),speech('اسمه... اسمه...',600,210,110,WH,pl(t,s2+.05),(-.1,1)))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; h=q(1,.5); env('stage',t,D,shake=h if t>s2 else None); brainguy(480,935,1.25,t,'happy' if t<h else 'shock',.7,la=(35,30),ra=(88,4)); P([(760,830),(1380,830),(1420,930),(720,930)],'#8a93b0',8); [L([(820+130*i,880),(890+130*i,880)],9,WH) for i in range(4)]
    k=eo(PC(t,h,h+.3)); 
    if t>h-.02:
        R(1030,700,34,220,'#5d6886',8,6)
        with T(1047,730,-1.2*(1-k)): R(-260,-30,520,60,WH,9,10); [P([(-230+120*i,-26),(-180+120*i,-26),(-210+120*i,26),(-260+120*i,26)],'#ff4a3c',0) for i in range(5)]
    return lambda:(chip('الكلمة',1560,760,130,'#35a06a',1+.05*math.sin(t*6)),ti('هنا!',1560,540,120,pl(t,q(0,.5),s2),FG),ti('مغلق!',1047,520,150,pl(t,h),FR))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.55); env('lab',t,D); Fg(t,380,'think' if t<h else 'joy','think' if t<h else 'ptR',who=crowd(3),look=.7,s=1.15); fig(t,RES,x=1680,y=940,s=1.08,mood='smile',look=-.7,coat=True,la=(28,-70),ra=(28,-70)); tiles(1030,540,('م' if t>h else '؟','؟','؟','؟'),170,1,t>h); return lambda:(chip('ما هي الكلمة؟',1030,300,96,'#2f7fe0',pl(t,q(0,.5),h)),ti('أول حرف!',1030,300,140,pl(t,h),FG))
@scene('stop')
def stop(t,q,D):
    h=q(0,.5); env('river',t,D); Fg(t,700,'worry' if t<h else 'joy','head' if t<h else 'open',look=.5 if t>h else 0,s=1.22); b=(t*1.1)%1; t>h and EL(1180,lp(860,420,4*b*(1-b)),62,62,'#ff6b9d',9); return lambda:(rule(t,1),speech('اسمه...',700,210,100,WH,pl(t,.1,h),(0,1)),X_(t,700,210,110,q(0,.3),24) if t<h else None,[note_(900+150*i,330-60*((t*.5+i*.3)%1),1.1,CO[(i*3)%8],.1,1-((t*.5+i*.3)%1)) for i in range(4)] if t>h else None)
@scene('abc')
def abc(t,q,D):
    a=q(0,.35); env('study',t,D); Fg(t,420,'think' if t<a+1.2 else 'joy','ptR',look=.7,s=1.18); return lambda:(gtitle('٢',160,150,200,pl(t,.25)),[chip(c,1620-230*(i%4),330+250*(i//4),130,CO[(i*3)%8] if i<7 else '#35c46a',pl(t,a+.18*i)) for i,c in enumerate('أبتثجحسم')],heartp(0,0,.01))
@scene('say')
def say(t,q,D):
    h=q(0,.6); env('ny',t,D,light=(960,560,800,'#8a7a5a',.95)); Fg(t,960,'happy' if t<h else 'joy','idle',s=1.25,to='up',k=on(t,h,.25)); return lambda:(gtitle('٣',200,170,200,pl(t,.25)),speech('اسمه سمير!',960,200,150,'#c8f7a8',pl(t,h),(0,1)),boomc(t,h,960,420))
@END('ما الكلمة التي تنساها؟','اسم جاري الجديد!')
def end(t,q,D):
    h=q(0,.55); base.night(); env('room',t,3,light=(960,560,620,'#6a6a9a',.9)); clockf(1420,360,150,3,0); R(380,760,900,170,'#8a5ad8',10,40,sh=(-12,-10)); R(360,690,200,130,WH,9,40); fig(t,x=640,y=1060,s=1.15,legs=False,shadow=False,mood='tired' if t<h else 'joy',la=lp(9,125,on(t,h,.25)) and (lp(9,125,on(t,h,.25)),30),ra=(lp(9,125,on(t,h,.25)),30),hk=('open','open')); R(440,800,840,140,'#a07af0',10,36); return lambda:([TX('Z',820+40*i,420-50*i,70+12*i,WH,st=8,sc=K) for i in range(3)] if t<h else None,ti('سمير!!',700,250,180,pl(t,h),FG))
def TH(t):
    fig(t,x=520,y=1310,s=2.0,mood='worry',look=.7,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); tiles(1380,640,('؟','؟','؟'),240); big('اسمه... اسمه...',860,145,215); chip('على رأس لساني',1380,900,100,'#a0203a')
THC=('#fff0d0','#ffb04a','#c0503c','#2c0c28')
