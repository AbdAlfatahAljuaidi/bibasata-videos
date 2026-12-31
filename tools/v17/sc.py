from kit import *
def chair(x,y,s,rot=.1,face=None,t=0,legs=3,c='#c98552'):
    with T(x,y,rot,s):
        for q_ in((-110,-120,-130,0),(100,-120,118,6),(-60,-130,-50,-26))[:legs]: L([(q_[0],q_[1]),(q_[2],q_[3])],32,K); L([(q_[0],q_[1]),(q_[2],q_[3])],18,dark(c,.15))
        R(-140,-160,280,44,c,9,8,sh=(0,-10)); [R(q_,-400,34,246,c,8,6) for q_ in(-130,96)]; [R(-120,-390+78*i,240,42,lite(c,.12),8,6) for i in range(3)]; [(L([(q_,-372),(q_+10,-392)],7,'#5a6090'),) for q_ in(-60,40)]
        if face:
            with T(0,-250): eyes(80,face,t,0,0,c); mouth(80,face,t,0,0)
def bird(x,y,s,c,t=0,ugly=0,rot=0):
    fl=.25*math.sin(t*6)
    with T(x,y,rot+ugly*.3,s): P([(-10,0),(110,-30-30*ugly),(60,46)],lite(c,.25),7); P([(-60,-20),(60,-20),(0,60)],c,7); P([(-60,-20),(-140,-70+30*ugly),(-96,-6)],dark(c,.1),7); P([(-20,-18),(40,-18),(20,-130-60*fl)],lite(c,.4),7); EL(-104,-44,7,7,K,0); ugly and L([(-20,0),(30,30),(0,40)],5)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; s3=q(2)-.1
    if t<s2: env('study',t,D); chair(1260,930,1.15,.02,None,t,int(1+2*PC(t,.2,s2))); a=50*math.sin(t*11); Fg(t,720,'det',look=.7,s=1.15,ra=(70,40+a)); hp=handpos(720,940,1.15,70,40+a); 
    if t<s2:
        with T(hp[0],hp[1],.5+a/90): R(-9,-90,18,100,'#a0703a',6,5); R(-44,-118,88,40,'#8a93b0',7,6)
        [ev('knock',.3+.57*i) for i in range(int(s2/.57))]; return
    if t<s3: env('stage',t-s2,3); w=.14+.05*math.sin(t*5); chair(960,930,1.5,w); return lambda:(ti('مائل!',400,330,170,pl(t,q(1,.15)),FR),[ti('١٢٣'[i],(790,960,1150)[i],850,100,pl(t,q(1,.5)+.2*i)) for i in range(3)])
    h=q(2,.2); env('theatre',t-s3,3,light=(960,560,620,'#f0d070',1.),shake=h); chair(960,900,1.35,.08,'smug',t); Fg(t,460,'joy','up',look=.6,s=1.12,y=940-jump(t,h,26)); return lambda:(ti('الأجمل في العالم!',960,150,170,pl(t,h)),boomc(t,h,960,400))
@scene('why')
def why(t,q,D):
    b=q(0,.55); env('split',t,D,z=(1,1)); chair(480,900,1.1,.08); chair(1440,900,1.1,.08); t>b and (GL.radial(1440,620,360,'#6a4a18',1),[EL(1440+230*math.cos(i*1.05+t),560+190*math.sin(i*1.05+t),14,22,'#7ad0ff',5) for i in range(6)]); return lambda:(chip('خشب',480,200,120,'#8a5a30',pl(t,q(0,.2))),X_(t,480,200,90,q(0,.42)),chip('تعبي',1440,200,120,'#d8443c',pl(t,b)),heartp(1440,400,1.2*pl(t,b+.2)))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; s3=q(2)-.1; env('lab',t,D,shake=q(2,.4) if t>s3 else None); X0=(380,960,1540); 
    for i,x in enumerate(X0):
        me=i==1; m='det' if t<s2 else 'joy' if t<s3 else ('sad' if me else 'bored'); Fg(t,x,m,'read' if t<s2 else 'holdR',who=(crowd(4),HERO,crowd(6))[i],look=0 if t<s3 else (1-i)*-.7 if not me else 0,s=1.05); hp=handpos(x,940,1.05,35,60) if t>=s2 else (x,600); bird(hp[0]+10,hp[1]-70 if t>=s2 else 690,.72 if t>=s2 else .75*max(.01,PC(t,.3,1.2)),CO[(i*3+1)%8],t if t>s2 else 0,(.5,1,.6)[i])
    return lambda:([ti('رائع!',x,250,130,pl(t,q(1,.5)+.15*i,s3),FG) for i,x in enumerate(X0)],[ti('عادي...',x,250,120,pl(t,q(2,.4)+.2*i),('#e8ecf8','#97a2c0')) for i,x in enumerate((380,1540))])
@scene('cond')
def cond(t,q,D):
    h=q(0,.72); env('stage',t,D,shake=h); u=PC(t,.4,h); chair(1260,930,1.3,.06,'sad' if t<h else 'joy',t,1+int(2.01*u)); Fg(t,560,'det' if t<h else 'joy','ptR' if t<h else 'up',look=.7,s=1.15); 
    def over():
        R(480,130,960,110,'#1a1430',9,40,sh=(-12,-10))
        with clip(rr(500,148,920,74,26)): rect(1420-920*u,148,920*u,74,lin(500,0,1420,0,'#35c46a','#b8f08a'))
        TX(ar(int(100*u))+'٪',960,185,72,WH,WH,'B',8,K); boomc(t,h,1260,520)
    return over
@scene('sum')
def sum_(t,q,D):
    env('desk',t,D); fig(t,x=420,y=1010,s=1.2,legs=False,shadow=False,mood='happy',look=.7,ly=.3,ra=(60,40)); desk(850); a=q(0,.35); page(1170,500,820,680,.02,pl(t,.15,snd='paper'),[('الفكرة الأولى',PC(t,a,a+.6)),('مثال سهل',PC(t,a+.6,a+1.1)),('سؤال لنفسي',PC(t,a+1.1,a+1.7))],'ملخصي',92); return lambda:(rule(t,1),heartp(860,800,.9*pl(t,a+1.6)))
@scene('make')
def make(t,q,D):
    env('room',t,D,light=(960,560,760,'#8a7a6a',.95)); Fg(t,960,'joy','open',s=1.18); return lambda:(rule(t,2),polaroid(360,330,1.25,-.08,food_,pl(t,q(0,.35))),polaroid(1480,360,1.25,.07,lambda:canvasp(0,20,.42,1),pl(t,q(0,.5))),polaroid(420,730,1.25,.06,lambda:bird(10,10,.5,'#5ab0ff'),pl(t,q(0,.65))),polaroid(1450,760,1.25,-.06,lambda:chair(0,76,.32,.05),pl(t,q(0,.8))))
@scene('ask')
def ask(t,q,D):
    h=q(0,.62); env('study',t,D); chair(960,930,1.0,.12); Fg(t,480,'joy' if t<h+.4 else 'worry','ptR',look=.7,s=1.15); Fg(t,1460,'think','think',who=crowd(3),look=-.7,s=1.15); return lambda:(gtitle('٣',960,170,220,pl(t,.25)),speech('رائع، صحيح؟',480,250,96,'#fff2c0',pl(t,q(0,.3)),(0,1)),speech('ينقصه رِجل!',1460,250,96,WH,pl(t,h),(0,1)))
@END('ماذا صنعت؟','كرسي بثلاث أرجل!')
def end(t,q,D):
    h=q(0,.6); env('stage',t,3,glow=(960,560,420,'#3a2a10',.7)); chair(1300,930,1.25,.08,'happy' if t<h else 'joy',t); Fg(t,620,'tired' if t<h else 'joy','idle',look=.6,s=1.18,to='open',k=on(t,h,.25)); return lambda:([heartp(960+60*math.sin(i*2.1),560-70*i+20*math.sin(t*3+i),.8*pl(t,h+.15*i)) for i in range(4)],ti('تعب = حب',960,140,180,pl(t,h),FG))
def TH(t):
    chair(1400,1050,2.0,.14,'smug',t); fig(t,x=500,y=1310,s=1.95,mood='joy',look=.8,shadow=False,la=(40,-95),ra=(88,4),hk=('fist','point')); big('أجمل كرسي؟!',760,150,230)
THC=('#fff0c0','#f0a040','#8a4a2a','#24100c')
