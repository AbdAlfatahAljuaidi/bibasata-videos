from bgs import *
AMB=lambda c:LI.begin(c); GY=908
PC=lambda t,a,b:cl((t-a)/(b-a))
@contextmanager
def world():
    with T():
        x,y,z=g.cam; g.c.translate(960,540); g.c.scale(z,z); g.c.translate(-x,-y); yield
def G0(): GL.begin('#000000')
# ---------- props
def web(x,y,r,a0=.05,a1=1.5,col='#e6ebf7',k=1):
    n=5; A=[lp(a0,a1,i/(n-1)) for i in range(n)]
    for a in A: L([(x,y),(x+r*k*math.cos(a),y+r*k*math.sin(a))],2.6,col)
    for q in(.35,.6,.85): L([(x+r*k*q*math.cos(a)*(1-.08*(i%2)),y+r*k*q*math.sin(a)*(1-.08*(i%2))) for i,a in enumerate(A)],2.4,col)
def dusty(x,y,w,h,a,seed=1):
    r=np.random.RandomState(seed)
    for i in range(26): EL(x+r.rand()*w,y+r.rand()*h,r.uniform(3,9),None,'#d8d2c4',0,a=a*r.uniform(.3,.9),amp=0)
def dumbbell(x,y,s=1,rot=0,c='#f2604c'):
    with T(x,y,rot,s):
        R(-58,-8,116,16,'#aab4cc',5,6)
        for sd in(-1,1): R(sd*58-15,-40,30,80,lin(0,-40,0,40,lite(c,.2),dark(c,.2)),6,8,sh=(-6,-5)); R(sd*82-9,-27,18,54,dark(c,.15),5,6)
def guitar(x,y,s=1,rot=0):
    with T(x,y,rot,s):
        R(-9,-210,18,150,'#7a4a2e',5,4); R(-15,-244,30,42,'#5a3424',5,5)
        P([(-34,-66),(-52,-30),(-34,2),(-64,50),(-36,96),(0,104),(36,96),(64,50),(34,2),(52,-30),(34,-66),(0,-74)],lin(-60,0,60,0,'#ffb35c','#d9772e'),6,sm=True,sh=(-10,-6)); EL(0,18,20,20,'#4a2618',5); R(-22,62,44,10,'#5a3424',4,3)
        for u in(-5,0,5): L([(u,-205),(u,62)],1.8,'#fff4d8')
def canvasp(x,y,s=1,k=.5):
    with T(x,y,0,s):
        L([(-60,150),(-20,-120)],9,'#8d5a3b'); L([(60,150),(20,-120)],9,'#8d5a3b'); R(-92,-130,184,190,'#fffaf0',7,4)
        with clip([(-88,-126),(88,-126),(88,-126+182*k),(-88,-126+182*k+10*math.sin(3))]): rect(-88,-126,176,182,lin(0,-126,0,56,'#7fd0ff','#ffd9a0')); EL(34,-70,26,26,'#ffcf3f',4); P([(-88,56),(-50,-30),(-10,30),(30,-10),(88,56)],'#59b27a',4)
        L(Q((-88,-126+182*k),(-20,-110+182*k),(88,-130+182*k),8),5,'#4a6bd8',a=.7)
def plant(x,y,s,dead=0):
    with T(x,y,0,s):
        P([(-34,-46),(34,-46),(26,0),(-26,0)],lin(-34,0,34,0,'#e08a52','#b0582f'),6)
        for i,a in enumerate((-.9,-.4,.1,.6,1.05)): c=mix('#58b368','#a8894a',dead); tip=(80*math.sin(a),-46-90*math.cos(a)*(1-.5*dead)+40*dead*abs(a)); P(Q((0,-46),(30*math.sin(a)-14,-90),tip,6)+Q(tip,(30*math.sin(a)+16,-80),(0,-46),6),c,4)
def laptop(x,y,s,scr):
    with T(x,y,0,s):
        P([(-330,0),(330,0),(400,64),(-400,64)],lin(0,0,0,64,'#c6cede','#8f9ab4'),7); P([(-280,12),(280,12),(312,42),(-312,42)],'#5d6886',4); R(-300,-400,600,404,'#2a2f4a',8,18); R(-276,-378,552,346,'#f4f7ff',4,8)
        with clip(rr(-276,-378,552,346,8)): scr()
def scissors(x,y,s,rot,o):
    with T(x,y,rot,s):
        for sd in(-1,1):
            with T(0,0,sd*o): P([(-7,0),(7,0),(3*sd,-130)],lin(-7,0,7,0,'#eef3fb','#9fb0cc'),5); L([(0,0),(-sd*18,52)],13,'#e0483c'); EL(-sd*30,82,26,32,None,17,col=K); EL(-sd*30,82,26,32,None,9,col='#ff6a5a')
        EL(0,0,7,7,'#5d6886',4)
def gift(x,y,s,c,o=0,t=0):
    with T(x,y,0,s):
        R(-80,-110,160,110,lin(-80,0,80,0,lite(c,.15),dark(c,.2)),7,6,sh=(-10,-4)); rect(-14,-108,28,106,'#ffe08a')
        with T(-90*o,-112-120*o,-.7*o): R(-92,-34,184,36,lite(c,.1),7,6); rect(-14,-32,28,32,'#ffe08a'); P(Q((0,-34),(-60,-92),(-54,-34),6),'#ffd23f',5); P(Q((0,-34),(60,-92),(54,-34),6),'#ffd23f',5)
def brainguy(x,y,s,t,mood='joy',look=0,run=0,la=(35,30),ra=(35,30),walk_=None,ly=0):
    soft(x,y+4,130*s,20*s)
    with T(x,y,0,s):
        g_=walk_ or dict(lf=(-34,0),rf=(34,0),fr=(0,0),fd=(-1,1),bk=(1,-1)); hop=0
        for f,b,d,o,fr in((g_['lf'],g_['bk'][0],g_['fd'][0],-1,g_['fr'][0]),(g_['rf'],g_['bk'][1],g_['fd'][1],1,g_['fr'][1])): e,_=tube((o*24,-92),(f[0],f[1]-12),48,48,b,13,'#d8607a'); shoe(e[0],e[1]+12,d,'#4a6bd8',.9,fr)
        for (A,E),sd in((la,-1),(ra,1)):
            A,E=math.radians(A),math.radians(E); a=(sd*138,-190); e=(a[0]+60*sd*math.sin(A),a[1]+60*math.cos(A)); f=(e[0]+58*sd*math.sin(A+E),e[1]+58*math.cos(A+E)); q=limbp(a,e,f,13,'#d8607a'); hand(q[0][0],q[0][1],q[1],WH,'open',.95,sd)
        with T(0,-200+4*math.sin(t*3),.03*math.sin(t*4)):
            brain(0,0,1.0)
            with T(look*14,10): 
                for sd in(-1,1): soft(sd*66,30,24,13,'#ff3a60',.4)
                eyes(108,mood,t,look,ly,'#ff8fa3'); mouth(104,mood,t,look,ly)
def tickm(x,y,s,k,col='#35c46a'):
    if k<=0: return
    p=[(x-40*s,y),(x-10*s,y+32*s),(x+50*s,y-44*s)]; k1,k2=cl(k*2.5),cl((k*2.5-1)/1.5); q=[p[0],(lp(p[0][0],p[1][0],k1),lp(p[0][1],p[1][1],k1))]
    if k2: q.append((lp(p[1][0],p[2][0],k2),lp(p[1][1],p[2][1],k2)))
    L(q,30*s,K); L(q,17*s,col)
def crossm(x,y,r,k,lw=26,col='#ff4a3c'):
    if k<=0: return
    k1,k2=cl(k*2),cl(k*2-1)
    for w,c in((lw+12,K),(lw,col)):
        L([(x-r,y-r),(x-r+2*r*k1,y-r+2*r*k1)],w,c)
        if k2: L([(x+r,y-r),(x+r-2*r*k2,y-r+2*r*k2)],w,c)
def confetti(t0,t,x,y,n=60,seed=3,sp=1):
    v=t-t0
    if v<0 or v>2.6: return
    r=np.random.RandomState(seed)
    for i in range(n):
        vx,vy=r.uniform(-800,800)*sp,r.uniform(-1350,-450)*sp
        with T(x+vx*v*.9,y+vy*v+850*v*v,i+v*9): rect(-11,-7*abs(math.cos(v*11+i))-1,22,14*abs(math.cos(v*11+i))+2,CO[i%8])
def puff(x,y,u,n=9,col='#ffffff',r=150):
    if 0<u<1:
        for i in range(n): a=i*2*math.pi/n+.4; q=eo(u); EL(x+r*q*math.cos(a),y+r*.7*q*math.sin(a),42*(1-.5*q),None,col,0,a=.85*(1-q),amp=0)
# ---------- backgrounds
def study():
    rect(-MX,-MY,W+2*MX,1200,lin(0,0,1920,800,'#ffe0b0','#f6b98a','#e59a78')); brush(-MX,-MY,W+2*MX,960,'#fff4da',90,.05,320,40,.13,3); brush(-MX,-MY,W+2*MX,960,'#c26a4e',50,.05,260,28,.07,4)
    def ins(): cloudp([(300,210,34),(345,195,46),(400,215,34)],WH,0); EL(260,520,130,100,'#69b45a',5); EL(420,540,120,110,'#4f9d4a',5)
    window(180,90,330,380,lin(0,90,0,470,'#7ccbff','#e4f6ff'),'#a8683f',ins); curtain(120,70,40,560,'#36a5a0'); curtain(570,70,40,560,'#36a5a0',-1)
    for y in(210,370): R(1230,y,520,24,'#9a5f3c',6,4,sh=(-4,-4))
    books_row(1240,210,300,4); books_row(1240,370,480,8); EL(1640,178,30,32,'#4db6ff',5); plant(1700,210,.8,1)
    frame_(740,80,240,190,lambda x,y:TX('ابدأ!',x,y,74,'#e0483c')); frame_(1010,120,150,190,lambda x,y:(EL(x,y-20,30,30,'#ffcf3f',5),L([(x-40,y+50),(x,y+10),(x+40,y+50)],6)))
    planks(850,1210,'#c98552','#8d4f33',2); EL(960,1000,820,110,lin(100,0,1800,0,'#4aa6a0','#2f7f86'),7); EL(960,1000,700,84,None,6,col='#ffe0a8')
def deskbg():
    rect(-MX,-MY,W+2*MX,1300,lin(0,0,1920,800,'#ffd9a4','#f0a878','#d98468')); brush(-MX,-MY,W+2*MX,960,'#fff4da',80,.05,340,44,.12,5)
    for y in(250,520): R(-250,y,700,26,'#9a5f3c',6,4); R(1480,y,700,26,'#9a5f3c',6,4)
    books_row(-190,250,600,2); books_row(-190,520,600,5); books_row(1500,250,600,6); books_row(1500,520,600,9)
def desktop_():
    P([(-300,830),(2220,830),(2320,1300),(-400,1300)],lin(0,830,0,1200,'#c47a4a','#8d4f33'),8); brush(-300,840,2500,360,'#ffcf9a',40,0,300,12,.14,4)
def sky():
    rect(-MX,-MY,W+2*MX,1400,lin(0,-120,0,1100,'#100d3c','#2f2a86','#5f6fd6','#a9d4ff')); r=np.random.RandomState(8)
    for i in range(150): q=r.uniform(1.5,4.5); EL(r.uniform(-MX,W+MX),r.uniform(-MY,560),q,q,'#fff6cf',0,amp=0,a=r.uniform(.4,1))
    EL(1560,160,84,84,rad(1530,130,120,'#fffdf0','#ffe9a8','#ffcf6a'),0); EL(1540,150,15,12,'#eec97a',0);EL(1590,190,20,16,'#eec97a',0)
    EL(280,200,58,58,rad(260,180,80,'#ffb0d0','#e0609a','#8a3a80'),6); EL(280,200,104,20,None,8,-.25,col='#ffd0a0')
def padbg():
    rect(-MX,-MY,W+2*MX,1200,lin(0,-60,0,800,'#3f8fe0','#8fd0ff','#ffe6c0')); brush(-MX,-MY,W+2*MX,800,WH,60,.03,380,34,.12,3)
    for cs in([(260,250,52),(330,225,70),(410,250,54)],[(1500,180,46),(1560,160,62),(1630,185,46)],[(1720,420,40),(1775,405,52)]): cloudp(cs,WH,0,.92)
    P([(-MX,760),(150,640),(480,720),(860,620),(1300,730),(1700,630),(W+MX,720),(W+MX,960),(-MX,960)],'#5aa67a',6,sm=True); rect(-MX,850,W+2*MX,400,lin(0,850,0,1200,'#7a86a6','#545f80')); L([(-MX,850),(W+MX,850)],7)
    for i in range(-3,14): L([(i*180,850),(i*180-90,1200)],3,'#454f70',a=.5)
    R(1240,300,40,560,'#d94b3a',7,3); [L([(1240,320+80*i),(1280,380+80*i)],5) for i in range(7)]; R(1130,330,120,18,'#d94b3a',5,3); R(1130,560,120,18,'#d94b3a',5,3)
def valley():
    rect(-MX,-MY,W+2*MX,1400,lin(0,-60,0,900,'#5a4bb0','#c06aa8','#ff9f7a','#ffd9a0')); brush(-MX,-MY,W+2*MX,700,'#ffe2c0',70,.03,460,40,.10,3)
    EL(250,330,92,92,rad(230,310,130,'#fffbe6','#ffe79a','#ffc85a'),0)
    for y,c,s in((560,'#a85a9a',1),(660,'#7f4690',2),(770,'#5c3480',3)):
        r=np.random.RandomState(s); p=[(-MX,1300),(-MX,y)]; x=-MX
        while x<W+MX: x+=r.randint(110,230); p.append((x,y+r.randint(-90,70)))
        P(p+[(W+MX,1300)],lin(0,y-90,0,y+300,lite(c,.1),dark(c,.25)),0)
    rect(-MX,860,W+2*MX,460,lin(0,860,0,1200,('#ffd9c0',.0),('#e8d5ff',.75)))
def cliff(x0,x1,y=760):
    P([(x0,y),(x1,y),(x1-(20 if x1<960 else -0),y+120),(x1-(50 if x1<960 else 0),1400),(x0+(50 if x0>400 else 0),1400),(x0+(20 if x0>400 else 0),y+120)],lin(0,y,0,1200,'#b0704a','#6b3b3a'),7,sh=(-26,0)); P([(x0-6,y+26),(x0-6,y-6),(x1+6,y-6),(x1+6,y+26)]+[(lp(x1,x0,i/8),y+26+(14 if i%2 else 0)) for i in range(1,8)],lin(0,y,0,y+36,'#8fd46a','#4f9d4a'),6)
def riverbg():
    rect(-MX,-MY,W+2*MX,700,lin(0,-60,0,620,'#63bdf2','#c8ecff')); 
    for cs in([(300,170,50),(370,150,66),(450,175,50)],[(1420,220,44),(1480,200,60),(1550,225,44)]): cloudp(cs,WH,0,.95)
    EL(1680,140,70,70,rad(1665,125,100,'#fffbe0','#ffe07a','#ffc23f'),6)
    P([(-MX,560),(200,430),(560,540),(900,410),(1300,540),(1700,440),(W+MX,520),(W+MX,700),(-MX,700)],'#7cc48a',6,sm=True); rect(-MX,600,W+2*MX,120,lin(0,600,0,700,'#8fd46a','#5fb050')); L([(-MX,600),(W+MX,600)],6)
    for x in(80,420,1500,1850): tree(x,640,.75,'#4aa36b')
    rect(-MX,690,W+2*MX,600,lin(0,690,0,1200,'#4fc0e0','#2f86c8','#235f9e')); L([(-MX,690),(W+MX,690)],7); r=np.random.RandomState(3)
    for i in range(60): x,y=r.uniform(-MX,W+MX),r.uniform(720,1180); L(Q((x,y),(x+30,y-9),(x+70,y),5),4,WH,a=.35,sm=True)
def nybg():
    rect(-MX,-MY,W+2*MX,1300,lin(0,-60,0,900,'#0c0b34','#2a1f6e','#6a3a9a')); r=np.random.RandomState(2)
    for i in range(130): q=r.uniform(1.2,3.6); EL(r.uniform(-MX,W+MX),r.uniform(-MY,560),q,q,'#fff6cf',0,amp=0,a=r.uniform(.4,1))
    city(900,15,['#2c2468','#3a2c80','#241d58'],240,470,True,4,.55); rect(-MX,880,W+2*MX,400,lin(0,880,0,1200,'#4a3a8c','#2a2060')); L([(-MX,880),(W+MX,880)],7)
    for i in range(-2,22): L([(i*100,880),(i*100,800)],7); 
    L([(-MX,800),(W+MX,800)],10)
def firework(x,y,t,t0,col,r=230,light=True):
    u=(t-t0)/1.25
    if u<=0 or u>=1:
        v=(t-t0+.5)/.5
        if 0<v<1: L([(x,lp(900,y,eo(v))),(x,lp(900,y,eo(v))+40)],6,lite(col,.5),a=.9)
        return
    q=eo(u)
    for i in range(18):
        a=i*math.pi/9; R1,R2=r*q,r*max(0,q-.22); d=60*u*u
        L([(x+R2*math.cos(a),y+R2*math.sin(a)+d),(x+R1*math.cos(a),y+R1*math.sin(a)+d)],7*(1-u)+1,lite(col,.35),a=1-u*u); EL(x+R1*math.cos(a),y+R1*math.sin(a)+d,6*(1-u)+1,None,WH,0,a=1-u)
    if light: GL.radial(x,y,r*1.6,dark(col,.3),1-u); LI.radial(x,y,r*3,dark(col,.35),.6*(1-u))
def rocketp(x,y,s,rot,t,fl=1):
    with T(x,y,rot,s):
        if fl>0:
            for w,h,c in((58,230,'#ff5a26'),(40,165,'#ff9a2e'),(22,100,'#ffe98a')): q=1+.12*math.sin(t*41+w); P([(-w,150),(w,150),(w*.5,150+h*.6*fl*q),(6*math.sin(t*30),150+h*fl*q),(-w*.5,150+h*.6*fl*q)],c,0,sm=True,amp=0)
        for sd in(-1,1): P([(sd*62,40),(sd*138,150),(sd*128,176),(sd*56,140)],lin(0,40,0,176,'#ff7a6a','#c93a2e'),7)
        P(Q((-66,146),(-104,-60),(0,-250),12)+Q((0,-250),(104,-60),(66,146),12),lin(-80,0,80,0,WH,'#e6ebf8','#a4b0d0'),8,sh=(-18,0)); P(Q((-49,-122),(-26,-200),(0,-250),7)+Q((0,-250),(26,-200),(49,-122),7),'#e0483c',7,sh=(-10,0)); R(-50,136,100,24,'#5d6886',6,6)
def ropebridge(x0,x1,y,sag,t=0,a=1):
    f=lambda u,o=0:(lp(x0,x1,u),y+sag*4*u*(1-u)+o)
    for o in(-96,-88): L([f(i/16,o) for i in range(17)],7,'#6b4530',sm=True)
    n=int(abs(x1-x0)/46)
    for i in range(n): u=(i+.5)/n; q=f(u); (i%3==0) and L([(q[0],q[1]-90),(q[0],q[1])],5,'#6b4530'); R(q[0]-20,q[1]-6,40,16,('#c98552','#b57445')[i%2],5,3)
    return f
def flag(x,y,c,s,h=190):
    L([(x,y),(x,y-h)],10,K); L([(x,y),(x,y-h)],4,'#d5dcec'); P([(x,y-h),(x-130,y-h+8),(x-104,y-h+42),(x-130,y-h+76),(x,y-h+74)],c,6,sh=(0,-8)); s and TX(s,x-58,y-h+38,38,WH)
def trophy(x,y,s):
    with T(x,y,0,s): 
        for sd in(-1,1): EL(sd*52,-96,26,30,None,11); EL(sd*52,-96,26,30,None,5,col='#ffcf3f')
        P([(-54,-140),(54,-140),(44,-70),(14,-44),(14,-20),(-14,-20),(-14,-44),(-44,-70)],lin(-54,0,54,0,'#fff2a8','#ffcf3f','#e0901c'),6,sh=(-12,0)); R(-40,-20,80,22,'#8d5a3b',6,4); star(0,-102,20,WH,3)
def calcell(x,y,s,st,rot=0,n=''):
    with T(x,y,rot,s): R(-66,-58,132,116,'#fffdf6' if st!='x' else '#ffd9d4',6,10,sh=(-6,-6)); (st=='v') and tickm(2,4,.8,1); (st=='x') and crossm(0,0,28,1,16)
def ball(x,y,i,s=1,t=0):
    c=CO[(i*3)%8]; EL(x,y,62*s,62*s,rad(x-20*s,y-22*s,95*s,lite(c,.5),c,dark(c,.2)),6,sh=(-8,-8))
    [lambda:book(x,y,-.1,'#fffaf0',.62*s),lambda:guitar(x,y+16*s,.34*s,.3),lambda:dumbbell(x,y,.48*s,-.4,'#fffaf0'),lambda:R(x-20*s,y-34*s,40*s,68*s,'#2b2f57',5,6),lambda:star(x,y,34*s,WH,4),lambda:plant(x,y+34*s,.42*s)][i%6]()
def fire(x,y,s,t):
    with T(x,y,0,s):
        for a in(-.35,.35,0): 
            with T(0,0,a): R(-90,-16,180,30,lin(0,-16,0,16,'#9a6242','#5a3226'),5,12); EL(-88,-1,9,14,'#e0b080',4)
        for k,(c,h,w) in enumerate((('#ff5a26',250,92),('#ff9a2e',185,66),('#ffe17a',110,38))):
            q=[]; n=9
            for i in range(n+1):
                u=i/n; q.append((-w*math.sin(math.pi*u)**.8*(1-u*.35)+14*u*math.sin(t*9+u*6+k),-12-h*u*(1+.07*math.sin(t*13+k))))
            for i in range(n,-1,-1):
                u=i/n; q.append((w*math.sin(math.pi*u)**.8*(1-u*.35)+14*u*math.sin(t*9+u*6+k+.8),-12-h*u*(1+.07*math.sin(t*13+k))))
            P(q,c,6 if k==0 else 0,sm=True,seed=52)
        for i in range(9): u=(t*.6+i/9)%1; EL(70*math.sin(i*2.4+t),-120-260*u,4*(1-u)+1,None,'#ffd76b',0,a=1-u)
def rows(t,mood,look,skip=(),y=(468,592,722)):
    i=0
    for r,(yy_,x0,x1,n,s) in enumerate(((y[0],520,1400,6,.5),(y[1],430,1490,7,.56),(y[2],330,1590,8,.64))):
        for j in range(n):
            x=lp(x0+80,x1-80,j/(n-1)); 
            if i not in skip: bust(x,yy_-46*s,s,crowd(i),t,mood(i,x),look(i,x),tilt=.03*math.sin(t*1.3+i))
            i+=1
        deskrow(yy_,x0,x1,104)
def scatter(t,t0,x,y,ground,seed=0,settle=True):
    r=np.random.RandomState(seed); u=t-t0
    if u<0: return
    for i in range(9):
        vx=r.uniform(-620,120); vy=r.uniform(-820,-380); gy=ground+r.uniform(-6,34); g_=1900
        T_=(-vy+math.sqrt(vy*vy+2*g_*(gy-y)))/g_; v=min(u,T_); X=x+vx*v; Y=y+vy*v+g_*v*v/2; rot=r.uniform(-3,3)+r.uniform(-7,7)*v
        if i<4: book(X,Y-(16 if u>T_ else 0),rot if u<T_ else r.uniform(-.2,.2),CO[(i*3+1)%8],.8)
        else: paper(X+(0 if u<T_ else 0),Y,rot,.8)
def dust(x,y,u,n=8):
    if 0<u<.7:
        for i in range(n): a=math.pi*(1+i/(n-1)); q=eo(u/.7); EL(x+190*q*math.cos(a),y+70*q*math.sin(a)-10,34*(1-.4*q),None,'#f7e3cb',0,a=.8*(1-q))
def doorway(o,x=1450,y=170,w=360,h=700):
    R(x,y,w,h,lin(x,0,x+w,0,'#fff3c4','#ffd98a') if o>.02 else '#2a1f3d',7,4)
    if o<1: ww=w*(1-.82*o); P([(x,y),(x+ww,y+60*o),(x+ww,y+h-30*o),(x,y+h)],lin(x,0,x+ww,0,'#d8894a','#a85f35'),7,sh=(-10,0)); P([(x+ww*.18,y+60),(x+ww*.82,y+60+40*o),(x+ww*.82,y+300),(x+ww*.18,y+300)],'#c47a42',5);P([(x+ww*.18,y+360),(x+ww*.82,y+360),(x+ww*.82,y+h-70),(x+ww*.18,y+h-50)],'#c47a42',5); EL(x+ww*.88,y+h*.5,12,12,'#ffd84a',5)
def drawer(x,y,o,label,t):
    R(x,y,440,244,'#141a36',7,6); d=150*o; X,Y,w,h=x-30*o,y+d,440+60*o,240+16*o
    if o>0: P([(x+8,y+20),(x+432,y+20),(X+w-10,Y),(X+10,Y)],lin(0,y,0,Y,'#0d1128','#2a355f'),5)
    def front(): R(X,Y,w,h,lin(0,Y,0,Y+h,'#ffb95c','#f0862e'),7,10,sh=(-10,-10)); R(X+w*.1,Y+34,w*.8,92,'#fffaf0',6,6); TX(label,X+w/2,Y+78,46,'#2a1f3d'); R(X+w/2-70,Y+158,140,34,'#ffe0a8',6,14)
    return front,(x+220,y+60)
def moth(x,y,t):
    with T(x,y,.3*math.sin(t*5)): f=abs(math.sin(t*22)); [P([(0,0),(sd*44*f+sd*6,-30),(sd*36*f+sd*6,18)],'#d9cfe8',4,sm=True) for sd in(-1,1)]; EL(0,0,6,17,'#8a7a9a',4)
def bedscene(t,mood='worry',look=-.5,ly=-1.1):
    BG('bedroom',bedroom)
    # clock
    with T(1705,590): 
        L([(-34,50),(-46,66)],8);L([(34,50),(46,66)],8); EL(-36,-52,22,17,'#ffcf57',5,rot=-.6);EL(36,-52,22,17,'#ffcf57',5,rot=.6); EL(0,0,62,62,rad(-20,-20,90,'#ff8a7a','#e0483c'),6,sh=(-7,-7)); EL(0,0,46,46,'#fffdf0',4); L([(0,0),(24,0)],7); L([(0,0),(0,-34)],5,'#e0483c')
    R(1370,470,54,420,lin(1370,0,1424,0,'#c88a58','#8d5a3b'),7,14,sh=(-9,0)); R(420,700,930,130,lin(0,700,0,830,'#f4f0ff','#b9b4e0'),7,20)
    for x in(450,1330): R(x-16,820,34,70,'#8d5a3b',6,5)
    P([(1120,640),(1180,600),(1330,596),(1380,640),(1376,712),(1130,716)],lin(1120,600,1380,716,WH,'#c9c6ee'),6,sm=True,sh=(-10,-10))
    with T(1225,590,.32): head(86,WH,mood,t,look,ly,'tuft',K,.45)
    b=6*math.sin(t*1.9); P([(400,830),(396,720),(470,640-b),(640,606-b),(840,622-b*.6),(1010,600-b),(1130,634-b),(1168,700),(1160,780),(1172,846),(1020,832),(860,850),(700,834),(540,850)],lin(400,600,1100,860,'#ff9a5c','#f2604c','#b83a5a'),7,sm=True,sh=(-20,-14))
    for q in(((520,660),(560,740),(530,820)),((740,630),(770,720),(740,820)),((960,630),(970,720),(1010,810))): L(Q(*q,8),5,'#8f2a48',sm=True,a=.7)
    for x,y in((470,730),(620,700),(700,780),(850,710),(900,800),(1080,720),(600,800)): star(x,y,17,'#ffd84a',3,.3)
    for h in((1108,662),(1056,640)): EL(h[0],h[1]-b,20,17,WH,5)
def pl(t,a,b=1e9,d=.3): return back(on(t,a,d))*(1-on(t,b-.12,.12))
FG='#e4ffb0','#35c46a'; FR='#ffd0a8','#ff4a3c'
def stg(c0='#6a4ac8',c1='#3c2a90'): BG('stage',stagebg); EL(960,940,900,90,lin(200,0,1720,0,c0,c1),7)
def chip(s,x,y,size=70,col='#f2604c',k=1,rot=0,tc=WH):
    if k<=0.01: return
    S,w,h,_=tsurf(s,size,tc,tc,'L',6,dark(col,.55),0)
    with T(x,y,rot,k): R(-w/2-26,-size*.72,w+52,size*1.44,lin(0,-size*.7,0,size*.7,lite(col,.12),dark(col,.1)),7,size*.4,sh=(-8,-8)); TX(s,0,0,size,tc,st=6,sc=dark(col,.55))
def speech(s,x,y,size,col,k,tail=(0,1),rot=0,tc=K):
    if k<=0.01: return
    S,w,h,_=tsurf(s,size,tc,tc,'L',0,K,0); a,b=w/2+48,size*.78
    with T(x,y,rot,k): P(rr(-a,-b,2*a,2*b,b*.8),col,7,sh=(-9,-9)); tx=tail[0]*a*.55; P([(tx-26,b-5),(tx+tail[0]*70,b+62),(tx+30,b-5)],col,7,closed=False); rect(tx-24,b-14,52,12,col); TX(s,0,0,size,tc)
def comment(t,t0,full,t1,x=1270,y=560,D_=HERO):
    k=back(on(t,t0,.4))
    with T(x,y,0,k):
        R(-430,-190,860,400,WH,9,34,sh=(-12,-12)); EL(360,-112,46,46,'#ff8a3d',6); bust(360,-60,.36,D_,t,'smile'); TX('التعليقات',210,-112,62,'#5d6886'); R(-380,-40,760,130,'#eef2fc',5,22)
        n=int(PC(t,t0+.55,t0+2.2)*len(full)); s_=full[:n]; s_.strip() and TX(s_,40,24,70,'#2a1f3d'); (int(t*2.4)%2) and L([(-300,-6),(-300,56)],6,'#4a6bd8')
        R(-380,116,230,66,'#4a6bd8' if t<t1 else '#35c46a',6,30); TX('إرسال',-265,148,48,WH)
def phonep(x,y,s,rot=0,scr='#4a6bd8',fn=None):
    with T(x,y,rot,s): R(-60,-112,120,224,'#2a2f4a',6,18,sh=(-6,-6)); R(-49,-98,98,192,scr,3,8); fn and fn()
def cal(x,y,s,mon,day_,col='#e0483c',k=1,rot=0):
    if k<=.01: return
    with T(x,y,rot,s*k): R(-120,-140,240,280,'#fffdf6',8,16,sh=(-12,-10)); P(rr(-116,-136,232,74,12),col,0); L([(-118,-62),(118,-62)],5); [EL(q,-140,11,18,'#aab4cc',5) for q in(-62,62)]; TX(mon,0,-100,52,WH); TX(day_,0,38,150,'#2a1f3d')
def polaroid(x,y,s,rot,fn,k=1,bg=('#8fd0ff','#ffe6c0')):
    if k<=.01: return
    with T(x,y,rot,s*k):
        R(-100,-110,200,236,'#fffdf4',6,5,sh=(-8,-8)); rect(-84,-94,168,160,lin(0,-94,0,66,*bg))
        with clip([(-84,-94),(84,-94),(84,66),(-84,66)]): fn()
        P([(-84,-94),(84,-94),(84,66),(-84,66)],None,4)
def cameraP(x,y,s,rot=0,fl=0):
    with T(x,y,rot,s): R(-78,-48,156,100,'#3a4066',7,14,sh=(-10,-8)); R(-34,-70,68,26,'#5d6886',6,6); EL(0,4,40,40,'#8fa0c4',6); EL(0,4,27,27,rad(-8,-6,34,'#9ad4ff','#2a3f80'),5); EL(-9,-6,6,5,WH,0); EL(56,-28,9,9,'#ff5a4d',4)
    if fl: GL.radial(x,y,700*s,'#ffffff',fl); LI.radial(x,y,900,'#ffffff',fl*.8)
def bike(x,y,s,t=0,c='#e0483c'):
    with T(x,y,0,s):
        for q in(-62,62): EL(q,-36,36,36,None,8); EL(q,-36,30,30,None,3,col='#aab4cc'); [L([(q,-36),(q+30*math.cos(t*4+a),-36+30*math.sin(t*4+a))],2.5,'#8a93b0') for a in(0,1.57,3.14,4.71)]
        for a,b in(((-62,-36),(-14,-92)),((-14,-92),(40,-92)),((40,-92),(4,-36)),((4,-36),(-62,-36)),((-14,-92),(4,-36)),((40,-92),(62,-36)),((40,-92),(34,-122)),((-14,-92),(-18,-110))): L([a,b],13,K); L([a,b],6,c)
        L([(20,-124),(48,-120)],9); L([(-36,-112),(-2,-112)],12)
def trainp(x,y,s,t,labels=()):
    with T(x,y,0,s):
        for i in range(max(1,len(labels))):
            q=430*i; R(q-200,-230,400,190,lin(0,-230,0,-40,lite(CO[(i*3+1)%8],.15),dark(CO[(i*3+1)%8],.15)),8,22,sh=(-10,-10)); L([(q-230,-70),(q-200,-70)],12)
            [R(q-170+92*j,-200,66,60,'#dff1ff',5,8) for j in range(4)]
            if labels: TX(labels[i],q,-96,70,WH,st=7,sc=K)
            for j in(-120,120): EL(q+j,-36,34,34,'#3a4066',7); EL(q+j,-36,12,12,'#d5dcec',4); L([(q+j,-36),(q+j+26*math.cos(-t*14),-36+26*math.sin(-t*14))],5,'#d5dcec')
FUT=dict(HERO,top='#7a4fd8',arm='#7a4fd8',glasses=True,shoe='#ffb21c')
def handpos(x,y,s,A,E,sd=1):
    A,E=math.radians(A),math.radians(E); X=35*sd+76*sd*(math.sin(A)+math.sin(A+E)); Y=-295+76*(math.cos(A)+math.cos(A+E)); return (x+s*X,y+s*Y)
def night(a=.8): AMB('#5a5aa0'); LI.radial(1650,300,560,'#5a6ab0',a); LI.poly([(1500,490),(1800,490),(1350,1100),(800,1100)],'#30386a',a); G0(); GL.radial(1740,190,160,'#5a5230',.9)
def beard(col='#e8ecf5',w=1.):
    P([(-56*w,-366),(-54,-334),(-30,-304),(0,-290),(30,-304),(54,-334),(56*w,-366),(30,-344),(0,-336),(-30,-344)],col,6,sm=False,sh=(-6,-5))
OLD=dict(HERO,hc='#e8ecf5',glasses=True)
def portal(x,y,s,t,c=('#fff2ff','#b48cff','#5a2fc0'),label=None):
    with T(x,y,0,s,s*1.45):
        EL(0,0,150,150,rad(0,0,155,*c),10)
        for i in range(3):
            q=[((30+34*i+18*j/9)*math.cos(t*(3-.6*i)+j*.42+i*2),(30+34*i+18*j/9)*math.sin(t*(3-.6*i)+j*.42+i*2)) for j in range(10)]; L(q,8,WH,a=.75,sm=True)
    GL.radial(x,y,330*s,'#4a2a8a',.9)
def sea_(): rect(-90,-10,180,90,lin(0,-10,0,70,'#4fc0e0','#2f86c8')); EL(40,-50,20,20,'#ffcf3f',3); [L(Q((q,20),(q+18,12),(q+36,20),4),4,WH,sm=True) for q in(-70,-20,30)]
def bike_(): rect(-90,30,180,50,'#8fd46a'); bike(0,44,.8)
def pal_(): rect(-90,20,180,60,'#8fd46a'); bust(-34,60,.42,HERO,0,'joy'); bust(36,60,.42,crowd(4),0,'joy')
def road_(): rect(-90,0,180,80,'#8fd46a'); P([(-18,0),(18,0),(60,80),(-60,80)],'#8a93b0',4); L([(0,8),(0,70)],5,'#ffd23f')
def food_(): P(rr(-56,26,112,24,12),'#f0a04a',4); R(-58,10,116,18,'#7a4028',4,6); P([(-62,10),(-40,18),(-20,9),(0,18),(20,9),(40,18),(62,10),(58,0),(-58,0)],'#8fd14f',4); P(Q((-58,0),(-58,-56),(0,-56),6)+Q((0,-56),(58,-56),(58,0),6),'#ffb35c',4); [EL(q,w_,4,3,'#fff4d8',0) for q,w_ in((-24,-24),(0,-36),(24,-24))]
def place_(): P([(-90,66),(-40,-40),(0,10),(30,-60),(90,66)],'#59b27a',5); EL(-50,-66,15,15,'#ffcf3f',3)

def rule(t,n): gtitle('١٢٣'[n-1],1720,150,220,pl(t,.25))
def ask_end(t,p,title,full,done,D_=HERO,size=160):
    """question + comment card; call when t>=p[1]-.1"""
    pt=eo(on(t,p[2]-.1,.4)); q=eo(on(t,p[1]+.05,.4)); cam(960,560,1.0); stg()
    fig(t,x=500,y=935,s=1.22,mood='happy' if t<p[2] else 'joy',look=0 if t<p[2] else .7,la=(lp(9,35,q),lp(7,-88,q)),ra=(lp(lp(9,45,q),88,pt),lp(lp(7,80,q),4,pt)),hk=('fist','open' if pt<.5 else 'point')); comment(t,p[1]+.25,full,p[2]+done,1280,560,D_)
    AMB('#7c78a4'); LI.radial(960,540,900,'#4a4058',.8); G0(); GL.radial(1270,540,560,'#2a2a5a',.7); return lambda:gtitle(title,960,150,size,pl(t,p[1]+.4))
def bulb(x,y,s,on_=1,rot=0,k=1):
    if k<=.01: return
    with T(x,y,rot,s*k):
        EL(0,0,64,64,rad(-16,-18,90,WH,'#ffe98a','#ffc23f') if on_ else '#c4cbdc',8,sh=(-10,-8)); L([(-18,18),(-8,-12),(0,8),(8,-12),(18,18)],6); R(-26,56,52,42,'#aab8d8',6,6); L([(-24,70),(24,70)],5); L([(-24,84),(24,84)],5)
        if on_: [L([(92*math.cos(a),92*math.sin(a)),(124*math.cos(a),124*math.sin(a))],10,'#ffd23f') for a in np.linspace(-3.5,.36,7)]
def heartp(x,y,s,c='#ff4a6a',rot=0):
    with T(x,y,rot,s): P([(0,84),(-84,4),(-72,-56),(-34,-68),(0,-38),(34,-68),(72,-56),(84,4)],c,10,sh=(-14,-10)); EL(-40,-34,14,11,WH,0,a=.7)
def bell(x,y,s,rot=0,c='#ffcf3f'):
    with T(x,y,rot,s): EL(0,58,18,18,'#d98a1c',6); P([(-70,50),(-52,20),(-46,-30),(-20,-66),(20,-66),(46,-30),(52,20),(70,50)],lin(-60,0,60,0,'#fff2a8',c,'#e0901c'),8,sh=(-12,0)); EL(0,-74,12,12,c,6)
def batteryp(x,y,s,v,c=None):
    c=c or mix('#ff4a3c','#35c46a',cl(v*1.3-.1))
    with T(x,y,0,s): R(-110,-55,220,110,'#2a2560',9,20,sh=(-10,-8)); R(112,-24,20,48,'#2a2560',7,5); w=200*cl(v); w>12 and R(-100,-45,w,90,lin(0,-45,0,45,lite(c,.35),c),0,13)
def carp(x,y,s,t,v=1,D_=None,mood='scared',c='#f2604c'):
    with T(x,y+3*math.sin(t*30)*v,0,s):
        if D_ is not None: bust(-20,-150,.72,D_,t,mood,-.6)
        P([(-300,-60),(-292,-130),(-190,-150),(-110,-160),(110,-160),(170,-150),(290,-140),(300,-60)],lin(0,-160,0,-40,lite(c,.25),dark(c,.12)),9,sh=(-16,-14)); L([(-110,-160),(-150,-250)],12); EL(-280,-104,18,16,'#fff2a8',6); R(268,-118,26,30,'#ff4a3c',5,4); L([(30,-150),(30,-66)],5,a=.5)
        for q in(-180,180): EL(q,-44,58,58,'#2a2f4a',8); EL(q,-44,28,28,'#d5dcec',6); a=-t*16*v; [L([(q,-44),(q+26*math.cos(a+k),-44+26*math.sin(a+k))],5,'#6a7492') for k in(0,2.09,4.19)]
def catp(x,y,s,t,look=0,c='#ff9a4a',mood='neutral'):
    with T(x,y,0,s):
        L(Q((90,-30),(190,-40+20*math.sin(t*3)),(160,-170+16*math.sin(t*2.2)),10),34,K,sm=True); L(Q((90,-30),(190,-40+20*math.sin(t*3)),(160,-170+16*math.sin(t*2.2)),10),21,c,sm=True)
        P([(-80,0),(-88,-90),(-50,-170),(50,-170),(92,-90),(96,0)],rad(-20,-110,150,lite(c,.3),c,dark(c,.2)),8,sm=False,sh=(-14,0)); [EL(q,-8,30,18,lite(c,.4),6) for q in(-44,40)]
        for sd in(-1,1): P([(sd*84,-250),(sd*92,-350),(sd*24,-300)],c,8)
        EL(0,-230,98,86,rad(-20,-250,130,lite(c,.35),c),8,sh=(-12,-10)); 
        with T(0,-238): eyes(88,mood,t,look,0,c)
        P([(-10,-214),(10,-214),(0,-202)],'#ff5a78',4); L(Q((-20,-190),(-10,-180),(0,-196),5)+Q((0,-196),(10,-180),(20,-190),5),5,sm=True); [L([(sd*48,-206+12*j),(sd*118,-214+20*j)],4) for sd in(-1,1) for j in(0,1)]
def page(x,y,w,h,rot=0,k=1,lines=(),title=None,size=64,wr=None,holes=False):
    """paper; lines = [(text, progress)]"""
    if k<=.01: return
    with T(x,y,rot,k):
        R(-w/2,-h/2,w,h,'#fffdf4',9,8,sh=(-14,-12)); y0=-h/2+70
        if title: TX(title,0,y0,size*1.15,'#7a4fd8'); y0+=size*1.6
        for s,u in lines:
            L([(-w/2+36,y0+size*.62),(w/2-36,y0+size*.62)],3,'#b9c4e0')
            if u>0:
                r_=w/2-40
                with clip([(r_-(w-80)*u,y0-size),(r_,y0-size),(r_,y0+size),(r_-(w-80)*u,y0+size)]): TX(s,0,y0,size,'#2a1f3d')
                if u<1:
                    with T(r_-(w-80)*u,y0+size*.4,.5): P([(0,0),(-10,-26),(-10,-170),(10,-170),(10,-26)],'#ffb21c',6); P([(0,0),(-10,-26),(10,-26)],'#ffe6c0',4)
            y0+=size*1.55
def clockf(x,y,r,h_,m_,k=1):
    """wall clock, h_ hours (float), m_ minutes"""
    if k<=.01: return
    with T(x,y,0,k): EL(0,0,r,r,rad(-r*.3,-r*.3,r*1.5,WH,'#fff4dc','#d9c9a8'),r*.09,sh=(-10,-9)); [L([(r*.84*math.sin(q),-r*.84*math.cos(q)),(r*.7*math.sin(q),-r*.7*math.cos(q))],r*.06) for q in np.linspace(0,5.76,12)]; a=h_*math.pi/6; b=m_*math.pi/30; L([(0,0),(r*.45*math.sin(a),-r*.45*math.cos(a))],r*.12); L([(0,0),(r*.66*math.sin(b),-r*.66*math.cos(b))],r*.075,'#f0343c'); EL(0,0,r*.08,r*.08,'#f0343c',0)
def binp(x,y,s,lid=0):
    with T(x,y,0,s):
        P([(-90,-210),(90,-210),(70,0),(-70,0)],lin(-90,0,90,0,'#8fa0c4','#5d6b94'),8,sh=(-14,0)); [L([(q,-190),(q*.8,-16)],6,'#4a567c') for q in(-45,0,45)]
        with T(-100,-214,-lid): R(0,-24,200,28,'#aab8d8',7,8); R(70,-44,60,24,'#aab8d8',6,8)
def meter(x,y,h,k,c,s,size=72):
    R(x-62,y-h,124,h,'#2a2560',8,20)
    with clip(rr(x-54,y-h+8,108,h-16,16)): rect(x-54,y-(h-8)*k,108,h*k,lin(0,y-h*k,0,y,lite(c,.3),c))
    [L([(x-58,y-h*q),(x-30,y-h*q)],5,WH,a=.6) for q in(.25,.5,.75)]; TX(s,x,y+58,size,WH,st=8,sc=K)
RES=dict(FO('#36c7b0','curly','#7a5a48',glasses=True),top='#f4f7ff')
def floorb(c0,c1,y=900): rect(-MX,y,W+2*MX,400,lin(0,y,0,1200,c0,c1)); L([(-MX,y),(W+MX,y)],7)
def ar(n): return ''.join('٠١٢٣٤٥٦٧٨٩'[int(q)] if q.isdigit() else q for q in str(n))
def lamps(): [GL.radial(lx,382,190,'#5a4418',.6) for lx in(60,760,1460)]

F={}
import os
TM=json.load(open('timing.json')) if os.path.exists('timing.json') else []
def new(): s=C.ImageSurface(C.FORMAT_RGB24,W,H); g.c=C.Context(s); g.s=s; return s
def frame(n,i,cap=True):
    s=TM[n]; t=i/30; g.b=int(t*6)+n; D=s['frames']/30; c=g.c=C.Context(g.s)
    c.save(); ov=F[s['name']](t,[q[0] for q in s['ph']],D,[q[1] for q in s['ph']]); c.restore(); g.s.flush()
    a=np.frombuffer(g.s.get_data(),np.uint8).reshape(H,W,4); cv2.multiply(a,LI.arr(7),dst=a,scale=1/128)
    if GL.used: cv2.add(a,GL.arr(8),dst=a)
    g.s.mark_dirty(); c=g.c=C.Context(g.s); c.save(); ov(); c.restore()
    if cap:
        for q in s['ph']:
            if q[0]-.05<=t<q[1]+.2: caption(q[2]); break
    f=min(on(t,0,.11) if n else 1,1 if n==len(TM)-1 else on(D-t,0,.09))
    if f<1: rect(0,0,W,H,'#0d0826',(1-f)*.9)
    g.s.flush(); cv2.multiply(a,PAPER,dst=a,scale=1/250); g.s.mark_dirty(); return a
