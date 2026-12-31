from kit import *
def tree(x,y,s,face=None,t=0):
    with T(x,y,0,s):
        P([(-46,0),(46,0),(30,-300),(-30,-300)],lin(-40,0,40,0,'#a86a3c','#7a4528'),9); cloudp([(-150,-390,120),(-60,-500,140),(80,-500,140),(160,-390,120),(0,-370,150)],'#5ac45a',9)
        if face:
            with T(0,-420): eyes(110,face,t,0,0,'#5ac45a'); mouth(110,face,t,0,0)
def wood(t,D,**k): env('river',t,D,glow=(1680,140,300,'#4a4010',.8),**k)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.5); 
    if t<s2: env('study',t,D); Fg(t,960,'tired','head',s=1.25); [EL(960+150*math.cos(t*4+i*1.57),330+36*math.sin(t*4+i*1.57),15,15,'#ffcf3f',5) for i in range(4)]; return lambda:batteryp(1480,420,1.6,.12)
    wood(t-s2,3); tree(1330,935,1.25,'happy' if t>h else None,t); Fg(t,620,'think' if t<h else 'wide','think',look=.7,s=1.18); return lambda:ti('شجرة؟!',640,190,180,pl(t,h),FG)
@scene('city')
def city(t,q,D):
    s2=q(1)-.1; env('street',t,D,shake=q(1,.7) if t>s2 else None); carp(((t*620)%2900)-400,960,1.0,t); brainguy(960,900,1.15,t,'worry' if t<s2 else 'scared',.8*math.sin(t*7),la=(110,30),ra=(110,30)); 
    return lambda:([chip(w,x,y,96,c,pl(t,q(1,f)),r) for w,x,y,c,r,f in(('سيارة!',360,300,'#d8263c',-.06,.02),('إعلان!',1540,280,'#7a4fd8',.05,.28),('ضجيج!',400,560,'#e08a1c',.05,.52),('انتبه!',1520,560,'#a0203a',-.05,.75))])
@scene('tree')
def tree_(t,q,D):
    wood(t,D); tree(330,935,1.2,'smile',t); tree(1600,935,1.2,'happy',t); brainguy(960,935-14*abs(math.sin(t*1.6)),1.25,t,'joy' if t>q(0,.5) else 'happy',0,la=(35,30),ra=(35,30)); [note_(700+130*i,330-70*((t*.4+i*.3)%1),1.0,CO[(i*3)%8],.1,1-((t*.4+i*.3)%1)) for i in range(5)]; return lambda:ti('آآآه...',960,190,180,pl(t,q(0,.5)),FG)
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.7); env('split',t,D,z=(1,1),floor=('#8fe08a','#3f9d5a','#8a93b0','#3a4066')); tree(200,900,.75); tree(780,900,.75); [R(1010+190*i,430+60*(i%2),170,470-60*(i%2),mix('#6a7092','#4a5074',i/4),7,4) for i in range(5)]; w=t<s2+.4
    Fg(t,480,'happy' if t<s2 else 'joy','idle',s=1.08,to='up',k=on(t,h,.25),look=.6 if w else 0,**(gait(200*t,1,1.08) if w else {})); Fg(t,1440,'worry' if t<s2 else 'tired','idle',who=crowd(4),s=1.08,look=.6 if w else 0,**(gait(200*t,1,1.08) if w else {})); return lambda:(chip('أشجار',480,170,100,'#35a06a',pl(t,q(0,.35))),chip('شارع مزدحم',1440,170,100,'#d8443c',pl(t,q(0,.75))),batteryp(480,330,1.2,lp(.3,.95,eo(PC(t,h-.4,h+.5)))) if t>s2 else None,batteryp(1440,330,1.2,.3) if t>s2 else None,ti('تركيز أفضل!',480,1000-90,96,pl(t,h),FG) if False else None)
@scene('walk')
def walk_(t,q,D):
    wood(t,D); [tree(x,900,.8) for x in(300,1000,1700)]; Fg(t,lp(420,1400,PC(t,0,D)),'joy',look=.7,s=1.12,**gait(980*PC(t,0,D),1,1.12)); return lambda:(gtitle('١',150,170,200,pl(t,.25)),clockf(960,250,120,0,15*PC(t,.4,D-.3),pl(t,.3)),chip('١٥ دقيقة',1290,250,90,'#35a06a',pl(t,q(0,.35))))
@scene('pocket')
def pocket(t,q,D):
    h=q(0,.6); wood(t,D); tree(1560,935,1.1,'happy' if t>h else None,t); Fg(t,760,'bored' if t<h else 'joy','phone' if t<h else 'hips',look=.5,s=1.25); t<h and ph_(760,940,1.25); return lambda:(gtitle('٢',200,170,200,pl(t,.25)),chip('في الجيب!',760,230,110,'#2f7fe0',pl(t,h)))
@scene('plant')
def plantf(t,q,D):
    h=q(0,.45); env('desk',t,D); fig(t,x=960,y=1010,s=1.2,legs=False,shadow=False,mood='happy' if t<h else 'joy',look=.6); desk(850); k=back(on(t,h,.4)); k>.02 and plant(1420,860,2.4*k); book(520,800,-.05,'#5ab0ff',2.2); return lambda:(gtitle('٣',1720,150,200,pl(t,.25)),[heartp(1420+70*(i-1),470-30*i,.5*pl(t,h+.3+.15*i)) for i in range(3)])
@END('أين تذهب؟','تحت شجرة الزيتون')
def end(t,q,D):
    h=q(0,.6); env('room',t,3,light=(960,560,760,'#8a7a5a',.95)); o=eio(PC(t,h,h+.6)); ev('door',h)
    R(1060,220,460,700,'#7a4a2e',10,8,sh=(-14,-8)); 
    with clip([(1090,250),(1490,250),(1490,918),(1090,918)]): rect(1090,250,400,670,lin(0,250,0,918,'#8fd8ff','#eafaff')); EL(1420,340,44,44,'#ffcf3f',5); rect(1090,760,400,160,'#6ac46a'); tree(1290,880,.75,'happy',t)
    w=400*(1-.88*o); P([(1090,250),(1090+w,250-20*o),(1090+w,918+26*o),(1090,918)],'#b5703a',8); GL.radial(1290,580,420,'#5a5020',o); Fg(t,620,'tired' if t<h else 'joy','ptR',look=.7,s=1.18); return lambda:ti('خلف الباب!',620,190,160,pl(t,h),FG)
def TH(t):
    tree(1500,1100,1.6,'joy',t); fig(t,x=500,y=1310,s=1.95,mood='tired',look=.7,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); big('رأسك متعب؟',560,150,205)
THC=('#f0ffd0','#8ad45a','#2a8a6a','#0c2a34')
