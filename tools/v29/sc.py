from kit import *
def zzq(x,y,s,rot=0,c='#ffd84a'): TX('؟',x,y,s,c,'#ff9d1c','L',10,K,rot=rot)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.6)
    if t<s2:
        b=q(0,.6); env('hall',t,D,light=(960,560,900,'#5a5050',.8)); Fg(t,1440,'smile','ptL',who=dict(RES),look=-.6,s=1.15); Fg(t,560,'happy' if t<b else 'worry','idle',look=.7,s=1.2,to='wave',k=on(t,.2,.25)*(1-on(t,b,.3))); return lambda:(speech('...',600,240,130,WH,pl(t,b),(0,1)),ti('سكت!',980,220,150,pl(t,b+.2),FR))
    env('room',t-s2,3); Fg(t,700,'sad','head' if t>h else 'think',look=.4,s=1.2); return lambda:(cal(1380,470,1.7,'بعد','سنة','#7a4fd8',pl(t,s2+.05)),ti('ليتني سألت!',800,170,160,pl(t,h),FR))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.5); env('lab',t,D)
    if t<s2: fig(t,RES,x=400,y=940,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); [Fg(t,x,'think','think',who=crowd(w),s=1.05,look=-.4) for x,w in((980,4),(1310,1),(1640,3))]; return lambda:speech('على ماذا تندم؟',520,210,96,WH,pl(t,q(0,.35)),(-.1,1))
    Fg(t,340,'worry',who=crowd(4),look=.6,s=1.1); g1=.35*eo(PC(t,s2+.2,s2+.9)); g2=.85*eo(PC(t,h,h+.8)); board(1080,510,1000,680,pl(t,s2+.05)); meter(850,800,470,g1,'#5ab0ff','فعلته',84); meter(1320,800,470,g2,'#ff5a4a','لم أفعله',84); return lambda:ti('الندم',1080,250,100,pl(t,s2+.25))
@scene('fail')
def fail(t,q,D):
    b=q(0,.42); c=q(0,.78); env('river',t,D,shake=b); m='happy' if t<b else 'sad' if t<c else 'joy'; k=on(t,b,.25)*(1-on(t,c,.3)); bike(960+0,935,1.6,t if t<b else 0); Fg(t,560,m,'idle',look=.6,s=1.2,to='up' if t>c else 'head',k=k if t<c else on(t,c,.3)); return lambda:(ti('أوووه!',620,210,150,pl(t,b,c),FR),ti('تعلمت!',620,210,170,pl(t,c),FG),bulb(1480,420,1.5,1,0,pl(t,c)))
@scene('never')
def never(t,q,D):
    h=q(0,.4); env('stage',t,D); brainguy(960,935,1.45,t,'worry' if t<h else 'sad',0,la=(35,30),ra=(35,30)); [zzq(960+560*math.cos(t*.9+i*1.05),470+190*math.sin(t*.9+i*1.05),190*pl(t,h+.12*i) or 1,.2*math.sin(t*3+i)) for i in range(6) if t>h+.12*i+.05]; return lambda:ti('ماذا لو؟',960,170,150,pl(t,h+.3),FR)
@scene('future')
def future(t,q,D):
    h=q(0,.7); env('study',t,D); OLD=dict(HERO,hc='#c8d0e8',skin='#fff4e8'); Fg(t,520,'think','think',look=.7,s=1.18); portal(1330,560,1.35,t); fig(t,OLD,x=1330,y=850,s=.95,mood='smile' if t<h else 'think',look=-.6,shadow=False,la=(9,7),ra=(9,7)); return lambda:(rule(t,1),chip('بعد ١٠ سنوات',1330,200,96,'#7a4fd8',pl(t,q(0,.2))),speech('هل ستندم؟',680,190,100,'#fff2c0',pl(t,h),(.8,.6)))
@scene('small')
def small(t,q,D):
    h=q(0,.45); env('river',t,D); [R(900+170*i,935-90*(i+1),180,90*(i+1),mix('#8fd46a','#2f9a6a',i/4),8,4) for i in range(5)]; k=eio(PC(t,h,h+.5)); Fg(t,lp(560,985,k),'det' if t<h else 'joy','idle',look=.7,s=1.0,y=935-90*k-60*math.sin(math.pi*k),to='up',k=on(t,h+.5,.25)); return lambda:(gtitle('٢',200,170,220,pl(t,.25)),ti('خطوة صغيرة',760,230,130,pl(t,h),FG))
@scene('today')
def today(t,q,D):
    h=q(0,.62); env('street',t,D); Fg(t,480,'det' if t<h else 'joy','ptR',look=.7,s=1.18); return lambda:(rule(t,3),cal(960,520,1.6,'اليوم','✓' if False else ar(1),'#35a06a',pl(t,.3)),cal(1400,520,1.6,'غداً',ar(2),'#8a93b0',pl(t,.45)),X_(t,1400,520,170,h,38),V_(t,960,800,1.3,q(0,.3)))
@END('ماذا تتمنى أن تجرب؟','أتعلم السباحة!')
def end(t,q,D):
    a=q(0,.35); h=q(0,.8); env('split',t,3); Fg(t,480,'happy' if t<a else 'joy','idle',s=1.18,to='open',k=on(t,a,.3)); Fg(t,1440,'worry' if t<h else 'sad','idle',s=1.18); return lambda:(chip('جرّبت',480,130,110,'#35a06a',pl(t,.1)),chip('خفت',1440,130,110,'#5d6886',pl(t,q(0,.5))),ti('قصة!',480,285,120,pl(t,a),FG),ti('ندم...',1440,285,120,pl(t,h),('#e8ecf8','#97a2c0')))
def TH(t):
    [zzq(x,y,z,r) for x,y,z,r in((1180,520,260,-.2),(1640,460,330,.15),(1420,840,300,.05))]; fig(t,x=560,y=1310,s=2.0,mood='sad',look=.7,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); big('ليتني جرّبت!',900,150,235)
THC=('#e0e8ff','#7a9af8','#3a3ab0','#120c40')
