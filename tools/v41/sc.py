from extra import *
def palm(x,y,s):
    with T(x,y,0,s): L(Q_((0,0),(30,-200),(-10,-420)),46,K,sm=True); L(Q_((0,0),(30,-200),(-10,-420)),30,'#a86a3c',sm=True); [P(Q_((-10,-420),(-10+170*c,-520+60*abs(c)),(-10+250*c,-350+60*abs(c)))+Q_((-10+250*c,-350+60*abs(c)),(-10+120*c,-430+40*abs(c)),(-10,-400)),'#35a06a',7) for c in(-1,-.55,.55,1)]
def strip(x,y,n,hot,t,k=1,lm='worry'):
    w=230
    R(x-w*n/2-30,y-150,w*n+60,300,'#2a2f4a',10,12,sh=(-12,-10)); [R(x-w*n/2-10+58*i,y+s_*128-12,30,24,WH,0,4) for i in range(int((w*n+20)/58)) for s_ in(-1,1)]
    for i in range(n):
        xx=x+w*(n/2-.5)-w*i; on_=i in hot; c=('#ffcf8a','#8fd0ff','#ffe98a','#b8f08a','#ff9ab0','#c8b0ff')[i%6]; rect(xx-100,y-98,200,196,lin(0,y-98,0,y+98,c,dark(c,.15)) if k<.01 or on_ else mix(c,'#4a5074',k)); bust(xx,y+92,.72,HERO,t,('happy','smile','joy','happy','smile',lm)[i%6]) if k<.5 or on_ else None
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.6)
    if t<s2: env('river',t,D,glow=(1680,140,300,'#4a4010',.8)); palm(330,930,1.25); n=1+min(6,int(7*PC(t,.3,q(0,.95)))); Fg(t,860,'joy','up',s=1.22,y=940-jump(t,.2,22)); suit(1130,935,.85); return lambda:cal(1500,480,1.8,'يوم',ar(n),'#35a06a',1)
    env('street',t-s2,3,shake=h-s2 if t>h else None); Fg(t,800,'happy' if t<h else 'shock','idle' if t<h else 'head',s=1.25); t<h and suit(1130,935,.85); return lambda:([L([(1130+150*math.cos(a),780+130*math.sin(a)),(1130+190*math.cos(a),780+170*math.sin(a))],9,WH) for a in np.linspace(0,5.6,9)] if h<t<h+.5 else None,ti('أين الحقيبة؟!',860,180,160,pl(t,h+.1),FR),cal(1500,480,1.8,'يوم',ar(7),'#35a06a',1))
@scene('bad')
def bad(t,q,D):
    h=q(0,.5); env('study',t,D); Fg(t,560,'sad' if t<h else 'angry','idle',look=.6,s=1.2,to='hips',k=on(t,h,.25)); Fg(t,1360,'wide','idle',who=crowd(4),look=-.6,s=1.18); return lambda:speech('رحلة سيئة!',620,220,130,'#ffd0c8',pl(t,h),(-.1,1))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; a=q(1,.3); b=q(1,.75); env('stage',t,D); brainguy(225,935,.8,t,'think' if t<s2 else 'happy',.7,la=(35,30),ra=(70,60)); strip(1080,480,6,(2,5),t,on(t,s2+.2,.5)); return lambda:(X_(t,1080,480,120,q(0,.7),30) if t<s2 else None,chip('أقوى لحظة',1195,710,80,'#e08a1c',pl(t,a)),chip('آخر لحظة',570,710,80,'#d8263c',pl(t,b)))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; s3=q(2)-.1; w=q(1,.72); h=q(2,.55); env('lab',t,D); fig(t,RES,x=1700,y=940,s=1.05,mood='smile' if t<h else 'shock',look=-.7,coat=True,la=(28,-70),ra=(28,-70)); j=5*math.sin(t*45)*(t<w and t<s3)
    Fg(t,420+j,'scared' if t<w else 'smile' if t<s3 else 'happy','idle',who=crowd(3),look=.6,s=1.15,ra=(52,14) if t<s3 else (9,7)); tub(820 if t<s3 else 760,935,1.05,mix('#7ad0ff','#ffd0a0',.55*on(t,w,.6)) if t<s3 else '#7ad0ff',t,3 if t<w or t>s3 else 1)
    if t>s3: tub(1280,935,1.05,'#c8d0d0',t,1); warm(1280,760,80,t)
    return lambda:(chip('بارد جداً!',820,620,90,'#2f7fe0',pl(t,q(0,.5),s2)),clockf(1230,500,150,0,60*((t*.35)%1) ,pl(t,.3,s3)),chip('أطول',1230,720,84,'#7a4fd8',pl(t,q(1,.3),s3)),warm(820,700,80,t) if w<t<s3 else None,chip('أدفأ قليلاً',820,520,84,'#e08a1c',pl(t,w,s3)),chip('١',760,600,120,'#5d6886',pl(t,s3+.1)),chip('٢',1280,560,140,'#35a06a',pl(t,s3+.2)),V_(t,1420,540,1.2,h),ti('الأطول؟!',1000,230,150,pl(t,h),FR))
@scene('day')
def day(t,q,D):
    h=q(0,.55); env('room',t,D,light=(960,560,760,'#9a8a6a',.95)); Fg(t,700,'smile' if t<h else 'joy','read',s=1.22); book(700,690,0,'#e08a1c',1.5); R(1230,760,260,26,'#a86a3c',8,6); R(1345,786,30,150,'#8a5530',8,4); cup(1360,758,1.2,'#ff8a3d',t); return lambda:(rule(t,1),[heartp(1040+130*i,330-60*i,.6*pl(t,h+.15*i)+.01) for i in range(2)])
@scene('study2')
def study2(t,q,D):
    env('desk',t,D); h=q(0,.72); fig(t,x=420,y=1010,s=1.2,legs=False,shadow=False,mood='think' if t<h else 'joy',look=.7,ly=.3,ra=(60,40)); desk(850); page(1150,500,820,660,.02,pl(t,.15,snd='paper'),[('سؤال صعب',1),('سؤال صعب',1),('سؤال سهل',PC(t,q(0,.35),h-.2))],'واجب اليوم:',110); return lambda:(gtitle('٢',1760,150,200,pl(t,.25)),V_(t,850,770,1.2,h))
@scene('bye')
def bye(t,q,D):
    h=q(0,.6); env('ny',t,D,light=(960,600,820,'#8a7a6a',.95)); d=lp(0,110,eio(on(t,h,.5))); Fg(t,620+d,'sad' if t<h else 'joy','idle',look=.7,s=1.2,to='ptR' if False else 'open',k=on(t,h,.4)); Fg(t,1300-d,'angry' if t<h else 'joy','hips' if t<h else 'idle',who=crowd(1),look=-.7,s=1.18,to='open',k=on(t,h,.4)); return lambda:(gtitle('٣',200,170,200,pl(t,.25)),speech('آسف',620+d,230,110,WH,pl(t,q(0,.35)),(0,1)),heartp(960,360,1.5*pl(t,h+.3)+.01))
@END('كيف ستنهي يومك؟','بكوب شاي!')
def end(t,q,D):
    h=q(0,.6); env('theatre',t,3,light=(960,540,800,'#c0a070',.95)); strip(960,500,6,(0,1,2,3,4,5) if t>h else (5,),t,1 if t<h else 0,'joy'); t>h and star(960+230*-2.5,330,54); return lambda:(ti('قصة جميلة!',960,210,160,pl(t,h),FG),boomc(t,h,960,500))
def TH(t):
    strip(1180,680,4,(3,),t,1); suit(1700,1010,0.01); fig(t,x=330,y=1310,s=1.95,mood='shock',look=.8,shadow=False,la=(42,158),ra=(42,158),hk=('open','open')); big('نسيت كل الرحلة؟',960,150,220)
THC=('#dff6ff','#5ac8e8','#2a5aa8','#0c1c44')
