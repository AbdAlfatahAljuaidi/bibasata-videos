from kit import *
def lift(x,y,s,t,n,o=0):
    with T(x,y,0,s):
        R(-230,-640,460,640,'#5d6886',10,8,sh=(-14,-8)); rect(-196,-600,392,600,'#2a2f4a'); w=196*(1-o)
        for sd in(-1,1): x0=-196 if sd<0 else 196-w; R(x0,-600,w,600,lin(-196,0,196,0,'#c8d2e8','#8a98b8'),7,2)
        R(-90,-730,180,74,'#1a1430',8,14); TX(n,0,-695,62,'#ff8a5a'); 
    EL(x+300*s,y-330*s,26,26,'#ffcf3f' if int(t*2)%2 else '#ff8a3d',7)
def belt(t,y=760,k=1):
    R(860,y,1200,60,'#3a3f5a',9,20); [EL(900+100*i,y+62,24,24,'#8a93b0',6) for i in range(11)]
    if k: [bagp(900+((i*260+t*170)%1200),y,.8,CO[(i*3)%8]) for i in range(5)]
def bagp(x,y,s,c):
    with T(x,y,0,s): L([(-30,-150),(-30,-180),(30,-180),(30,-150)],12); R(-80,-150,160,146,c,8,18,sh=(-10,-8)); L([(-40,-146),(-40,-8)],6,dark(c,.25)); L([(40,-146),(40,-8)],6,dark(c,.25))
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; env('hall',t,D,light=(960,560,900,'#5a5050',.8)); n='٩' if t<s2 else '٨'; lift(1300,940,.98,t,n); web(560,440,.01) if False else None; tap=6*abs(math.sin(t*9)); Fg(t,640,'bored' if t<s2 else 'tired','hips' if t<s2 else 'open',look=.7,s=1.15,y=940-tap*(t<s2)); [ev('click',.4*i+.2) for i in range(int(D/.4))]
    return lambda:(clockf(270,280,130,3,(t*2)%60,pl(t,.3)),ti('ساعة كاملة؟!',800,130,130,pl(t,q(1,.45)),FR))
@scene('brain')
def brain(t,q,D):
    s2=q(1)-.1; sp=.9 if t<s2 else .9*(1-.85*PC(t,s2,D-.4)); env('stage',t,D); brainguy(520,935,1.3,t,'worry' if t<s2 else 'tired',.8,la=(35,30),ra=(35,30)); [ev('click',.5*i+.3) for i in range(int(D/.5))]; a=t*60 if t<s2 else s2*60+(1-math.exp(-1.4*(t-s2)))*40; clockf(1330,560,280,0,(a/6)%60,1); 
    return lambda:(ti('أطول... وأطول...',1330,150,140,pl(t,q(1,.55)),('#dff4ff','#4db6ff')),)
@scene('story')
def story(t,q,D):
    s2=q(1)-.1; env('lab',t,D,light=(960,520,900,'#6a6040',.9))
    if t<s2:
        belt(t,760,t>q(0,.7)); [Fg(t,x,'angry',who=crowd(w),s=1.0,look=.7,**({'la':(40,-95),'ra':(40,-95)})) for x,w in((230,4),(480,1),(720,6))]; return lambda:(chip('أين الحقائب؟!',470,230,100,'#d8443c',pl(t,q(0,.45))),chip('الأمتعة',1430,560,80,'#2f7fe0',1))
    u=eio(PC(t,q(1,.2),q(1,.9))); [Fg(t,150+130*i+90*(t-s2),'happy',who=crowd((4,1,6)[i]),s=.95,look=.7,**gait(90*(t-s2)+40*i,1,.95)) for i in range(3)]
    def over():
        R(260,300,1400,120,'#1a1430',10,40,sh=(-12,-10)); L([(300,360),(300+1290*u,360)],26,'#ffcf3f'); P([(300+1290*u,310),(300+1290*u+70,360),(300+1290*u,410)],'#ffcf3f',6); ti('طريق أطول!',960,190,150,pl(t,q(1,.6)))
        bagp(1560,760,.9,'#ff5a7a')
    return over
@scene('result')
def result(t,q,D):
    s2=q(1)-.1; env('lab',t,D,light=(960,520,900,'#6a6040',.9)); belt(t,760); m=t>s2; [Fg(t,x if m else x-120*(1-PC(t,0,1.2)),'happy' if not m else 'joy','idle',who=crowd(w),s=1.0,look=.6,to='up',k=on(t,s2+.1,.25),**(gait(120*PC(t,0,1.2),1,1.0) if t<1.2 else {})) for x,w in((230,4),(480,1),(720,6))]; return lambda:(chip('مشي أكثر',420,210,86,'#35a06a',pl(t,q(0,.3))),chip('انتظار أقل',960,210,86,'#2f7fe0',pl(t,q(0,.75))),ti('لا غضب!',1420,420,170,pl(t,q(1,.3)),FG),boomc(t,q(1,.3),960,420))
@scene('fill')
def fill(t,q,D):
    env('hall',t,D,light=(960,560,900,'#5a5050',.8)); lift(1330,940,.98,t,'٧'); Fg(t,640,'happy','read',s=1.2,ly=.8,look=.1); hp=940-1.2*170; book(640,hp-10,0,'#ff4a6a',1.7); return lambda:(rule(t,1),clockf(270,280,120,3,20*PC(t,.8,D),pl(t,.3)),chip('مرّ بسرعة!',640,250,100,'#35a06a',pl(t,q(0,.75))))
@scene('look')
def look(t,q,D):
    h=q(0,.55); env('stage',t,D); Fg(t,620,'worry' if t<h else 'smug','idle',look=.8 if t<h else -.8,s=1.2,la=(9,7) if t<h else (40,-95),ra=(9,7) if t<h else (40,-95)); clockf(1330,500,250,3,t*8,1); t>h and [None]; return lambda:(rule(t,2),X_(t,1330,500,210,h,40))
@scene('askt')
def askt(t,q,D):
    h=q(0,.5); env('hall',t,D,light=(960,560,900,'#5a5050',.8)); R(980,560,700,380,'#c98552',10,14,sh=(-12,-10)); Fg(t,1330,'smile',who=crowd(3),s=1.05,y=860,look=-.7); R(980,600,700,340,'#b0704a',9,14); Fg(t,560,'happy',look=.7,s=1.18,ra=(60,85),hk=('fist','open')); return lambda:(rule(t,3),speech('كم سأنتظر؟',520,230,100,WH,pl(t,h),(0,1)),speech('عشر دقائق',1330,230,100,'#c8f7a8',pl(t,h+.8),(0,1)))
@END('أطول انتظار؟','ساعتان في المطار!')
def end(t,q,D):
    h=q(0,.6); env('ny',t,3,light=(960,560,700,'#7a6a70',.9)); Fg(t,620,'neutral' if t<h else 'joy','idle',look=.6,s=1.18,to='up',k=on(t,h,.25)); clockf(1300,520,lp(260,150,back(on(t,h,.4))),3,15,1); return lambda:ti('أنت تختار!',960,150,170,pl(t,h),FG)
def TH(t):
    clockf(1420,640,370,3,58); fig(t,x=520,y=1310,s=1.95,mood='tired',look=.8,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); big('دقيقة = ساعة؟!',760,150,215)
THC=('#e0f0ff','#5a9af0','#2a3a9a','#0c1040')
