from kit import *
MOM=dict(crowd(5)); KIDS=(crowd(4),crowd(1))
def dog(x,y,s,t,mood='happy',c='#c88a52'):
    with T(x,y,0,s):
        a=18*math.sin(t*14); P([(120,-130),(190,-200+a),(206,-180+a),(136,-96)],c,8); [R(-90+60*i,-70,40,72,c,8,12) for i in range(4)]; EL(20,-120,130,72,c,8); EL(-110,-210,82,76,c,8); P([(-176,-260),(-206,-170),(-160,-190)],dark(c,.4),7,sm=True); P([(-50,-270),(-22,-180),(-66,-200)],dark(c,.4),7,sm=True); EL(-120,-182,40,30,'#f4dcc0',6); EL(-122,-198,16,11,K,0)
        for sd in(-1,1): EL(-112+sd*32,-232,9,13,K,0)
        L(base.Q((-140,-176),(-120,-158),(-100,-176)),6,sm=True); mood=='happy' and EL(-118,-150,12,18,'#ff7b87',5)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.35); env('study',t,D); a,b,c=q(0,.3),q(0,.58),q(0,.85); Fg(t,480,'happy' if t<c or t>s2 else 'think','idle',who=MOM,look=.7,s=1.2,to='wave',k=on(t,a,.2)*(t<s2)); Fg(t,1330,'smile' if t<b else 'wide' if t<s2 else 'bored','idle',look=-.6,s=1.08,to='hips',k=on(t,h,.25)); w='يا أحمد!' if t<b else 'يا سارة!' if t<c else 'يا...'; st=a if t<b else b if t<c else c; return lambda:(speech(w,560,190,120,WH,pl(t,st,s2),(-.1,1)),ti('أنا عمر!',1330,200,150,pl(t,h),FR))
@scene('no')
def no(t,q,D):
    h=q(0,.7); env('room',t,D,light=(960,560,760,'#8a7a6a',.95)); Fg(t,560,'think' if t<h else 'joy','think' if t<h else 'open',who=MOM,look=.5,s=1.2); Fg(t,1360,'worry' if t<h else 'happy',look=-.6,s=1.08); return lambda:(speech('هل نسيتني؟',1330,230,96,WH,pl(t,.15,h),(0,1)),ti('لا!',960,220,230,pl(t,h),FG),heartp(960,520,2.0*pl(t,h+.15)+.01))
@scene('box')
def box(t,q,D):
    s2=q(1)-.1; h=q(1,.62); env('stage',t,D); brainguy(500,935,1.1,t,'happy' if t<s2 else 'scared' if t<h else 'worry',.7,la=(35,30),ra=(88,4)); R(960,560,720,350,'#c98552',10,10,sh=(-14,-10)); R(960,560,720,60,'#a8653c',8,6); NM=(('عمر','#2f7fe0',1130),('سارة','#d8468a',1330),('أحمد','#35a06a',1530)); dr=[eo(PC(t,q(0,.35)+.2*i,q(0,.35)+.2*i+.35)) for i in range(3)]
    return lambda:([chip(n,x,lp(240,480,dr[i]) if not(i==1 and t>h) else lp(480,250,eo(PC(t,h,h+.3))),82,c,1 if dr[i]>.01 else 0,.05*(i-1)) for i,(n,c,x) in enumerate(NM)],TX('من أحبهم',1320,760,130,WH,st=11,sc=K),chip('بسرعة!',500,330,110,'#d8263c',pl(t,s2+.2,h)))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.65); 
    if t<s2: env('lab',t,D); fig(t,RES,x=330,y=940,s=1.12,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); [Fg(t,820+210*i,'smile','idle',who=crowd(i+1),s=.92,look=-.4,to='wave',k=on(t,q(0,.5)+.1*i,.2)) for i in range(5)]; return
    env('study',t,D,shake=h); Fg(t,420,'happy',  'idle',who=MOM,look=.7,s=1.18); dog(1530,935,1.15,t); Fg(t,1010,'think' if t<h else 'shock','idle',look=-.5,s=1.1); return lambda:(speech('يا بندق!',500,200,130,WH,pl(t,h-.35),(-.1,1)),ti('أنا؟!',1010,250,150,pl(t,h+.15),FR),chip('بندق',1470,480,80,'#a8653c',pl(t,s2+.2)))
@scene('love')
def love(t,q,D):
    h=q(0,.4); env('ny',t,D,light=(960,600,900,'#9a7a5a',.95)); R(330,330,1260,610,None,16,20,col='#ffcf8a'); [Fg(t,x,'joy','idle',who=w,s=z,to='open',k=on(t,h,.3)) for x,w,z in((560,MOM,1.12),(830,KIDS[0],.95),(1080,HERO,1.0),(1300,KIDS[1],.9))]; dog(1480,935,.62,t); return lambda:(P([(270,340),(960,60),(1650,340)],'#d8463c',12),TX('العائلة',960,250,110,WH,st=10,sc=K),[heartp(690+270*i,400+10*math.sin(t*4+i),.6*pl(t,h+.12*i)+.01) for i in range(3)])
@scene('smile')
def smile_(t,q,D):
    h=q(0,.6); env('study',t,D); Fg(t,480,'happy','idle',who=MOM,look=.7,s=1.18,to='wave',k=1); Fg(t,1300,'angry' if t<q(0,.4) else 'joy','hips' if t<q(0,.4) else 'idle',look=-.6,s=1.1); return lambda:(rule(t,1),speech('يا أحمد!',540,200,110,WH,pl(t,.15),(-.1,1)),speech('نعم يا أمي!',1270,250,100,'#c8f7a8',pl(t,h),(0,1)))
@scene('you')
def you(t,q,D):
    h=q(0,.82); a=q(0,.45); env('street',t,D); k=math.sin(math.pi*PC(t,a,h)); Fg(t,560,'worry' if t<a else 'smile' if t<h else 'joy','idle',look=.7,s=1.18+.04*k); Fg(t,1330,'smile' if t<h else 'joy','idle',who=crowd(1),look=-.6,s=1.12,to='wave',k=on(t,h,.25)); return lambda:(gtitle('٢',160,150,200,pl(t,.25)),chip('شهيق...',560,230,100,'#2f7fe0',pl(t,a,h)),speech('يا ليلى!',600,220,120,'#fff2c0',pl(t,h),(0,1)))
@END('بأي اسم تناديك؟','باسم القطة!')
def end(t,q,D):
    h=q(0,.55); env('room',t,3,light=(960,560,820,'#a07a6a',.95)); Fg(t,460,'happy' if t<h else 'joy','open',who=MOM,look=.6,s=1.2); heartp(1250,470+8*math.sin(t*4),4.3*pl(t,h)+.01); t>h+.15 and bust(1250,570,.95,HERO,t,'joy'); return
def TH(t):
    fig(t,MOM,x=520,y=1310,s=1.95,mood='joy',look=.8,shadow=False,la=(9,7),ra=(120,25),hk=('fist','open')); fig(t,x=1450,y=1310,s=1.75,mood='bored',look=-.6,shadow=False,la=(40,-95),ra=(40,-95)); big('ليس اسمي!',1000,150,245); chip('يا أحمد! يا سارة!',960,985,100,'#d8263c')
THC=('#fff0d8','#ffb870','#d8566a','#38102c')
