from extra import *
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.45)
    if t<s2: env('room',t,D,light=(960,560,820,'#a08a7a',.95)); mirror(1240,520,480,620,lambda:face(1240,800,1.9,'joy' if t>q(0,.4) else 'smug',t,True)); Fg(t,540,'smug' if t<q(0,.4) else 'joy','hips',look=.7,s=1.2); star(540+46,520,12,'#ff8a3d',4); return lambda:([star(1000+480*(i%2),300+380*(i//2),30*pl(t,q(0,.5)+.1*i)+.1,WH) for i in range(4)],ti('جميل!',540,190,160,pl(t,q(0,.5)),FG))
    env('street',t,D,shake=h); Fg(t,560,'happy' if t<h else 'shock','idle' if t<h else 'head',look=.7,s=1.22); polaroid(1300,540,2.5,.05,lambda:face(0,62,.72,'worry',t),pl(t,s2+.05)); return lambda:ti('من هذا؟!',580,190,170,pl(t,h),FR)
@scene('flip')
def flip(t,q,D):
    s2=q(1)-.1; h=q(0,.55); env('split',t,D,z=(1,1)); mirror(480,560,420,520,lambda:face(480,790,1.6,'happy',t,t>h)); t>s2 and polaroid(1440,570,2.3,.0,lambda:face(0,62,.72,'happy',t),pl(t,s2+.05)); return lambda:(chip('المرآة',480,170,110,'#2f7fe0',pl(t,.15)),chip('الصورة',1440,170,110,'#e08a1c',pl(t,s2+.05)),ti('معكوس!',810,560,84,pl(t,h),FR),[heartp(1230+420*i,420,.6*pl(t,q(1,.7))+.01) for i in range(2)] if t>s2 else None)
@scene('why')
def why(t,q,D):
    h=q(0,.72); env('room',t,D,light=(960,560,820,'#a08a7a',.95)); n=1+int(29*PC(t,.2,h)); mirror(1400,540,400,560,lambda:face(1400,790,1.6,'smile' if t<h else 'joy',t,True)); Fg(t,860,'smile' if t<h else 'joy','idle',look=.7,s=1.18); return lambda:(cal(380,500,1.7,'يوم',ar(n),'#7a4fd8',1),heartp(1400,220,1.3*pl(t,h)+.01))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; a=q(1,.15); b=q(1,.62); env('lab',t,D); fig(t,RES,x=210,y=940,s=1.05,mood='smile',look=.7,coat=True,la=(28,-70),ra=(28,-70)); polaroid(790,560,2.1,-.03,lambda:face(0,62,.72,'smile',t),pl(t,q(0,.5))); polaroid(1380,560,2.1,.03,lambda:face(0,62,.72,'smile',t,True),pl(t,q(0,.8))); return lambda:(chip('عادية',790,230,100,'#e08a1c',pl(t,q(0,.5))),chip('معكوسة',1380,230,100,'#2f7fe0',pl(t,q(0,.8))),chip('أنا',1380,880,100,'#35a06a',pl(t,a)),heartp(1560,870,.8*pl(t,a+.2)+.01),chip('أصدقائي',790,880,100,'#d8468a',pl(t,b)),heartp(1030,870,.8*pl(t,b+.2)+.01))
@scene('mean')
def mean(t,q,D):
    h=q(0,.4); env('ny',t,D,light=(960,560,900,'#8a7a6a',.95)); Fg(t,420,'think' if t<h else 'wide',look=.7,s=1.18); [Fg(t,x,'joy' if t>h else 'happy','idle',who=crowd(w),s=1.1,look=-.6,to='open',k=on(t,h,.3)) for x,w in((1330,4),(1640,1))]; polaroid(900,540,2.0,.04,lambda:face(0,62,.72,'smile',t),1); return lambda:(ti('نحبه!',1480,220,150,pl(t,h),FG),[heartp(1180+40*i,420-90*i,.6*pl(t,h+.15*i)+.01) for i in range(3)])
@scene('more')
def more(t,q,D):
    h=q(0,.5); env('study',t,D); Fg(t,440,'think' if t<h else 'smile','phone',look=.6,s=1.18); ph_(440,940,1.18); polaroid(930,520,2.0,-.04,lambda:face(0,62,.72,'worry' if t<h else 'smile',t),1); binp(1500,900,2.0,0); return lambda:(rule(t,1),X_(t,1500,690,170,h,36))
@scene('laugh')
def laugh(t,q,D):
    h=q(0,.42); fl=math.exp(-7*(t-h)) if t>h else 0; env('river',t,D); ev('click',h); Fg(t,1280,'smile' if t<h-.3 else 'joy','open',s=1.25); cameraP(620,560,2.2,0,fl*.6); L([(620,670),(520,930)],14); L([(620,670),(720,930)],14); return lambda:(gtitle('٢',160,150,200,pl(t,.25)),ti('هههه!',1280,190,170,pl(t,h),FG))
@END('المرآة أم الصورة؟','المرآة طبعاً!')
def end(t,q,D):
    h=q(0,.6); env('theatre',t,3,light=(960,520,700,'#c0a070',.95)); mirror(560,540,380,500,lambda:face(560,770,1.5,'happy' if t<h else 'joy',t,True)); polaroid(1360,540,2.2,.03,lambda:face(0,62,.72,'worry' if t<h else 'joy',t),1); return lambda:(ti('=',960,540,260,pl(t,h),FG),ti('كلاهما أنت!',960,150,150,pl(t,h+.2)))
def TH(t):
    mirror(480,660,520,640,lambda:face(480,960,2.1,'joy',t,True)); polaroid(1400,660,3.1,.04,lambda:face(0,62,.75,'worry',t)); big('من الأجمل؟',960,145,235); chip('المرآة',480,1000,100,'#2f7fe0'); chip('الصورة',1400,1000,100,'#d8263c')
THC=('#f4e8ff','#c09aff','#6a3ab0','#1c0a40')
