from extra import *
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; b=q(0,.62); h=q(1,.72); env('street',t,D,shake=h if t>s2 else None); m='happy' if t<.25 else 'wide' if t<s2 else 'bored' if t<h else 'shock'; Fg(t,760,m,'idle',s=1.25,look=.4,to='phone',k=on(t,b,.3)); t>b+.15 and ph_(760,940,1.25)
    if t<b: j=8*math.sin(t*60); phonep(868+j,700,.62,.08,'#7ad0ff'); [L(ell(868+j,700,70+26*i,70+26*i,a0=-.5,a1=.5,n=8),8,'#ffd84a',sm=True) for i in range(2)]
    t>s2 and phonep(1390,520,2.5,.05,'#dff0ff')
    return lambda:(ti('بززز!',1130,560,130,pl(t,.1,b),('#fff2a8','#ff9d1c')),TX('صفر',1390,490,130,'#2a2f6a',k=pl(t,s2+.15)),TX('رسائل',1390,640,70,'#2a2f6a',k=pl(t,s2+.25)),ti('لم يهتز!',760,180,170,pl(t,h),FR))
@scene('ok')
def ok(t,q,D):
    h=q(0,.5); env('ny',t,D,light=(960,600,900,'#8a7a6a',.95)); X0=(360,760,1160,1560); [Fg(t,x,'bored' if t<h else 'joy','phone',who=(HERO if i==1 else crowd((4,0,1,3)[i])),s=1.08) for i,x in enumerate(X0)]; [ph_(x,940,1.08) for x in X0]; return lambda:[speech(w,x,260,84,WH,pl(t,h+.14*i),(0,1)) for i,(x,w) in enumerate(zip(X0,('وأنا!','وأنا!','وأنا!','وأنا أيضاً!')))]
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.25); env('lab',t,D); fig(t,RES,x=300,y=940,s=1.15,mood='smile' if t<h else 'wide',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); n=int(9*PC(t,h,h+1.1)+.01) if t>h else 0; board(1180,530,1260,720,1)
    for i in range(10): x=700+240*(i%5); y=500+330*(i//5); up=i<n; bust(x,y,.85,crowd(i+1),t,'joy' if up else 'neutral')
    [V_(t,700+240*(i%5)+70,500+330*(i//5)-180,.62,h+.12*i+.05) for i in range(9) if t>h]; return lambda:(chip('هل شعرت به؟',420,210,84,'#2f7fe0',pl(t,q(0,.35),h)),ti('٩ من ١٠',330,230,130,pl(t,h+1.1),FG))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; h=q(1,.68); env('stage',t,D,shake=h if t>s2 else None); brainguy(620,935,1.35,t,('think' if t<s2 else 'wide') if t<h else 'joy',.7,la=(35,30),ra=(88,4) if t>h else (35,30)); 
    if t<s2: phonep(1250,600,2.2,.06,'#7ad0ff')
    else: w=10*math.sin(t*14); P([(1080,380),(1190,330),(1310,330),(1420,380),(1470+w,480),(1390+w*.6,520),(1380+w,760),(1120+w,760),(1110,520),(1030-w*.5,480)],'#2f7fe0',9,sh=(-12,-10)); R(1260,500,100,110,'#5aa0f0',6,8); wind(0,0,0) if False else [L([(1500+30*i+10*math.sin(t*9),470+80*i),(1600+30*i,470+80*i)],8,WH,a=.8) for i in range(3)]
    return lambda:(speech('متى ستصل؟',650,230,100,WH,pl(t,q(0,.4),s2),(0,1)),clockf(1600,360,110,t*2,0,pl(t,.4,s2)),ti('رسالة!!',640,220,190,pl(t,h),FR))
@scene('place')
def place(t,q,D):
    h=q(0,.62); env('study',t,D); Fg(t,460,'happy' if t<h else 'joy','ptR',look=.7,s=1.18); yy=lp(250,640,eio(PC(t,h,h+.5))); phonep(1250,yy,1.1,.12*(1-PC(t,h,h+.5)),'#7ad0ff'); bag(1250,920,1.0); return lambda:(rule(t,1),V_(t,1250,750,1.2,h+.6))
@scene('mute')
def mute(t,q,D):
    h=q(0,.45); env('room',t,D,light=(960,560,800,'#8a7a6a',.95)); Fg(t,460,'det' if t<h else 'smug','ptR',look=.7,s=1.18); phonep(1180,540,3.3,0,'#dff0ff'); return lambda:(gtitle('٢',160,150,200,pl(t,.25)),[bell(1180,360+180*i,.72,.25*math.sin(t*20+i)*(t<h+.25*i)) for i in range(3)],[X_(t,1180,360+180*i,62,h+.25*i,18) for i in range(3)])
@END('كم مرة حدث لك؟','كل يوم تقريباً!')
def end(t,q,D):
    h=q(0,.55); env('stage',t,3); phonep(1400,600,2.2,.05,'#5d6886'); brainguy(640,935,1.35,t,'smile' if t<h else 'joy',.5*math.sin(t*20)*(t>h),la=(110,30),ra=(110,30)); return lambda:(chip('صامت',1400,300,110,'#5d6886',pl(t,.15)),[bell(640+sd*330,330,1.3*pl(t,h)+.01,.35*math.sin(t*24)) for sd in(-1,1)],ti('رن رن!',640,180,160,pl(t,h),('#fff2a8','#ff9d1c')))
def TH(t):
    fig(t,x=520,y=1310,s=1.95,mood='wide',look=.7,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); phonep(1400,650,3.6,.08,'#dff0ff'); TX('صفر',1400,600,200,'#2a2f6a'); TX('رسائل',1400,830,100,'#2a2f6a'); big('هاتفك لم يهتز!',860,145,220)
THC=('#e4f0ff','#5aa8ff','#2a3ab0','#0c1040')
