from kit import *
def pencil(x,y,s,rot=.6):
    with T(x,y,rot,s): R(-16,-190,32,150,'#ffcf3f',7,3); P([(-16,-40),(0,0),(16,-40)],'#f4dcc0',7); EL(0,-6,5,6,K,0); R(-16,-214,32,28,'#ff6b9d',7,5)
def doodle(x,y,s,k,c=('#ff6b9d','#2f7fe0','#35a06a','#e08a1c','#7a4fd8')):
    """small shapes that appear one after the other, k 0..1"""
    with T(x,y,0,s):
        for i in range(8):
            u=PC(k*8,i,i+1); xx=-270+180*(i%4); yy=-80+170*(i//4); cc=c[i%5]
            if u<=0: continue
            if i%4==0: L(ell(xx,yy,52,52,a0=0,a1=2*math.pi*1.12*u+.01,n=16),12,cc,sm=True)
            elif i%4==1: star(xx,yy,58*u+.1,'#ffffff',9)
            elif i%4==2: L([(xx+(-14*a+0)*0+ (6+5.4*a)*math.cos(a*.9),yy+(6+5.4*a)*math.sin(a*.9)) for a in range(int(10*u)+2)],11,cc,sm=True)
            else: heartp(xx,yy,.85*u+.01,cc)
def note(x,y,w,h,k=1): R(x-w/2,y-h/2,w,h,'#fffdf4',9,8,sh=(-12,-10)); [L([(x-w/2+20,y-h/2+60+62*i),(x+w/2-20,y-h/2+60+62*i)],4,'#c8d8f0') for i in range(int((h-60)/62))]; [EL(x-w/2,y-h/2+50+80*i,12,12,'#5d6886',5) for i in range(int(h/80))]
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; a=q(1,.35); h=q(1,.7); env('hall',t,D,light=(960,560,900,'#6a6050',.85),shake=a if t>s2 else None); Fg(t,1500,'smile' if t<s2 else 'angry' if t<h else 'wide','ptL' if t>s2 else 'open',who=RES,look=-.6,s=1.12); fig(t,x=480,y=960,s=1.15,legs=False,shadow=False,mood='happy' if t<s2 else 'shock' if t<h else 'smug',look=.4 if t>s2 else .2,ly=.6 if t<s2 else 0,ra=(50,40)); deskrow(800,220,900); note(640,770,250,120) if False else None
    if t<s2: note(1000,470,430,420); doodle(1010,480,.54,PC(t,.2,s2)); pencil(1000+120*math.sin(t*6),520+50*math.cos(t*7),.9)
    return lambda:(speech('انتبه!',1450,210,130,'#ffd0c8',pl(t,a),(.1,1)),speech('أنا منتبه!',560,250,120,WH,pl(t,h),(0,1)))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.6); 
    if t<s2: env('lab',t,D); [Fg(t,x,m,'phone',who=crowd(w),look=-.3,s=1.1) for x,w,m in((760,1,'tired'),(1180,4,'bored'),(1580,3,'tired'))]; [ph_(x,940,1.1) for x in(760,1180,1580)]; return lambda:([chip('بلا بلا بلا',360,260+150*i,78,'#5d6886',pl(t,.2+.45*i),.05*(i-1)) for i in range(4)],[TX('Z',820+30*i,330-50*i,60+12*i,WH,st=8,sc=K,k=pl(t,q(0,.5)+.15*i)) for i in range(3)])
    env('lab',t,D); Fg(t,330,'happy' if t<h else 'joy',who=crowd(4),look=.6,s=1.12); board(1090,510,1020,680,pl(t,s2+.05)); meter(860,800,450,.55*eo(PC(t,s2+.2,s2+.9)),'#5ab0ff','استمع فقط',70); meter(1320,800,450,.55*eo(PC(t,s2+.2,s2+.9))+.25*eo(PC(t,h,h+.6)),'#35c46a','لوّن واستمع',70); return lambda:(ti('كم تذكّر؟',1090,255,100,pl(t,s2+.2)),pencil(330,330,1.0*pl(t,s2+.3)+.01,.6))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; b=q(0,.5); h=q(1,.55); env('stage',t,D)
    if t<s2: k=eio(PC(t,b,b+1.)); brainguy(lp(560,1150,k),lp(935,760,k)-14*math.sin(t*4)*k,1.2,t,'bored' if t<b else 'happy',.5,la=lp(35,120,k) and (lp(35,120,k),30),ra=(lp(35,120,k),30)); k>.3 and cloudp([(1000,850,90),(1140,830,110),(1290,850,95)],WH,7); return lambda:(chip('ممل...',560,330,110,'#5d6886',pl(t,.15,b+.2)),polaroid(1600,330,1.5,.08,sea_,pl(t,b+.6)),ti('أحلام اليقظة',700,190,120,pl(t,b+.5)))
    brainguy(620,935,1.3,t,'happy' if t<h else 'joy',.6,la=(35,30),ra=(70,60)); note(1330,520,640,520); doodle(1330,540,.85,PC(t,s2+.2,D-.3)); pencil(1330+200*math.sin(t*3),560+60*math.cos(t*5),1.2); return lambda:ti('أنا هنا!',620,250,150,pl(t,h),FG)
@scene('easy')
def easy(t,q,D):
    env('desk',t,D); fig(t,x=420,y=1010,s=1.2,legs=False,shadow=False,mood='happy',look=.7,ly=.3,ra=(60,40)); desk(850); note(1150,500,840,620); a=q(0,.3); [L(ell(860+145*(i%5),400+170*(i//5),52,52,a0=0,a1=2*math.pi*1.12*PC(t,a+.16*i,a+.16*i+.25)+.01,n=16),13,CO[(i*3)%8],sm=True) for i in range(10) if t>a+.16*i]; [ev('pop',a+.32*i) for i in range(5)]; return lambda:rule(t,1)
@scene('no')
def no(t,q,D):
    h=q(0,.35); b=q(0,.7); env('study',t,D); Fg(t,460,'det' if t<b else 'shock','idle',look=.7,s=1.18,ra=(80,14)); R(880,210,760,600,'#8a5530',10,8,sh=(-14,-12)); rect(910,240,700,540,lin(0,240,0,780,'#7ad0ff','#e8f8ff')); EL(1450,350,60,60,'#ffcf3f',7); P([(910,780),(1100,480),(1240,660),(1400,430),(1610,780)],'#7a6ad0',8); rect(910,700,700,80,'#6ac46a'); L([(1000,810),(940,940)],20,'#8a5530'); L([(1520,810),(1580,940)],20,'#8a5530'); return lambda:(gtitle('٢',1780,150,200,pl(t,.25)),X_(t,1260,510,230,h+.35,40),ti('أين الدرس؟!',480,200,120,pl(t,b),FR))
@scene('idea')
def idea(t,q,D):
    env('hall',t,D); Fg(t,420,'joy','ptR',look=.7,s=1.18); note(1180,500,900,640); a=q(0,.25); k=[pl(t,a+.35*i) for i in range(4)]; EL(880,330,70*k[0]+.1,70*k[0]+.1,'#ffcf3f',8); k[1]>.02 and L([(960,390),(1090,480)],12,'#e08a1c'); k[1]>.02 and P([(1110,496),(1066,488),(1096,450)],'#e08a1c',6); k[2]>.02 and plant(1220,760,1.7*k[2]); k[3]>.02 and (cloudp([(1430,330,50),(1490,310,62),(1550,335,48)],'#bfe0ff',7),[L([(1430+40*i,400),(1420+40*i,440)],9,'#4db6ff') for i in range(4)]); return lambda:(gtitle('٣',180,170,200,pl(t,.25)),V_(t,1520,690,1.3,a+1.5))
@END('ماذا ترسم عندما تمل؟','دوائر... كثيرة!')
def end(t,q,D):
    h=q(0,.65); env('stage',t,3); note(1240,500,820,640); doodle(1240,510,1.05,1); Fg(t,480,'worry' if t<h else 'joy','idle',look=.6,s=1.2,to='up',k=on(t,h,.25)); return lambda:(chip('كسل',480,190,130,'#5d6886',pl(t,q(0,.4))),X_(t,480,190,100,h,17))
def TH(t):
    with T(1400,650,.06): note(0,0,860,760); doodle(0,40,1.15,1)
    pencil(1130,900,2.0,.7); fig(t,x=460,y=1310,s=1.9,mood='shock',look=.7,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); big('ترسم في الحصة؟',900,140,215)
THC=('#eaf4ff','#8ab8ff','#4a4ac8','#141048')
