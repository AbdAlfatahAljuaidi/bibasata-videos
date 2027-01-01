from extra import *
def tears(t,x,y,s=1,n=3): [EL(x+sd*(70+18*u)*s,y+(12+150*u)*s,13*s,19*s,'#7ad0ff',4,a=1-u*.6) for sd in(-1,1) for u in [((t*1.1+i/n)%1) for i in range(n)]]
def wrap(x,y,s,n,t):
    with T(x,y,0,s):
        R(-330,-230,660,460,'#d8eeff',9,18,sh=(-12,-10))
        for i in range(24):
            xx=-262+105*(i%6); yy=-160+107*(i//6)
            if (i*7)%24<n: L(ell(xx,yy,34,34,a0=.2,a1=5.9,n=10),5,'#8ab0d0',sm=True); L([(xx-14,yy-10),(xx+12,yy+12)],5,'#8ab0d0')
            else: EL(xx,yy,42,42,rad(xx-12,yy-14,56,WH,'#a8d8ff'),6)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.55); env('study',t,D,shake=h if t>s2 else None); baby(1270,935,1.15*(1+.015*math.sin(t*6)),t); Fg(t,560,'joy' if t<s2 else 'think' if t<h else 'shock','open' if t<s2 else 'idle',look=.7,s=1.22,to='cover',k=on(t,h,.2) if t>s2 else 0); return lambda:(speech('سآكل خدك!',640,210,120,'#ffe0ea',pl(t,q(0,.5),s2),(-.1,1)),[heartp(1040+440*i,360+12*math.sin(t*4+i),.7*pl(t,.3+.1*i,h)+.01) for i in range(2)],ti('ماذا قلت؟!',600,190,150,pl(t,h),FR))
@scene('ok')
def ok(t,q,D):
    h=q(0,.55); env('stage',t,D); Fg(t,620,'worry' if t<h else 'joy','idle',s=1.25,look=.4,to='up',k=on(t,h,.3)); return lambda:(chip('شرير؟',1330,480,160,'#a0203a',pl(t,.2)),X_(t,1330,480,170,h,36),ti('طبيعي!',1330,760,140,pl(t,h+.25),FG))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; a=q(0,.3); h=q(1,.35); c=q(1,.8); env('stage',t,D,shake=q(0,.85) if t<s2 else None); u=.1+.9*eio(PC(t,a,q(0,.9))) if t<s2 else lp(1.,.5,eio(PC(t,c,c+.5))); brainguy(560,935,1.3,t,('happy' if u<.6 else 'joy') if t<h or t<s2 else ('det' if t<c else 'smile'),.6,la=(110,30) if u>.9 else (35,30),ra=(110,30) if u>.9 else (35,30)); meter(1400,820,560,u,'#ff6b9d' if u>.55 else '#35c46a','المشاعر',90); t<s2 and baby(1020,935,.55,t); return lambda:(ti('ممتلئ!',1400,180,130,pl(t,q(0,.88),s2+.3),FR),speech('سأعضّه!',560,240,120,'#ffd0c8',pl(t,h,c),(0,1)),ti('هدوء',560,240,150,pl(t,c+.15),FG))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.5); env('lab',t,D)
    if t<s2: fig(t,RES,x=300,y=940,s=1.1,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); Fg(t,820,'smile','idle',who=crowd(3),look=.6,s=1.12,ra=(60,30)); polaroid(1270,430,1.9,.04,lambda:catp(0,80,.42,t),pl(t,q(0,.3))); wrap(1290,800,.5,0,t); return lambda:chip('فقاعات',1620,800,84,'#2f7fe0',pl(t,q(0,.75)))
    Fg(t,330,'joy',who=crowd(3),look=.6,s=1.12,ra=(70+14*math.sin(t*16),30)); n=int(20*PC(t,h-.4,D)); [ev('pop',h-.4+(D-h+.4)/12*i) for i in range(12)]; wrap(1050,500,1.25,n,t); catp(1690,930,.8,t,-.5,mood='happy'); return lambda:(ti('طق! طق!',300,230,110,pl(t,h),FR),chip(ar(n),1640,330,130,'#d8263c',pl(t,s2+.1)))
@scene('same')
def same(t,q,D):
    h=q(0,.4); env('theatre',t,D,light=(960,520,720,'#c0a070',.95)); Fg(t,960,'joy','up',s=1.28); trophy(1340,900,1.7); t>h and tears(t,960,455,1.2); return lambda:(ti('دموع الفرح!',960,160,160,pl(t,h),('#dff4ff','#5ab0ff')),boomc(t,.2,960,360))
@scene('calm')
def calm(t,q,D):
    h=q(0,.55); env('river',t,D); baby(1400,935,1.05,t); Fg(t,460,'happy' if t<h else 'joy','idle',look=.7,s=1.2,to='wave',k=on(t,h,.25)); return lambda:(speech('أهلاً يا صغير!',560,210,96,WH,pl(t,h),(-.2,1)),V_(t,930,520,1.4,q(0,.8)))
@END('ألطف شيء رأيته؟','قطة تعطس!')
def end(t,q,D):
    h=q(0,.45); env('room',t,3,light=(960,560,860,'#a07a6a',.95)); Fg(t,700,'smile' if t<h else 'joy','open',look=.5,s=1.22); baby(1260,935,.85,t); return lambda:([heartp(980+230*math.cos(i*1.1-2.7),360+150*math.sin(i*1.1-2.7),.8*pl(t,h+.1*i)+.01) for i in range(4)],)
def TH(t):
    baby(1390,1090,1.7,t); fig(t,x=470,y=1310,s=1.9,mood='joy',look=.8,shadow=False,la=(70,85),ra=(70,85),hk=('open','open')); big('أريد أن آكله!',880,145,225)
THC=('#ffeaf2','#ff9ac0','#c0407a','#300a2c')
