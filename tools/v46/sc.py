from extra import *
NB=crowd(4); EX=dict(FO('#8a7adf','spike','#e8ecf5',glasses=True))
def crown(x,y,s): P([(x-70*s,y),(x-84*s,y-90*s),(x-34*s,y-46*s),(x,y-110*s),(x+34*s,y-46*s),(x+84*s,y-90*s),(x+70*s,y)],'#ffcf3f',8)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(0,.55); b=q(1,.55)
    if t<s2: env('theatre',t,D,light=(960,520,760,'#c0a070',.95)); Fg(t,960,'happy' if t<h else 'smug','phone' if t<h else 'hips',who=NB,s=1.25); t<h and ph_(960,940,1.25); t>h and crown(960,940-1.25*468,1.0*pl(t,h)+.01); return lambda:([speech(w,x,y,84,WH,pl(t,h+.15*i),(d,1)) for i,(w,x,y,d) in enumerate((('الطب؟ أعرفه!',430,330,.7),('السيارات؟ سهلة!',1520,330,-.7)))],chip('خبير!',960,120,110,'#e08a1c',pl(t,h+.4)) if False else None)
    env('study',t,D); [book(1290+10*((i*3)%4),880-62*i,.03*((i*5)%3-1),CO[(i*3)%8],1.7) for i in range(8)]; Fg(t,640,'think','think',who=EX,look=.5,s=1.22); return lambda:(speech('لست متأكداً...',680,200,110,WH,pl(t,b),(0,1)),chip('الخبير',640,1000-60,84,'#35a06a',pl(t,s2+.1)) if False else None)
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.6); env('lab',t,D); 
    if t<s2: fig(t,RES,x=330,y=940,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); [Fg(t,x,'think','read',who=crowd(w),s=1.05) for x,w in((820,4),(1190,1),(1560,3))]; [paper(x,700,0,1.5) for x in(820,1190,1560)]; return lambda:chip('امتحان',1190,270,110,'#2f7fe0',pl(t,q(0,.5)))
    Fg(t,560,'smile' if t<h else 'smug','hips',who=NB,s=1.22,look=.3); page(1250,500,620,680,.03,pl(t,s2+.05,snd='paper'),[('اسمي: سامي',1)],'امتحان',110); EL(1250,640,150,130,None,13,col='#d8263c'); TX('٣',1250,600,120,'#d8263c'); L([(1180,650),(1320,650)],9,'#d8263c'); TX('٢٠',1250,705,90,'#d8263c'); return lambda:speech('أنا أفضل منهم!',600,200,104,'#fff2c0',pl(t,h),(0,1))
def light_(t,r,x=960,y=560):
    rect(-MX,-MY,W+2*MX,H+2*MY,'#15102e'); EL(x,y,r,r,rad(x,y,r,'#fff6d0','#ffd870','#e0a040'),10)
@scene('why')
def why(t,q,D):
    h=q(0,.5); env('stage',t,D,light=(960,560,1400,'#ffffff',.6)); light_(t,330,960,600); fig(t,NB,x=960,y=870,s=.95,mood='smug',shadow=False,la=(40,-95),ra=(40,-95)); return lambda:(chip('ما أعرفه',960,200,96,'#e08a1c',pl(t,.25)),[TX('؟',x,y,120,'#4a4080',k=pl(t,h+.1*i)) for i,(x,y) in enumerate(((250,300),(1650,260),(330,760),(1600,740),(1380,160)))])
@scene('door')
def door_(t,q,D):
    h=q(0,.3); env('stage',t,D,light=(960,560,1400,'#ffffff',.6)); r=lp(330,560,eio(PC(t,h,D-.5))); light_(t,r,960,600); fig(t,NB,x=960,y=870,s=.95,mood='smug' if t<h else 'wide',shadow=False,la=(9,7) if t>h else (40,-95),ra=(9,7) if t>h else (40,-95)); n=12; k=pl(t,q(0,.5)); 
    return lambda:[TX('؟',960+(r+110)*1.25*math.cos(a),600+(r+30)*.9*math.sin(a),120,'#ffd84a',k=k,st=9,sc=K) for a in np.linspace(-3.0,-.14,8)]
@scene('ask')
def ask(t,q,D):
    env('desk',t,D); fig(t,x=420,y=1010,s=1.2,legs=False,shadow=False,mood='think',look=.7,ly=.3,ra=(60,40)); desk(850); a=q(0,.45); page(1150,500,860,680,.02,pl(t,.15,snd='paper'),[('كيف يعمل القلب؟',PC(t,a,a+.5)),('لماذا تطير الطائرة؟',PC(t,a+.5,a+1.)),('من أسأل؟',PC(t,a+1.,a+1.4))],'لا أعرف:',98); return lambda:rule(t,1)
@scene('teach')
def teach(t,q,D):
    h=q(0,.55); env('hall',t,D,light=(960,560,900,'#6a6050',.85)); Fg(t,560,'happy' if t<h else 'worry','ptR' if t<h else 'think',look=.7,s=1.18); Fg(t,1300,'happy' if t<h else 'joy','idle',who=crowd(1),look=-.7,s=.82,to='up',k=on(t,h,.25)); return lambda:(gtitle('٢',160,150,200,pl(t,.25)),speech('لماذا؟',1300,440,120,WH,pl(t,h),(0,1)),speech('ممم...',560,200,110,WH,pl(t,h+.5),(0,1)))
@scene('say')
def say(t,q,D):
    h=q(0,.3); b=q(0,.7); env('ny',t,D,light=(960,560,800,'#8a7a5a',.95)); Fg(t,960,'smile' if t<b else 'joy','open',s=1.25); t>b and crown(960,940-1.25*474,1.0*pl(t,b)+.01); return lambda:(gtitle('٣',200,170,200,pl(t,.25)),speech('لا أعرف',960 if t<b else 500,200 if t<b else 380,130,'#c8f7a8',pl(t,h),(0,1) if t<b else (.8,.6)),[star(960+sd*330,420,50*pl(t,b+.1)+.1) for sd in(-1,1)] if False else None)
@END('ما الذي ظننت أنك تعرفه؟','كيف أطبخ الأرز!')
def end(t,q,D):
    h=q(0,.55); env('room',t,3,light=(960,420,700*(.4+.6*on(t,h,.4)),'#c0b070',.95)); Fg(t,960,'think' if t<h else 'joy','think' if t<h else 'open',s=1.22); return lambda:(bulb(960,150,1.1,1,0,pl(t,h)),ti('؟',1350,420,260,pl(t,.1,h)))
def TH(t):
    fig(t,NB,x=560,y=1310,s=1.95,mood='smug',look=.3,shadow=False,la=(40,-95),ra=(40,-95)); 
    with T(1400,650,.06): R(-260,-300,520,640,'#fffdf4',12,10,sh=(-14,-12)); TX('٣',0,-110,240,'#d8263c'); L([(-120,10),(120,10)],14,'#d8263c'); TX('٢٠',0,140,190,'#d8263c')
    big('أنا خبير!',900,145,250)
THC=('#fff4c8','#ffb83a','#d0602a','#34120c')
