from extra import *
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.6); env('street',t,D); Fg(t,640,'joy' if t<q(0,.6) else 'think' if t<s2 else 'happy','idle',look=.6,s=1.22,ra=(70,60),hk=('fist','open')); bill(900,650+8*math.sin(t*4),.85,.1); X0=(1150,1400,1650)
    return lambda:(ti('؟',1400,420,300,pl(t,q(0,.6),s2)),t>s2 and [cloudp([(1180,420,120),(1340,340,140),(1520,340,140),(1640,430,110),(1400,490,150)],WH,7),phonep(1240,420,.95,0,'#7ad0ff'),gift(1410,490,.9,'#ff4a6a',0,t),polaroid(1590,410,.8,.05,food_,1)],speech('لي!',640,210,150,'#fff2c0',pl(t,h),(0,1)))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; a=q(1,.25); b=q(1,.72)
    if t<s2: h=q(0,.5); env('lab',t,D); fig(t,RES,x=380,y=940,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); [Fg(t,x,'smile' if t<h+.15*i else 'joy','idle',who=crowd(w),s=1.05,look=-.4) for i,(x,w) in enumerate(((900,4),(1250,1),(1600,3)))]; return lambda:[bill(x,330,.9,.06*(i-1),pl(t,h+.15*i)) for i,x in enumerate((900,1250,1600))]
    env('split',t,D,z=(1,1)); Fg(t,400,'joy',who=crowd(4),look=.6,s=1.15); gift(720,900,1.2*pl(t,a)+.01,'#ff8a3d',0,t); Fg(t,1230,'joy',who=crowd(1),look=.7,s=1.1,ra=(70,30),hk=('fist','open')); Fg(t,1680,'wide' if t<b+.3 else 'joy','idle',who=crowd(3),look=-.7,s=1.1,to='open',k=on(t,b+.3,.25)); gift(lp(1400,1455,on(t,b,.4)),700,.95*pl(t,b-.3)+.01,'#9a6bff',0,t); return lambda:(chip('لنفسه',480,170,110,'#a0203a',pl(t,a)),chip('لغيره',1440,170,110,'#35a06a',pl(t,b)))
@scene('res')
def res(t,q,D):
    h=q(0,.65); env('ny',t,D,light=(960,560,900,'#8a7a6a',.95)); g1=.45*eo(PC(t,.3,1.)); g2=.45*eo(PC(t,.3,1.))+.48*eo(PC(t,h,h+.7)); Fg(t,380,'neutral' if t>h else 'smile',who=crowd(4),look=.5,s=1.15); Fg(t,1540,'smile' if t<h else 'joy','idle',who=crowd(1),look=-.5,s=1.15,to='up',k=on(t,h,.3)); board(960,540,760,700,1); meter(790,810,470,g1,'#5ab0ff','لنفسه',84); meter(1130,810,470,g2,'#ffb02a','لغيره',84); return lambda:(ti('السعادة',960,265,110,pl(t,.3)),heartp(960,560,1.2*pl(t,h+.5)+.01))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; a=q(0,.6); h=q(1,.5)
    if t<s2: env('room',t,D); k=eio(PC(t,a,a+.7)); phonep(1300,600,2.3,.06,mix('#7af0ff','#5d6886',k)); k<.5 and [star(1300+300*math.cos(i*1.05+t),580+300*math.sin(i*1.05+t),30) for i in range(6)]; Fg(t,620,'joy' if t<a else 'bored','idle',look=.6,s=1.2); return lambda:(ti('جديد!',1300,190,130,pl(t,.1,a)),ti('عادي...',1300,190,130,pl(t,a),('#e8ecf8','#97a2c0')))
    env('ny',t,D,light=(960,560,760,'#a07a6a',.95)); heartp(960,560,5.6*(1+.03*math.sin(t*6))); bust(960,680,1.5,crowd(3),t,'smile' if t<h else 'joy'); return lambda:ti('تبقى معك!',960,150,140,pl(t,h),FG)
@scene('small')
def small(t,q,D):
    h=q(0,.6); env('study',t,D); Fg(t,560,'happy','idle',look=.7,s=1.18,ra=(70,30),hk=('fist','open')); Fg(t,1360,'tired' if t<h else 'joy','idle',who=crowd(4),look=-.7,s=1.18,to='open',k=on(t,h+.2,.3)); cup(lp(790,1165,eio(PC(t,h-.2,h+.3))),720,1.25,'#ff8a3d',t); return lambda:(rule(t,1),speech('لك!',560,220,120,WH,pl(t,h-.2),(0,1)))
@scene('see')
def see(t,q,D):
    h=q(0,.55); env('stage',t,D,glow=(1250,560,420,'#6a5a18',on(t,h,.4))); Fg(t,420,'smile' if t<h else 'joy','idle',look=.7,s=1.18); bust(1250,900,2.6,crowd(4),t,'smile' if t<h else 'joy'); return lambda:(gtitle('٢',160,150,200,pl(t,.25)),[star(1250+430*math.cos(a),520+330*math.sin(a),40*pl(t,h+.06*i)+.1) for i,a in enumerate((-2.9,-2.3,-.8,-.2))])
@scene('free')
def free(t,q,D):
    h=q(0,.62); env('river',t,D); Fg(t,620,'think' if t<h else 'joy','open' if t<h else 'idle',look=.6,s=1.18,to='up',k=on(t,h,.3)); Fg(t,1240,'sad' if t<h else 'joy','idle',who=crowd(1),look=-.6,s=.85,to='up',k=on(t,h+.1,.3)); b=(t*1.0)%1; t>h and EL(lp(760,1120,b if int(t)%2 else 1-b),520-170*math.sin(math.pi*b),54,54,'#ff6b9d',8); return lambda:(gtitle('٣',200,170,200,pl(t,.25)),clockf(1540,400,120,3,40*PC(t,h,D),pl(t,h)))
@END('أجمل هدية أعطيتها؟','حضن لأمي!')
def end(t,q,D):
    h=q(0,.55); env('theatre',t,3,light=(960,560,760,'#c0a070',.95)); GL.radial(960,640,420,'#8a5a2a',on(t,h,.5)); Fg(t,960,'smile' if t<h else 'joy','open',s=1.28); heartp(960,620+4*math.sin(t*6),.5*pl(t,h)+.01); return lambda:([bill(x,y+10*math.sin(t*3+x),.5,r,pl(t,.1+.1*i,h)) for i,(x,y,r) in enumerate(((560,420,-.2),(1360,420,.2),(480,660,.1),(1440,660,-.1)))],ti('أنت غني!',960,160,170,pl(t,h),FG))
def TH(t):
    bill(1400,560,2.4,.08); fig(t,x=520,y=1310,s=1.95,mood='think',look=.8,shadow=False,la=(9,7),ra=(34,-150)); big('ماذا ستشتري؟',900,150,230); chip('الجواب يفاجئك',1400,930,110,'#d8263c')
THC=('#e4ffe0','#6ad07a','#1f7a5a','#08282a')
