from eng import *
def planks(y0,y1,c1,c2,seed=1,vx=960):
    rect(-MX,y0,W+2*MX,y1-y0,lin(0,y0,0,y1,c1,c2))
    for i in range(-14,15): xb=vx+i*230; xt=vx+i*95; L([(xt,y0),(xb,y1)],3,dark(c2,.45),a=.55)
    r=np.random.RandomState(seed)
    for i in range(40): u=r.rand(); y=lp(y0,y1,u*u); x=r.uniform(-MX,W+MX); L([(x,y),(x+r.uniform(30,120),y)],2.5,dark(c2,.4),a=.35)
    brush(-MX,y0,W+2*MX,y1-y0,lite(c1,.4),40,0,260,10,.10,seed)
def window(x,y,w,h,sky,frame='#8a5a3a',inside=None):
    R(x-16,y-16,w+32,h+32,frame,6,8,sh=(-6,-6))
    with clip(rr(x,y,w,h,4)): rect(x,y,w,h,sky); inside and inside()
    R(x,y,w,h,None,5,4); L([(x+w/2,y),(x+w/2,y+h)],12,frame); L([(x,y+h*.45),(x+w,y+h*.45)],12,frame); L([(x+w/2-6,y),(x+w/2-6,y+h)],3); L([(x+w/2+6,y),(x+w/2+6,y+h)],3); R(x-30,y+h+14,w+60,24,lite(frame,.15),5,6)
def curtain(x,w,y0,y1,col,d=1,folds=5):
    p=[(x,y0),(x+w*d,y0)]+Q((x+w*d,y0),(x+w*.75*d,lp(y0,y1,.5)),(x+w*.9*d,y1),8)+[(x,y1)]
    P(p,lin(x,0,x+w*d,0,dark(col,.3),lite(col,.12),dark(col,.15)),6,sh=(-10*d,0))
    for i in range(1,folds): u=i/folds; L(Q((x+w*d*u,y0+6),(x+w*.78*d*u,lp(y0,y1,.5)),(x+w*.9*d*u,y1-6),8),4 if i%2 else 7,dark(col,.45),a=.7,sm=True)
def books_row(x,y,w,seed):
    r=np.random.RandomState(seed); q=x
    while q<x+w-20:
        bw=r.randint(15,34); h=r.randint(62,98); c=CO[r.randint(8)]
        if r.rand()<.12: q+=bw; continue
        R(q,y-h,bw,h,lin(q,0,q+bw,0,lite(c,.1),dark(c,.35)),4,3); L([(q+5,y-h+16),(q+bw-5,y-h+16)],3,lite(c,.7)); q+=bw+1
def frame_(x,y,w,h,fn,fr='#6b452c'): R(x,y,w,h,fr,6,5,sh=(-5,-5)); R(x+12,y+12,w-24,h-24,'#fbf3df',4,2); fn(x+w/2,y+h/2)
def brain(x,y,s,col='#ff8fa3',t=0,glow=0):
    with T(x,y,0,s):
        P([(-20,70),(6,130),(44,132),(40,60)],dark(col,.2),6,sh=(-7,0)); EL(70,72,52,34,lin(20,60,120,100,dark(col,.08),dark(col,.35)),6); [L(Q((28,58+14*i),(75,66+14*i),(116,56+14*i),6),3,dark(col,.5),sm=True) for i in range(3)]
        cs=[(130*math.cos(a)*1.02,82*math.sin(a)-8,46) for a in np.linspace(math.pi*.92,2.12*math.pi,9)]+[(-70,38,48),(0,44,44),(70,34,46)]
        for a,b,q in cs: EL(a,b,q+6,q+5,K,0)
        EL(0,-10,140,88,col,0)
        for a,b,q in cs: EL(a,b,q,q,rad(a-14,b-18,q*1.4,lite(col,.45),col,dark(col,.12)),0,amp=0)
        EL(0,-6,118,68,rad(-30,-40,170,lite(col,.3),col,dark(col,.14)),0)
        o=dark(col,.52)
        for p in(((-120,-20),(-80,-60),(-50,-14)),((-100,30),(-60,0),(-30,40)),((-60,-92),(-30,-50),(-64,-34)),((-10,-100),(20,-66),(-14,-40)),((-20,-30),(24,-10),(6,26)),((40,-96),(80,-60),(44,-30)),((40,-6),(84,-22),(76,24)),((104,-60),(100,-20),(132,-6)),((-30,60),(10,40),(44,62)),((10,8),(40,30),(80,44)),((-130,14),(-104,2),(-92,-24))): L(Q(*p,8),6,o,sm=True)
def hall():
    rect(-MX,-MY,W+2*MX,1200,lin(0,0,0,800,'#f7dcae','#eab27c','#cf8a5c')); brush(-MX,-MY,W+2*MX,900,'#fff0cf',90,.05,300,40,.12,3); brush(-MX,-MY,W+2*MX,900,'#a8553c',60,.05,260,30,.07,4)
    for i in range(14): L([(-MX+180*i,-MY),(-MX+180*i,470)],3,'#b06a44',a=.35)
    R(500,40,920,330,'#5b3b2a',7,8,sh=(-8,-8)); R(522,62,876,286,lin(500,60,1400,350,'#2f6b57','#24523f','#2c6650'),4,4); brush(522,62,876,286,'#d8f0e2',40,.2,300,26,.05,7)
    c='#e9f5ea'; L([(580,130),(760,130)],5,c,a=.8); L(Q((580,300),(650,150),(740,290),10),5,c,a=.75,sm=True); L([(575,310),(760,310)],4,c,a=.7); L([(575,310),(575,170)],4,c,a=.7)
    for i in range(4): L([(860,130+46*i),(1040+30*(i%2),130+46*i)],4,c,a=.65)
    EL(1250,200,62,62,None,4,col=c,a=.75); L([(1250,200),(1250,150)],4,c,a=.7);L([(1250,200),(1290,215)],4,c,a=.7); R(1000,352,140,14,'#7a5138',4,3)
    sky=lambda x:lin(0,70,0,480,'#7ccbff','#d9f3ff')
    def ins(x):
        def f(): cloudp([(x+60,200,34),(x+105,185,46),(x+160,205,34)],'#ffffff',0); EL(x+40,520,120,110,'#69b45a',5); EL(x+190,540,120,110,'#4f9d4a',5)
        return f
    for x in(-20,1640): window(x,70,300,420,sky(x),inside=ins(x)); 
    for x,w in((-70,96),(1590,96)): curtain(x,w,40,560,'#d8543f'); curtain(x+400,w,40,560,'#d8543f',-1)
    for x in(420,960,1500): L([(x,-MY),(x,-8)],6); P([(x-80,34),(x-30,-14),(x+30,-14),(x+80,34)],lin(x-80,0,x+80,0,'#ffcf57','#f39a2c'),6); EL(x,36,34,12,'#fff6cf',5)
    planks(800,1210,'#c98552','#8d4f33',2)
    rect(-MX,560,W+2*MX,250,lin(0,560,0,810,'#b9744b','#99573b')); L([(-MX,808),(W+MX,808)],7)
def deskrow(y,x0,x1,h=118):
    P([(x0,y),(x1,y),(x1+14,y+24),(x0-14,y+24)],lin(0,y,0,y+24,'#f0b878','#d18e55'),6,seed=30); R(x0-4,y+24,x1-x0+8,h,lin(0,y+24,0,y+h,'#b76e43','#8c4d33'),6,3,seed=31)
    n=int((x1-x0)/210)
    for i in range(1,n): x=lp(x0,x1,i/n); L([(x,y+30),(x,y+h+18)],4,'#6d3826')
    L([(x0+8,y+34),(x1-8,y+34)],4,'#e0a06b',a=.6)
def city(y,seed,cols,hmin,hmax,wn=True,lw=5,lit=.5):
    r=np.random.RandomState(seed); x=-MX-20
    while x<W+MX:
        w=r.randint(120,240); h=r.randint(hmin,hmax); c=cols[r.randint(len(cols))]
        P([(x,y),(x,y-h),(x+w,y-h),(x+w,y)],lin(x,y-h,x+w*.6,y,lite(c,.1),c,dark(c,.25)),lw)
        if r.rand()<.5: R(x+w*.3,y-h-30,w*.25,30,dark(c,.1),lw,2)
        elif r.rand()<.6: L([(x+w*.5,y-h),(x+w*.5,y-h-60)],lw); EL(x+w*.5,y-h-62,5,5,'#ff5a4d',0)
        if wn:
            for a in range(int((w-30)/40)):
                for b in range(int((h-30)/48)):
                    on_=r.rand()<lit; R(x+20+40*a,y-h+22+48*b,22,28,('#ffe08a' if r.rand()<.7 else '#ffc05c') if on_ else dark(c,.35),3 if lw>3 else 2,2)
        x+=w-4
def street():
    rect(-MX,-MY,W+2*MX,1000,lin(0,-60,0,760,'#2a2468','#5a3b9a','#c45a93','#ffab6b')); brush(-MX,-MY,W+2*MX,760,'#ffd2a8',70,.04,420,34,.08,5)
    r=np.random.RandomState(3)
    for i in range(70): EL(r.uniform(-MX,W+MX),r.uniform(-MY,330),r.uniform(1.5,4),None,'#fff3cf',0,amp=0)
    EL(1540,150,64,64,rad(1520,130,90,'#fffbe0','#ffe9a3','#ffd36b'),0); 
    city(640,5,['#5a4296','#6b4aa3','#4b3a88'],180,430,True,3,.35); g.c.new_path(); rect(-MX,300,W+2*MX,360,lin(0,300,0,660,('#ff9a6b',0),('#ff9a6b',.35)))
    city(770,11,['#e0714f','#3f7fbf','#d9a441','#4aa38a','#b4578c','#7a62c9'],230,460,True,6,.55)
    for i,c in enumerate(('#f2604c','#36a5c7','#ffb52e','#7a62c9','#3fae7a')):
        x=-120+470*i; R(x,560,360,215,dark(c,.35),6,4); R(x+20,640,190,130,lin(x,640,x+190,770,'#ffeeb0','#ffc768'),6,3); R(x+240,630,90,145,dark(c,.5),6,3); EL(x+312,705,5,5,'#ffd84a',2)
        for j in range(9): P([(x-10+42*j,560),(x+32+42*j,560),(x+34+44*j-4*j*.2,606),(x-14+44*j,606)],c if j%2 else '#fff4df',4); EL(x+10+43*j,606,21,11,c if j%2 else '#fff4df',4,a0=0,a1=math.pi)
        [R(x+36+58*j,690,38,60,CO[(i+j*3)%8],4,4) for j in range(3)]
    rect(-MX,772,W+2*MX,60,lin(0,772,0,832,'#d9b9b0','#b58d95')); L([(-MX,774),(W+MX,774)],6)
    rect(-MX,832,W+2*MX,400,lin(0,832,0,1200,'#a88596','#75587f')); L([(-MX,832),(W+MX,832)],5)
    for i in range(-10,20): L([(960+(i-5)*150,832),(960+(i-5)*330,1210)],3,'#5c4468',a=.5)
    for y in(880,945,1040): L([(-MX,y),(W+MX,y)],3,'#5c4468',a=.5)
    brush(-MX,832,W+2*MX,380,'#ffd2b0',50,0,220,12,.10,8)
    for x in(60,760,1460,2060): lamp(x,846)
    for x in(420,1130,1800): tree(x,842,.8,'#3f8f6a')
def lamp(x,y,h=430):
    L([(x,y),(x,y-h)],16,K); L([(x,y),(x,y-h)],7,'#4a4f7c'); R(x-20,y-22,40,24,'#4a4f7c',5,4); P([(x-26,y-h-6),(x+26,y-h-6),(x+18,y-h-62),(x-18,y-h-62)],lin(0,y-h-60,0,y-h,'#fffbe0','#ffd76b'),6); P([(x-26,y-h-62),(x+26,y-h-62),(x,y-h-88)],'#4a4f7c',5)
def tree(x,y,s,c):
    with T(x,y,0,s):
        P([(-16,4),(-9,-150),(9,-150),(16,4)],lin(-16,0,16,0,'#9a6242','#6b3f2e'),6,sh=(-5,0)); cs=[(-62,-190,56),(0,-240,74),(62,-190,56),(-22,-160,54),(30,-158,50)]
        for a,b,q in cs: EL(a,b,q+6,q+6,K,0)
        for a,b,q in cs: EL(a,b,q,q,rad(a-18,b-24,q*1.5,lite(c,.35),c,dark(c,.25)),0)
        for a,b in((-60,-210),(0,-270),(20,-220),(60,-200),(-20,-180)): L(Q((a-12,b),(a,b+9),(a+12,b),5),4,dark(c,.35),sm=True)
def bedroom():
    rect(-MX,-MY,W+2*MX,1200,lin(0,0,1920,700,'#5b54ad','#4a4798','#38377d')); brush(-MX,-MY,W+2*MX,900,'#8c84dd',70,.05,320,36,.10,3)
    for i in range(18):
        for j in range(6): star(-100+130*i+(j%2)*65,40+130*j,7,'#7a74cc',0)
    def ins(): 
        for i in range(16): EL(1500+(i*73)%330,110+(i*47)%220,3,3,'#fff6cf',0)
        EL(1740,190,44,44,rad(1725,175,60,'#fffbe0','#ffe9a3'),0); r=np.random.RandomState(2)
        for i in range(8): x=1470+48*i; h=r.randint(60,150); R(x,500-h,46,h,'#2c2a63',3,1); [R(x+8+14*a,510-h+20*b,7,9,'#ffd76b',0,1) for a in range(2) for b in range(int(h/24)) if r.rand()<.6]
    window(1480,90,340,400,lin(0,90,0,490,'#1b1c55','#4b4aa8'),'#b98a5e',ins); curtain(1420,90,60,560,'#3d6fc4'); curtain(1880,90,60,560,'#3d6fc4',-1)
    R(-40,330,330,26,'#a8764c',6,4,sh=(-4,-4)); books_row(-30,330,230,4); EL(250,300,22,26,'#ffb35c',5); L([(250,276),(244,250),(262,240)],6,'#4aa36b')
    frame_(60,60,170,210,lambda x,y:(EL(x,y-20,34,34,'#ffcf3f',5),P([(x-60,y+66),(x-14,y+10),(x+16,y+40),(x+34,y+22),(x+60,y+66)],'#59b27a',5)))
    planks(850,1210,'#8a5f8f','#5f3f70',4); EL(960,1010,760,110,lin(200,0,1700,0,'#d85a7a','#b5446b'),7); EL(960,1010,640,84,None,6,col='#ffc2a8')
    # nightstand + clock
    R(1600,650,210,220,lin(1600,0,1810,0,'#c88a58','#97603f'),7,8,sh=(-9,-6)); R(1622,690,166,70,'#a86f48',5,5); EL(1705,725,9,9,'#ffd84a',4); R(1622,775,166,70,'#a86f48',5,5); EL(1705,810,9,9,'#ffd84a',4)
def labbg():
    rect(-MX,-MY,W+2*MX,1200,lin(0,0,0,850,'#c9f0ea','#9fdcd4','#78c0bd')); brush(-MX,-MY,W+2*MX,900,'#ffffff',80,.05,320,36,.12,3)
    for i in range(12): L([(-MX+200*i,-MY),(-MX+200*i,860)],3,'#5aa5a5',a=.35)
    R(-MX,620,W+2*MX,240,lin(0,620,0,860,'#5fb0b0','#3f8b92'),6,2); L([(-MX,640),(W+MX,640)],4,'#a7e4de')
    frame_(110,90,300,360,lambda x,y:brain(x,y-10,.75)); 
    frame_(470,120,220,280,lambda x,y:[R(x-70+46*i,y+80-h,32,h,c,4,3) for i,(h,c) in enumerate(((60,'#ff8a3d'),(110,'#36c7b0'),(150,'#9a6bff')))],'#3c5a8a')
    R(770,90,560,330,'#48607f',7,8,sh=(-7,-7)); R(790,110,520,290,lin(790,110,1310,400,'#5c89b5','#9cc9e6','#5c89b5'),5,4)
    for x in(900,1100): P([(x,112),(x+70,112),(x-40,398),(x-110,398)],WH,0,a=.18)
    R(1430,150,400,720,'#f4d9a8',7,6); 
    L([(200,-MY),(200,0)],5)
    planks(858,1210,'#d9d3e6','#9f97bd',4)
    R(60,560,360,26,'#e8eef5',6,4); R(80,586,26,280,'#8aa2bd',6,3); R(370,586,26,280,'#8aa2bd',6,3)
    for i,c in enumerate(('#ff6b9d','#4db6ff','#8fd14f')): x=130+90*i; P([(x-12,470),(x+12,470),(x+12,505),(x+34,556),(x-34,556),(x-12,505)],'#eefaff',5); P([(x-17,522),(x+17,522),(x+32,554),(x-32,554)],c,0); 
def stagebg():
    rect(-MX,-MY,W+2*MX,1400,rad(960,420,1300,'#6a3fc0','#3b2487','#1d1452','#120c38'))
    for i in range(24): a=i*math.pi/12; P([(960,420),(960+1700*math.cos(a),420+1700*math.sin(a)),(960+1700*math.cos(a+.13),420+1700*math.sin(a+.13))],WH,0,a=.035,amp=0)
    r=np.random.RandomState(7)
    for i in range(46): q=r.uniform(8,60); EL(r.uniform(-MX,W+MX),r.uniform(-MY,H+MY),q,q,('#b48cff','#ff8fd0','#7fd0ff')[i%3],0,a=r.uniform(.04,.16),amp=0)
def theatre():
    rect(-MX,-MY,W+2*MX,1200,lin(0,0,0,800,'#3a1030','#6b1a3c','#4a1236')); 
    for i in range(24): x=-MX+100*i; rect(x,-MY,50,940,lin(x,0,x+50,0,('#000000',.22),('#ff6b7a',.10)))
    planks(790,1210,'#d28a4e','#7d4429',3); L([(-MX,790),(W+MX,790)],8)
    for d,x in((1,-MX),(-1,W+MX)): curtain(x,520,-MY,880,'#d62f45',d,8)
    for i in range(9): x=-MX+260*i; P(Q((x,-MY),(x+130,230),(x+260,-MY),12),lin(0,-60,0,110,'#a81f38','#f04a5c'),7); L(Q((x+6,-MY+20),(x+130,206),(x+254,-MY+20),12),7,'#ffcf57',sm=True)
    for i in range(16): x=-100+142*i; EL(x,1085,34,20,'#ffdf8a',6)
def savanna():
    rect(-MX,-MY,W+2*MX,1000,lin(0,-80,0,700,'#0f1244','#2b2470','#7a3a86','#f0714f')); r=np.random.RandomState(5)
    brush(-300,60,2600,300,'#a9b8ff',60,-.25,520,70,.05,2)
    for i in range(170): q=r.uniform(1.2,4.5); EL(r.uniform(-MX,W+MX),r.uniform(-MY,480),q,q,('#fff6cf','#cfe0ff')[i%2],0,amp=0,a=r.uniform(.5,1))
    EL(330,170,70,70,rad(310,150,100,'#fffdf0','#ffedb0','#ffd777'),0); EL(312,160,12,10,'#f0d088',0);EL(352,192,16,13,'#f0d088',0)
    P([(-MX,700),(-60,560),(160,620),(420,520),(700,640),(1000,560),(1300,650),(1600,530),(1900,630),(W+MX,570),(W+MX,900),(-MX,900)],'#4a2a6b',0,sm=True); P([(-MX,760),(200,680),(600,730),(1100,670),(1500,740),(W+MX,680),(W+MX,950),(-MX,950)],'#5b2f5e',0,sm=True)
    def acacia(x,y,s):
        with T(x,y,0,s):
            c='#2a1638'
            L(Q((0,0),(-14,-120),(10,-190),8),26,c,sm=True); L(Q((0,-130),(60,-190),(110,-250),8),13,c,sm=True); L(Q((-4,-140),(-60,-200),(-90,-246),8),13,c,sm=True)
            for a,b,w in((-90,-262,130),(20,-290,150),(120,-262,110)): EL(a,b,w,34,c,0)
            for a,b,w in((-90,-268,110),(20,-298,128),(120,-268,92)): EL(a,b,w,20,'#4a2650',0)
    acacia(1650,760,1.35); acacia(150,730,.9); acacia(720,700,.45)
    rect(-MX,740,W+2*MX,480,lin(0,740,0,1100,'#a8583f','#6b3140')); L([(-MX,742),(W+MX,742)],6); brush(-MX,740,W+2*MX,460,'#ffb070',70,0,260,14,.12,6)
    for i in range(40): x,y=r.uniform(-MX,W+MX),r.uniform(770,1150); [L([(x,y),(x+a,y-26)],4,'#5a2b38') for a in(-10,0,11)]
    for x in(1240,1450): P([(x-110,770),(x,610),(x+110,770)],lin(x-110,0,x+110,0,'#c98552','#7d4429'),7,sh=(-20,0)); P([(x-26,770),(x,712),(x+26,770)],'#2a1638',5); [L([(x-100+22*i,762),(x,618)],3,'#6b3a28') for i in range(1,9)]
def archive():
    rect(-MX,-MY,W+2*MX,1200,lin(0,0,0,900,'#33446b','#4a5f8a','#2c3a5e')); brush(-MX,-MY,W+2*MX,900,'#9ab4e0',60,.05,320,36,.07,3)
    r=np.random.RandomState(6)
    for i in range(9):
        x=-150+252*i; R(x,-60,236,920,lin(x,0,x+236,0,'#7f98c4','#5e78a8','#435a87'),7,6,sh=(-12,0))
        for j in range(6): y=-40+150*j; R(x+14,y,208,134,lin(0,y,0,y+134,'#8ca6d2','#6780b0'),5,6,sh=(-6,-6)); R(x+74,y+26,88,34,'#fdf6e0',4,3); L([(x+86,y+43),(x+150,y+43)],3,'#8fa0c4'); R(x+88,y+82,60,16,'#c7d5ee',4,6)
    planks(858,1210,'#6d83b5','#3c4d7d',4)
    for x in(420,1500): L([(x,-MY),(x,60)],6); P([(x-90,120),(x-34,56),(x+34,56),(x+90,120)],'#f2604c',6,sh=(-9,-6)); EL(x,120,46,14,'#fff6cf',5)
