from kit import *
def jar(x,y,s,c,k=1,lab=None):
    if k<=.01: return
    with T(x,y,0,s*k): R(-44,-96,88,96,lin(-44,0,44,0,lite(c,.35),c,dark(c,.12)),6,16,sh=(-6,-4)); R(-40,-120,80,28,'#ffd84a',6,6); R(-30,-66,60,38,WH,4,5); EL(0,-47,10,9,c,0)
def table(y=720,x0=250,x1=1670): R(x0,y,x1-x0,44,'#c98552',9,8,sh=(0,-10)); R(x0+30,y+44,x1-x0-60,190,'#f4e8ff',7,6); [P([(x0+30+110*i,y+44),(x0+85+110*i,y+44),(x0+85+110*i,y+234),(x0+30+110*i,y+234)],'#e9a0c8',0,amp=0) for i in range(int((x1-x0-60)/110)+1) if x0+85+110*i<x1-30]
def couch(x,y,s,c='#7a6bd0'):
    with T(x,y,0,s): R(-300,-300,600,230,lin(0,-300,0,-70,lite(c,.15),dark(c,.15)),9,50,sh=(-14,-10)); R(-340,-190,120,190,lite(c,.05),9,36,sh=(-10,-8)); R(220,-190,120,190,lite(c,.05),9,36,sh=(-10,-8)); R(-230,-120,460,110,lite(c,.2),8,24,sh=(-10,-10))
def poster(x,y,i,k=1,s=1.):
    if k<=.01: return
    with T(x,y,0,k*s): R(-70,-96,140,192,lin(0,-96,0,96,lite(CO[i%8],.2),dark(CO[i%8],.3)),7,10,sh=(-6,-6)); [lambda:star(0,-10,44),lambda:heartp(0,-6,.45),lambda:(EL(0,-14,40,40,WH,5),EL(-12,-20,7,9,K,0),EL(12,-20,7,9,K,0)),lambda:P([(-50,40),(0,-50),(50,40)],'#ffe08a',5),lambda:EL(0,-10,40,40,'#ffcf3f',5)][i%5](); L([(-44,66),(44,66)],9,WH)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; s3=q(2)-.1; env('room',t,D,light=(960,560,900,'#5a5a8a',.9)); 
    if t<s3:
        off=(t*60 if t<s2 else (t-s2)*520)%340
        board(1220,420,980,560,pl(t,.1),lambda:[poster(-560+170*((i%7))+0,-300+0+210*(i//7)+0-(off%210)+30,i*3+int(off//210)+i//7,1,.92) for i in range(28)] and None,'#1a1430') if False else None
        R(700,120,1060,600,'#1a1430',12,26,sh=(-16,-14))
        with clip(rr(716,136,1028,568,18)): rect(716,136,1028,568,'#2a1f5c'); [poster(800+170*(i%6),110+215*(i//6)-off%215+60,(i%6)*3+(i//6)*2+int(off//215)) for i in range(30)]
        couch(430,985,1.05); Fg(t,430,'happy' if t<s2 else 'tired','idle',look=.7,y=930,s=1.05,to='holdR',k=1); return lambda:(clockf(430,250,120,8+PC(t,s2,s3),60*PC(t,s2,s3),pl(t,s2+.1)),ti('فيلم واحد فقط',1230,840,120,pl(t,.5,s2)),ti('بعد ساعة...',1230,840,140,pl(t,s2+.3),FR))
    env('stage',t-s3,2,shake=q(2,.6)); 
    with T(960,760,0,2.6): EL(0,30,130,30,'#e8ecf8',5); 
    with T(960,790,0,3.2): food_()
    with T(960,672): eyes(110,'sad',t,0,.3,'#f0a04a')
    [star(x,y+(t*90+x)%400,14,'#dff4ff',3,t) for x,y in((520,200),(700,320),(1230,240),(1420,360),(1580,180),(360,340))]; ev('sad',q(2,.5)); return lambda:ti('بارد!',960,150,200,pl(t,q(2,.55)),('#dff4ff','#4db6ff'))
@scene('many')
def many(t,q,D):
    s2=q(1)-.1; env('stage',t,D,shake=q(1,.5)); n=3 if t<q(0,.4) else 8 if t<s2 else 14
    x0=960; brainguy(x0,935,1.35,t,'joy' if t<s2 else 'tired' if t<q(1,.5) else 'dead',0,la=(35,30),ra=(35,30))
    r=np.random.RandomState(3)
    for i in range(14):
        a=math.pi*(1.02+.96*i/13); ap=.3+.12*i if i<8 else s2+.08*(i-8); k=pl(t,ap); d=lp(1,.74,eio(on(t,s2,1.5))); poster(x0+800*d*math.cos(a),800+610*d*math.sin(a)+10*math.sin(t*3+i),i*3,k,.95)
    return lambda:(ti('خيارات كثيرة!',960,520,130,pl(t,q(0,.5),s2)) if False else None,ti('تعب!',960,150,190,pl(t,q(1,.5)),FR))
def shop(t,D,n,shake=None): env('lab',t,D,light=(960,520,900,'#6a6040',.9),shake=shake)
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; shop(t,D,24); g_=PC(t,s2+.1,D-.1)
    for i,x in enumerate((300,620,1300,1620)):
        go=i!=1; d=(1 if i>1 else -1); xx=x+d*900*ei(max(0,g_*1.25-.15*i))*(t>s2)*go; mv=t>s2+.15*i+.1 and go; Fg(t,xx,'wide' if t<s2 else 'worry' if go else 'smile','idle',who=crowd((4,1,6,3)[i]),s=1.0,y=790,look=.5*(1 if x<960 else -1) if t<s2 else d,**(gait(abs(xx-x),d) if mv and abs(xx-x)<880 else {}))
    table(); [jar(330+115*(i%12),720 if i>=12 else 610,.98 if i>=12 else .86,CO[(i*5)%8],pl(t,.35+.07*i,snd='click')) for i in range(24)] if True else None
    return lambda:(ti('٢٤ نوعاً!',960,170,200,pl(t,q(0,.5),s2)),ti('كثيرون شاهدوا',960,130,120,pl(t,s2+.1,q(1,.5))),ti('قليلون اشتروا!',960,150,170,pl(t,q(1,.55)),FR))
@scene('six')
def six(t,q,D):
    h=q(0,.55); shop(t,D,6,h)
    for i,x in enumerate((300,620,1300,1620)): Fg(t,x,'smile' if t<h else 'joy','idle',who=crowd((4,1,6,3)[i]),s=1.0,y=790-jump(t+.2*i,h,26),look=.4*(1 if x<960 else -1),to='up',k=on(t,h+.1*i,.25)); 
    table(); [jar(510+180*i,720,1.35,CO[(i*5)%8],pl(t,.3+.12*i)) for i in range(6)]
    if t>h: [jar(*(lambda h_:(h_[0],h_[1]+20))(handpos(x,790-jump(t+.2*i,h,26),1.0,125,30,1)),.8,CO[(i*5+2)%8]) for i,x in enumerate((300,620,1300,1620))]
    return lambda:(ti('٦ أنواع فقط',960,160,180,pl(t,.5,h)),ti('اشتروا أكثر!',960,150,190,pl(t,h),FG),boomc(t,h,960,420))
@scene('fear')
def fear(t,q,D):
    h=q(0,.5); env('split',t,D,z=(1,1)); poster(480,520,0,1,2.5); poster(1440,520,4,1,2.5); l=math.sin(t*4); Fg(t,960,'worry','open',look=.9*(1 if l>0 else -1),s=1.2,tilt=.08*l); return lambda:(ti('هذا؟',480,170,170,pl(t,.4)),ti('أم هذا؟',1440,170,170,pl(t,.9)),speech('ماذا لو...؟',960,235,92,WH,pl(t,h),(0,1)))
@scene('three')
def three(t,q,D):
    h=q(0,.55); env('stage',t,D); k=ei(on(t,h-.1,.5)); ev('whoosh',h-.1)
    for i in range(9):
        keep=i in(1,4,7); x=280+170*i; y=520; 
        if keep: j=(1,4,7).index(i); xx=lp(x,560+400*j,eio(on(t,h,.5))); poster(xx,y,i*3,1,lp(1,1.9,eio(on(t,h,.5))))
        else: poster(x,y+900*k,i*3,1 if k<1 else 0)
    return lambda:(rule(t,1),[V_(t,560+400*j,820,1.1,h+.5+.2*j) for j in range(3)],ti('ثلاثة فقط',960,170,170,pl(t,h+.3),FG))
@scene('timer')
def timer(t,q,D):
    env('study',t,D); a=PC(t,.6,D-.5); Fg(t,560,'det' if a<.95 else 'joy','think',look=.7,s=1.15,to='ptR',k=on(t,D-.7,.2)); poster(1080,600,3,1,1.4); poster(1080,600,3,1,1.4)
    [ev('click',.6+.4*i) for i in range(8)]
    return lambda:(rule(t,2),clockf(1420,470,230,0,60*(1-a)+0,pl(t,.25)),chip('دقيقتان',1420,780,100,'#f2604c',pl(t,q(0,.3))),V_(t,1080,330,1.4,D-.6))
@scene('good')
def good(t,q,D):
    h=q(0,.55); env('river',t,D,glow=(1700,140,300,'#4a4010',.8)); star(1400,280+10*math.sin(t*2),120,'#ffe98a',8,.1*math.sin(t)); 
    Fg(t,560,'happy' if t<h else 'joy','up' if t<h else 'holdR',look=.6,s=1.15); hp=handpos(560,940,1.15,35,60); t>=h and star(hp[0]+20,hp[1]-60,70,'#ffcf3f',7,.1)
    return lambda:(rule(t,3),chip('المثالي (بعيد جداً)',1400,480,72,'#5d6886',pl(t,q(0,.6))),chip('الجيد',640,300,90,'#35a06a',pl(t,q(0,.32))),X_(t,1400,280,110,q(0,.8)))
@END('أصعب اختيار؟','ماذا آكل اليوم!')
def end(t,q,D):
    h=q(0,.5); env('ny',t,3,light=(960,560,700,'#7a6a70',.9)) if False else env('stage',t,3,shake=h); poster(1180,560,0,1,2.0); Fg(t,720,'happy' if t<h else 'joy','ptR',look=.7,s=1.2); return lambda:(chip('ابدأ!',1180,820,130,'#35a06a',pl(t,h)),ti('أفضل اختيار',960,150,170,pl(t,.4)),boomc(t,h,1180,520))
def TH(t):
    [poster(150+230*i,250+30*math.sin(i*2),i*3,1,1.45) for i in range(8)]; [poster(150+230*i,560+30*math.cos(i*2),i*3+7,1,1.45) for i in range(8) if i not in(3,4)]; fig(t,x=960,y=1290,s=1.75,mood='tired',shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); big('لماذا لا تختار؟',960,960,215)
THC=('#ffd0e8','#d84a9a','#5a1f8a','#170a40')
