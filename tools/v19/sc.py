from kit import *
def letter(x,y,s,rot=0,o=0,c='#fff6e0'):
    if s<=.01: return
    with T(x,y,rot,s): 
        o>0 and R(-100,-60-120*o,200,140,WH,5,4); o>.5 and heartp(0,-110,.5)
        R(-130,-80,260,170,c,8,8,sh=(-10,-8)); L([(-126,-74),(0,20),(126,-74)],7); EL(0,20,24,24,'#ff4a6a',6)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.6); env('river',t,D,glow=(1680,140,300,'#4a4010',.8)) if t<s2 else env('room',t,D,light=(960,560,760,'#8a7a6a',.95))
    if t<s2: u=eio(PC(t,.3,s2-.3)); Fg(t,1240,'joy',who=FR1,look=-.6,s=1.18,la=(88,4),hk=('open','fist')); Fg(t,700,'sad' if u<.5 else 'happy',look=.6,s=1.18,ra=(88,4),hk=('fist','open')); return lambda:(heartp(970,330,1.3*pl(t,q(0,.5))),)
    Fg(t,620,'worry' if t<h else 'sad','think',look=.6,s=1.18); polaroid(1280,450,2.3,.05,lambda:(bust(-34,60,.42,HERO,0,'joy'),bust(36,60,.42,FR1,0,'joy')),1); return lambda:ti('شكراً؟',620,180,170,pl(t,h),('#e8ecf8','#97a2c0'))
@scene('why')
def why(t,q,D):
    h=q(0,.6); env('stage',t,D,shake=h,floor=('#a83a6a','#5a1a4a')); Fg(t,560,'worry','cover' if t>h else 'think',look=.4,s=1.2); brainguy(1300,935,1.15,t,'scared' if t>h else 'worry',-.5,la=(110,30),ra=(110,30)); return lambda:(ti('محرج!',1300,190,190,pl(t,h),FR),)
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; s3=q(2)-.1; env('lab',t,D,shake=None)
    if t<s3:
        for i,x in enumerate((420,960,1500)): Fg(t,x,'smile' if t<s2 else 'worry','read',who=(crowd(4),crowd(1),crowd(6))[i],s=1.08,ly=.6); letter(x,740,.85*max(.01,pl(t,.4+.2*i)),0)
        return lambda:([ti('محرج...',x,250,110,pl(t,q(1,.5)+.15*i),('#e8ecf8','#97a2c0')) for i,x in enumerate((420,960,1500))],)
    h=q(2,.55); 
    for i,x in enumerate((420,960,1500)): Fg(t,x,'happy' if t<h else 'joy','holdR',who=(crowd(3),FR1,crowd(2))[i],s=1.08,y=940-jump(t+.2*i,h,22)); hp=handpos(x,940-jump(t+.2*i,h,22),1.08,35,60); letter(hp[0]+10,hp[1]-60,.6,.1,eio(PC(t,s3+.2,h)))
    return lambda:([heartp(x,300+14*math.sin(t*4+x),1.0*pl(t,h+.12*i)) for i,x in enumerate((420,960,1500))],ti('سعيد جداً!',960,110,130,pl(t,h),FG),boomc(t,h,960,420))
@scene('both')
def both(t,q,D):
    h=q(0,.55); env('ny',t,D,light=(960,560,800,'#7a6a70',.9)); Fg(t,600,'happy' if t<h else 'joy','idle',look=.6,s=1.18,to='up',k=on(t,h,.25)); Fg(t,1320,'joy','up',who=FR1,look=-.6,s=1.18); u=(t*.8)%1; return lambda:([heartp(lp(700,1220,(u+i/3)%1),360-140*math.sin(math.pi*((u+i/3)%1)),.7) for i in range(3)],batteryp(600,220,1.2,lp(.2,1,PC(t,h,D-.2))),batteryp(1320,220,1.2,1))
@scene('one')
def one(t,q,D):
    h=q(0,.55); env('stage',t,D); X0=(330,650,970,1290,1610); [Fg(t,x,'smile' if i!=3 or t<h else 'joy','idle',who=crowd((4,1,6,3,2)[i]),s=1.0,to='up',k=on(t,h,.25)*(i==3)) for i,x in enumerate(X0)]; GL.radial(1290,600,300,'#6a5a18',on(t,h,.3)); return lambda:(gtitle('١',1720,150,220,pl(t,.25)),heartp(1290,260,1.1*pl(t,h)))
@scene('say')
def say(t,q,D):
    s2=q(1)-.1; env('desk',t,D); fig(t,x=420,y=1010,s=1.2,legs=False,shadow=False,mood='happy' if t<s2 else 'joy',look=.7,ly=.3,ra=(60,40)); desk(850); a=q(1,.05); e=q(1,.95); page(1170,500,860,680,.02,pl(t,.15,snd='paper'),[('شكراً، لأنك',PC(t,a,lp(a,e,.5))),('وقفت معي',PC(t,lp(a,e,.5),e))],'رسالة شكر',104); return lambda:(gtitle('٢',1760,150,200,pl(t,.25)),heartp(1170,740,1.1*pl(t,q(1,.95))))
@scene('send')
def send(t,q,D):
    h=q(0,.5); env('street',t,D); Fg(t,480,'det' if t<h else 'joy','holdR' if t<h else 'up',look=.7,s=1.18); u=PC(t,h,h+1.1); ev('whoosh',h); hp=handpos(480,940,1.18,35,60); letter(lp(hp[0],1980,u),lp(hp[1]-60,240,eio(u)),.8,-.3*u) if u<1 else None; t<h and None
    return lambda:(rule(t,3),ti('أرسِل!',1100,520,220,pl(t,h),FG))
@END('لمن تقول شكراً؟','لأمي، ولمعلمي')
def end(t,q,D):
    h=q(0,.55); env('stage',t,3,glow=(960,560,420,'#4a1a2a',.8)); Fg(t,960,'happy' if t<h else 'joy',who=FR1,s=1.25,la=(35,-60),ra=(35,-60)); letter(960,700,.9); return lambda:([heartp(960+330*math.cos(i*1.05+t*.8),480+190*math.sin(i*1.05+t*.8),.6*pl(t,h+.08*i)) for i in range(6)],ti('تبقى سنين',960,140,170,pl(t,h)))
def TH(t):
    letter(1380,760,2.5,.08,1); fig(t,x=520,y=1310,s=1.95,mood='worry',look=.8,shadow=False,la=(42,158),ra=(42,158),hk=('open','open')); big('لم تقل شكراً!',720,150,215)
THC=('#ffe0f0','#ff6aa0','#a0206a','#280a30')
