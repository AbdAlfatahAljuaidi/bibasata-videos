from eng import *
import eng
def fig(*a,**k):
    g.c.save(); eng.fig(*a,**k); g.c.restore()
# ---- sets
def room(wall,floor,t,winsky,cur=1,wx=300,celest=None):
    fill(wall); g.c.rectangle(0,860,W,220); g.c.set_source_rgba(*hx(floor)); g.c.fill(); L([(0,860),(W,860)],8,seed=30)
    if winsky:
        R(wx-150,190,300,360,winsky,9,6,seed=31)
        if celest: 
            g.c.save(); g.c.rectangle(wx-146,194,292,352); g.c.clip(); celest(); g.c.restore()
        L([(wx,190),(wx,550)],8);L([(wx-150,370),(wx+150,370)],8)
        # curtains: cur=1 closed
        for sd in(-1,1):
            w=lp(46,158,cur); x0=wx+sd*170; x1=x0-sd*w
            P([(x0,175),(x1,175),(x1+sd*8,585),(x0+sd*6,585)],RE,8,seed=32)
            for q in(.33,.66): L([(lp(x0,x1,q),185),(lp(x0,x1,q)+sd*5,575)],5)
        L([(wx-200,172),(wx+200,172)],16,BR)
def bed(t,x=960,y=860,bump=1,flat=0,blanket=CO,face_=None,armf=None,hm='sleep',dx=0,headup=0,tracks=0):
    """bed centred x, floor y; head at right"""
    with T_(x,y):
        for q in(-420,420): L([(q,-90),(q,-10)],22,BR)
        R(450,-330,46,300,BR,9,10); R(-496,-230,40,200,BR,9,10)
        R(-456,-190,906,110,WH,9,16); R(230,-245,200,70,CR,8,30)
        h=lp(86,16,flat)*bump+5*math.sin(t*2)*(1-flat)
        if headup>5: P([(272,-262-headup+50),(330,-262-headup+50),(350,-205),(200,-150),(215,-215)],OR,8,seed=9)
        with T_(300,-262-headup+(28 if flat else 0),lp(1.35,.1,cl(headup/70)),1,lp(1,.55,flat)): face(70,hm,t)
        p=[(-466,-110),(-460,-200)]+Q((-440,-205),(-330,-215-h*1.25),(-200,-205-h*.7),8)+Q((-190,-205-h*.7),(20,-215-h*1.35),(200,-212-h*.8),10)+[(222,-200),(226,-110)]
        P(p,blanket,9,seed=34)
        for i in range(5): EL(-380+130*i,-150,16,16,YE,0,seed=40+i)
        if tracks:
            for i in range(9): L([(-420+75*i,-222),(-395+75*i,-190)],12,K,a=tracks)
        if armf: armf()
def nightstand(x,y=860): R(x-85,y-190,170,190,TA,9,10,seed=36); R(x-60,y-160,120,55,BR,7,8); EL(x,y-132,9,9,YE,5)
def truck(x,y,t):
    with T_(x,y+4*math.sin(t*40)):
        R(-150,-420,620,340,OR,10,16); TX('زززز',160,-250,150,WH,'L',8,K)
        P([(-150,-330),(-330,-330),(-400,-210),(-410,-80),(-150,-80)],RE,10,seed=41); P([(-190,-295),(-310,-295),(-355,-210),(-190,-210)],SK,8)
        EL(-385,-130,18,24,YE,6)
        for q in(-280,60,330):
            EL(q,-60,72,72,K,0); EL(q,-60,34,34,WH,6); a=-t*14; L([(q-30*math.cos(a),-60-30*math.sin(a)),(q+30*math.cos(a),-60+30*math.sin(a))],8)
def desk(x,y=860,w=900,lap=True):
    R(x-w/2,y-300,w,40,TA,9,8,seed=44); R(x-w/2+30,y-260,60,258,BR,9,6); R(x+w/2-90,y-260,60,258,BR,9,6)
def books(x,y,n=3):
    for i in range(n): R(x-90+(i%2)*14,y-44*(i+1),180,44,(RE,GR,CO,YE,OR)[i%5],8,6,seed=46+i)
def outdoor(t,sky=SK,hill=None): fill(sky); g.c.rectangle(0,820,W,260); g.c.set_source_rgba(*hx(GR)); g.c.fill(); L([(0,820),(W,820)],9,seed=48)
def cloud(x,y,s):
    with T_(x,y,0,s):
        puff([(100,22,42),(30,-30,62),(-50,-14,56),(-105,24,40),(0,26,40)])
def flame(x,y,s,t,mood=1):
    with T_(x,y,0,s,s*(1+.06*math.sin(t*14))):
        w=10*math.sin(t*11)
        P(Q((0,0),(-105,-10),(-85,-100),8)+Q((-85,-100),(-75,-150),(-40+w,-190),6)+[(-20,-150)]+Q((-20,-150),(0,-210),(20+w,-255),6)+Q((20+w,-255),(50,-170),(80,-120),6)+Q((85,-110),(110,-10),(0,0),8),OR,9,seed=52)
        P(Q((0,-14),(-60,-20),(-36,-80),7)+Q((-20,-100),(0,-130),(12,-150),5)+Q((40,-90),(60,-20),(0,-14),7),YE,0,seed=53)
        for sd in(-1,1): EL(sd*24,-72,7,10,K,0)
        P([(18*math.cos(a),-48+18*math.sin(a)) for a in np.linspace(0,math.pi,8)],RE,5)
def glass(x,y,lv,rot=0):
    with T_(x,y,rot):
        P([(-30,-45),(30,-45),(23,45),(-23,45)],WH,0,a=.7)
        if lv>.02: P([(-23-6*lv,45-78*lv),(23+6*lv,45-78*lv),(22,43),(-22,43)],CO,0)
        P([(-30,-45),(30,-45),(23,45),(-23,45)],None,7)

def alarm(t,p,D):
    room(NV,'#3C4F92',t,'#16244d',.25,celest=lambda:(moon(330,300,60),)); EL(210,260,5,5,WH,0);EL(230,450,5,5,WH,0)
    ring=1 if .45<t<p[1]-.2 else 0; tr=p[2]+.55; u=(t-tr)/1.15; X=lp(2500,-900,u); fl=eo((1500-X)/500) if u>0 else 0
    flat=cl(fl) if u>0 else 0; flat=flat*(1-.35*back(on(t,tr+1.3,.4))) if u>1 else flat
    hm='sleep' if t<.6 else 'tired' if t<tr-.3 else 'shock' if flat<.3 else 'dead'
    nightstand(1640); clock(1640,565,82,7,0,t,ring)
    bed(t,900,860,flat=cl(flat),hm=hm,tracks=cl(flat*1.2) if X<900 else 0)
    if t<.6: zzz(1260,480,t+1)
    if p[1]<=t<p[2]+.2:
        n=1+int(7.99*on(t,p[1]+.1,1.2)); k=back(on(t,p[1],.3))*(1-on(t,p[2]-.1,.2))
        TX('٠١٢٣٤٥٦٧٨'[n]+(' ساعات نوم' if n>2 else ' ساعة نوم' if n==1 else ' ساعتين نوم') ,960,150,140,YE,'L',12,K,k)
    if u>0 and u<1.05: truck(X,790,t)
    if t>tr+1.2:
        for i in range(3): a=t*3+i*2.1; TX('★',1200+110*math.cos(a),470+28*math.sin(a),60,YE,'D')
def lazy(t,p,D):
    off=p[2]+1.55; dark=t>off; fill(NV if dark else YE); g.c.rectangle(0,860,W,220); g.c.set_source_rgba(*hx('#182850' if dark else OR)); g.c.fill(); L([(0,860),(W,860)],8,seed=30)
    drop=on(t,p[1]+1.0,.5); x=960
    # bulb
    kb=back(on(t,p[2],.35))
    if kb>0:
        with T_(x,160,0,kb):
            if not dark:
                for i in range(9): a=math.pi+i*math.pi/8; L([(105*math.cos(a),-10+105*math.sin(a)),(145*math.cos(a),-10+145*math.sin(a))],10)
            EL(0,-10,74,78,YE if not dark else '#8890a8',9); 
            if not dark: EL(0,-10,74,78,WH,9)
            L([(-20,30),(-14,-10),(0,10),(14,-10),(20,30)],6); R(-32,58,64,40,'#A9AEBB',8,8)
    mood='sad' if t<p[1]+.9 else 'happy' if not dark else 'shock' if t<off+.5 else 'tired'
    sag=eio(on(t,off+.4,.6))
    fig(x,870,t,mood,1.2,lh=(-70,130) if t<p[1] or dark else (-105,20),rh=(70,130) if t<p[1] or dark else (105,20),hip=lp(165,140,sag),tilt=.25*sag+(.12 if t<p[1] else 0),lf=(-42,0),rf=(42,0))
    # sign
    if t<p[1]+2.2:
        k=back(on(t,p[0]+.9,.35)); fy=ei(drop)*700
        if k>0:
            with T_(x,640+fy,drop*1.2,k):
                if not drop: L([(-110,-60),(-20,-125)],6);L([(110,-60),(20,-125)],6)
                R(-150,-62,300,124,WH,9,12); TX('كسول',0,-2,105,RE); cross(0,0,120,on(t,p[1]+.35,.4))
    TITLE('مش كسل!',t,p[1]+1.0,GR,190,150,1460,t1=p[2]+.1)
    # switch and hand
    ks=eo(on(t,p[2]+.2,.35))
    if ks:
        sx=lp(-250,380,ks); R(sx-95,390,190,270,WH,9,20); R(sx-45,430,90,190,'#D8DCE6',8,14); R(sx-38,(530 if dark else 438),76,84,GR if not dark else RE,8,10); TX('OFF' if dark else 'ON',sx,720,80,WH if dark else K)
        hh=on(t,p[2]+.8,.6); hx_=lp(-300,sx-40,eo(hh)); hy=520 if t<off else 600
        L([(hx_-420,hy+190),(hx_-60,hy+30)],34); EL(hx_-20,hy+10,46,42,WH,9); L([(hx_+14,hy-4),(hx_+70,hy-20)],24); L([(hx_+14,hy-4),(hx_+70,hy-20)],10,WH)
def brainS(t,p,D):
    fill('#BFE3F7'); g.c.rectangle(0,860,W,220); g.c.set_source_rgba(*hx(SK)); g.c.fill(); L([(0,860),(W,860)],8,seed=30)
    pr=cl(.04+.10*on(t,.5,4)+.86*eio(on(t,p[1]+.3,3.6))); aw=pr
    # big head
    with T_(620,640):
        EL(0,-20,300,300,WH,12,seed=61)
        # skull window
        P([(270*math.cos(a),-70+215*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,22)],SK,9,seed=62)
        bs=1.15+.05*(aw>.9)*abs(math.sin(t*8)); brain(0,-160,bs,t,1 if aw>.9 else aw*.85)
        for sd in(-1,1):
            if aw>.9: EL(sd*95,20,20,30,K,0)
            else: EL(sd*95,28,22,26,K,0); P([(sd*95-50,-14),(sd*95+50,-14),(sd*95+50,lp(26,6,aw)),(sd*95-50,lp(26,6,aw))],WH,0); L([(sd*95-46,lp(26,6,aw)),(sd*95+46,lp(26,6,aw))],11); EL(sd*95,66,42,20,None,7,a0=.4,a1=2.7,col='#7d86a8')
        if aw>.9: P([(70*math.cos(a),120+70*math.sin(a)) for a in np.linspace(0,math.pi,12)],RE,10)
        else: L(Q((-60,170),(0,120),(60,170),8),11)
    if aw<.5: zzz(880,330,t,CO)
    # loading bar (fills right to left)
    k=back(on(t,p[0]+.6,.35)); 
    if k>0:
        with T_(1390,470,0,k):
            TX('جاري تشغيل الدماغ...' if aw<.97 else 'الدماغ جاهز!',0,-120,95,K if aw<.97 else GR,'L',10,WH); R(-330,-55,660,110,WH,10,40)
            w=620*pr; R(310-w,-37,max(w,40),74,(RE if pr<.35 else OR if pr<.8 else GR),0,28); 
            TX(''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(int(pr*100)))+'٪',0,100,90,K)
    k=back(on(t,p[1],.35))*(1-on(t,p[2]-.1,.2))
    if k>0: 
        with T_(1390,730,0,k): clock(0,0,88,7,lp(0,36,eio(on(t,p[1]+.3,3.4))),t,0)
    k=back(on(t,p[2]+.4,.35))
    if k>0: TX('خمول النوم',1390,170,150,RE,'L',12,WH,k)
    k=back(on(t,p[2]+1.9,.3))
    if k>0:
        with T_(1390,750,-.05,k): R(-190,-65,380,130,WH,10,20,col=GR); TX('طبيعي',40,0,105,GR); tick(-120,0,.8,on(t,p[2]+2,.4))
def phoneS(t,p,D):
    sp=eio(on(t,p[2]+.1,1.7)); day=sp; wall=mix('#4A62A8','#8FC4EA',day)
    room(wall,mix('#3C4F92','#D9B27C',day),t,mix('#7D8FD0','#CFEBFA',day),.3,celest=lambda: sun(300,lp(620,330,day),58,t,False))
    nightstand(1640); pz=p[1]+.35; ring=1 if p[0]+.2<t<pz else 0
    clock(1640,565,82,7,sp*60,t,ring)
    # wall clock text
    k=back(on(t,p[2],.3)); 
    if k>0: 
        m=int(sp*60); s='٨:٠٠' if m>=60 else '٧:'+''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in '%02d'%m); TX(s,960,150,170,WH if m<60 else RE,'L',14,K if m<60 else WH,k*(1+.08*math.sin(t*20)*(m<60)))
    hp=on(t,p[1]+1.5,.5); shock=t>p[2]+2.0
    def arm():
        if t<p[1]+1.3:
            r=eo(on(t,p[0]+1.4,.5))*(1-eio(on(t,pz+.35,.4))); a=(230,-170); b=(lp(290,640,r),lp(-150,-395+(26*on(t,pz-.08,.08)),r)); L([a,b],15); EL(b[0],b[1],15,15,WH,6)
        else:
            b=(170,lp(-190,-430,eo(hp))); L([(60,-200),(130,-300),b],15); phone(b[0],b[1]-20,1.15,-.15,t=t); EL(b[0]+20,b[1]+46,14,14,WH,6)
    bed(t,900,860,hm='sleep' if t<p[0]+.9 else 'tired' if t<p[1]+1.9 else 'shock' if shock else 'happy' if t<p[2] else 'neutral',headup=70*eo(hp),armf=arm)
    bg=eo(on(t,p[1]+2.0,3.2)); 
    if bg>0: blob(650,625,.25+.95*bg,t,sq=.05*math.sin(t*5)*(1-bg))
    k=back(on(t,pz,.25))*(1-on(t,pz+1.1,.2)); TX('غفوة...',1560,330,120,YE,'L',10,K,k,rot=.1)
def light(t,p,D):
    out=p[2]+1.75
    if t<out:
        o=eio(on(t,p[2]+.35,.6)); wall=mix(NV,'#FFE08A',o); room(wall,mix('#3C4F92',TA,o),t,mix('#6EB5E8','#CFEBFA',o),1-o,wx=430,celest=lambda:sun(470,330,70,t,True))
        if o>.05:
            P([(290,555),(570,555),(1120,1080),(390,1080)],WH,0,a=.45*o)
        with T_(0,0): pass
        r=eo(on(t,p[2]+.02,.3)); 
        fig(880,900,t,'think' if t<p[1] else 'neutral' if o<.4 else 'joy',1.3,lh=(lp(-60,-150,r),lp(130,-30,r)) if o<.5 else (-130,-90),rh=(70,125) if t>p[1] else (52,-28),be=(1,-1),look=-.8 if t>p[1] else .2,ly=-.5 if t<p[1] else 0)
        if t<p[1]:
            for i,(x,y) in enumerate(((1150,330),(1290,480),(690,250))): TX('؟',x,y+10*math.sin(t*4+i),200-30*i,YE,'L',12,K,back(on(t,.3+.2*i,.35)),rot=.15*(i-1))
        BADGE('١','الضوء',t,p[1],OR)
    else:
        outdoor(t); mv=(t-out)*90; cloud(1740-mv*.3,240,1.1); t<p[3] and cloud(300-mv*.3,330,.8); sun(1050,235,105,t)
        for i in range(5): x=(2100-mv*4+i*480)%2400-200; L([(x,860),(x-8,825),(x,850),(x+12,822)],8)
        f=t>p[3]
        a,b,bo=walk(t); s=1.35; x=lp(1500,1350 if not f else 1350,eo(on(t,out,1)))
        fig(x,890-bo*s,t,'joy',s,lh=(-60-40*math.sin(t*7),90),rh=(60-40*math.sin(t*7),90),lf=a,rf=b,bk=(-1,-1),look=-.6)
        k=back(on(t,out+.15,.35))*(1-on(t,p[3]-.1,.15)); TX('١٠ دقائق',420,560,170,YE,'L',14,K,k,rot=-.05)
        k=back(on(t,p[3],.4))
        if k>0:
            bubble(560,520,720,470,k,(440,30),True); 
            if k>.7:
                w=on(t,p[3]+.9,.5); brain(440,530,.95,t,1 if w>.5 else .3)
                X=lp(735,735,0); 
                if w<.5: moon(745,lp(500,520,w),62)
                else: sun(745,515,55*back(on(t,p[3]+1.15,.35))+1,t,False)
def move(t,p,D):
    jj=p[1]+1.35; 
    if t<jj:
        fill('#BFE8C9'); g.c.rectangle(0,860,W,220); g.c.set_source_rgba(*hx(TA)); g.c.fill(); L([(0,860),(W,860)],8,seed=30)
        R(200,560,480,300,CO,9,8); R(180,525,520,45,WH,9,8); R(240,620,190,190,SK,8,8); R(450,620,190,190,SK,8,8); L([(430,525),(430,430),(510,430),(510,460)],20); L([(430,525),(430,430),(510,430),(510,460)],7,'#A9AEBB')
        if t<p[1]: u=(t*2)%1; EL(510,480+40*u,8,12,CO,4)
        dr=eio(on(t,p[1],.35)); lv=1-.95*on(t,p[1]+.4,.75)
        def h(a,b): glass(b[0]+(-8 if dr>.5 else 14),b[1]-lp(30,18,dr),lv,-.95*dr)
        fig(1080,890,t,'happy' if t<p[1] else 'sleep' if lv>.1 else 'joy',1.3,rh=(lp(120,62,dr),lp(40,-26,dr)),lh=(-70,125),tilt=-.12*dr,hold=h)
        blob(1530,890,1.0,t,look=-.6)
        BADGE('٢','الماء والحركة',t,p[0],CO)
    else:
        u=t-jj; fill(OR); g.c.rectangle(0,860,W,220); g.c.set_source_rgba(*hx(YE)); g.c.fill(); L([(0,860),(W,860)],8,seed=30)
        j=.5-.5*math.cos(u*9.5); hop=abs(math.sin(u*4.75))*60
        for i in range(3):
            for sd in(-1,1): EL(960+sd*330,480,60+45*i,None,None,10,a0=(-.5 if sd>0 else math.pi-.5),a1=(.5 if sd>0 else math.pi+.5),a=j)
        fig(960,890-hop,t,'joy',1.5,lh=(lp(-80,-85,j),lp(110,-105,j)),rh=(lp(80,85,j),lp(110,-105,j)),lf=(lp(-25,-85,j),0),rf=(lp(25,85,j),0),be=(-1,1),bk=(1,-1))
        s=lp(1,.35,eo(on(t,jj,2.2))); blob(1560,890,s,t,'shock',sq=.12*math.sin(u*19))
        for i in range(3): v=(u*1.6+i/3)%1; EL(1560+s*140*math.cos(i*2.2+3.6),890-s*200-70*v,8,12,SK,5,a=1-v)
        k=back(on(t,jj,.35)); r=max(0,120-int(u*42)); s_='%d:%02d'%(r//60,r%60); TX(''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] if c!=':' else c for c in s_),380,330,190,WH,'L',14,K,k); TX('دقيقتين بس',380,480,95,K,'L',10,WH,k)
def deskset(wall=CR): fill(wall); g.c.rectangle(0,860,W,220); g.c.set_source_rgba(*hx('#B5D99C')); g.c.fill(); L([(0,860),(W,860)],8,seed=30)
def pen(a,b): L([(b[0]-8,b[1]+16),(b[0]+22,b[1]-44)],12,RE)
def deskS(t,p,D):
    deskset(); R(110,180,330,250,WH,9,8); TX('خطة اليوم',275,232,62,RE); 
    for i in range(3): R(380,285+45*i,26,26,WH,5,4); L([(170,298+45*i),(355,298+45*i)],8,'#8b93a8')
    land=p[1]+1.75; x=900; u=on(t,land-.55,.55); hit=t>land; q=math.exp(-(t-land)*5)*math.cos((t-land)*18) if hit else 0
    down=eo(on(t,land,.2)); 
    wr=0 if hit else 14*math.sin(t*16)
    fig(x,900+95*down,t,'det' if t<p[1]+.5 else 'neutral' if not hit else 'tired',1.4,lh=(-95,68) if not hit else (-120,0),rh=(60+wr,68) if not hit else (120,0),legs=False,lean=0,look=.7 if p[1]+.2<t<land else 0,ly=.6 if t<p[1] else 0,hold=None if hit else pen)
    desk(900,900,1000); books(560,598,4); P([(810,596),(990,596),(1010,570),(830,570)],WH,8); 
    # blob arrives
    if t>p[1]-.1:
        e=on(t,p[1]-.1,1.2); 
        if not hit:
            if u<=0: bx=lp(2150,1560,eo(e)); by=900-abs(math.sin(t*7))*30; blob(bx,by,1.1,t,look=-.8)
            else: bx=lp(1560,x,u); by=lp(900,470,u)-420*u*(1-u)*1.6; blob(bx,by,1.1,t,'lazy',rot=-u*.4*(1-u)*4,look=-.8)
        else: blob(x,470+95,1.25,t,'lazy',sq=.25*q+.12)
    k=back(on(t,land+.15,.35))
    if k>0: TX('الكسل',1330,290,150,PU,'L',12,K,k,rot=.05); arrow((1200,330),(1075,440),K,12,on(t,land+.3,.25))
def trap(t,p,D):
    if t<p[2]:
        cyc=on(t,p[1],p[2]-p[1]); a=cyc*4; nt=.5-.5*math.cos(a*math.pi) if cyc else 0
        outdoor(t,mix(SK,NV,nt)); 
        th=(a%2)*math.pi; ang=math.pi*1.25+ (a%2)*math.pi/1.0
        if nt<.5: sun(1450,lp(230,900,nt*1.3) if nt else 230,85,t,False)
        else: moon(420,lp(700,220,(nt-.5)*2),70)
        g.c.rectangle(0,820,W,260); g.c.set_source_rgba(*hx(GR)); g.c.fill(); L([(0,820),(W,820)],9,seed=48)
        # stop
        L([(620,880),(620,330)],22); R(400,200,440,170,RE,10,18); TX('محطة الحماس',620,282,80,WH)
        R(830,690,560,36,BR,9,8); L([(880,726),(880,880)],20);L([(1340,726),(1340,880)],20)
        c=cyc
        fig(1100,870,t,'neutral' if c<.25 else 'think' if c<.55 else 'tired' if c<.85 else 'sleep',1.25,hip=140,lh=(-60,110),rh=(60,110) if c<.5 or c>.85 else (52,20),lf=(-60,0),rf=(60,0),bk=(1,-1),tilt=-.1 if c<.5 else .22*c,look=-.6)
        if c>.4: # cobweb
            kk=on(c,.4,.3); 
            for a_ in(0,.5,1.05,1.57): L([(838,366),(838+170*kk*math.sin(a_),366+170*kk*math.cos(a_))],4,WH)
            for r in(60,115): 
                if kk*170>r: L([(838+r*math.sin(a_),366+r*math.cos(a_)) for a_ in(0,.5,1.05,1.57)],4,WH)
        if t>p[1]+.3 and c<.9: 
            bubble(1500,480,300,220,back(on(t,p[1]+.3,.3)),(-190,130)); 
            if on(t,p[1]+.3,.3)>.6: TX('؟',1500,475,150,OR,k=1+.08*math.sin(t*5))
        TITLE('الفخ',t,p[0]+1.1,RE,440,170,240,t1=p[1])
    elif t<p[3]:
        fill(YE); u=eio(on(t,p[2]+1.05,.7)); th=u*math.pi
        for i,(s,col,s0) in enumerate((('الحماس',OR,0),('البداية',GR,1))):
            a=th+math.pi*s0; x=960+430*math.cos(a); y=560-190*math.sin(a)*(1 if u<1 else 0)
            k=back(on(t,p[2]+.05+.2*i,.35))
            if k>0:
                with T_(x,y,.03*math.sin(t*3+i),k): R(-250,-120,500,240,WH,12,30,col=K); TX(s,0,0,140,col)
        if u<=0 or u>=1: arrow((1060-0,560),(850,560),K,18,on(t,p[2]+.45,.2) if u<=0 else on(t,p[2]+1.75,.2))
        if u<=0: cross(960,560,190,on(t,p[2]+.75,.3),30)
        else: tick(960,830,1.3,on(t,p[2]+1.85,.3))
        TITLE('العكس صحيح',t,p[2]+1.1,RE,170,150)
    else:
        outdoor(t); u=t-p[3]; mv=u*300; cloud(1600-mv*.2,230,1)
        for i in range(6): x=(2300-mv*1.6+i*400)%2400-200; L([(x,870),(x-8,835),(x,860),(x+12,832)],8)
        a,b,bo=walk(t,9,56,40); cat=eo(on(t,p[3]+1.0,1.1)); m='det' if cat<.8 else 'joy'
        fig(800,895-bo*1.4,t,m,1.4,lh=(-60-45*math.sin(t*9),80),rh=(60-45*math.sin(t*9),80),lf=a,rf=b,bk=(-1,-1),lean=-.08,look=-.6)
        fx=lp(2150,1160,cat); flame(fx,890-abs(math.sin(t*9))*45,1.25,t); 
        TITLE('ابدأ!',t,p[3]+.1,GR,300,210,420); 
        k=back(on(t,p[3]+1.3,.35)); TX('الحماس',fx+30,480,120,OR,'L',12,WH,k)
def five(t,p,D):
    if t<p[2]:
        deskset('#CFE8FA'); k=back(on(t,p[0]+.2,.45)); s=1.6
        lf=300 if t<p[1]+1.2 else int(300-(t-p[1]-1.2)*24); st=t>p[1]+1.2
        fig(560,900,t,'think' if t<p[1] else 'happy' if t<p[1]+1.9 else 'det',1.4,lh=(-90,68),rh=(120,-60) if p[1]<t<p[1]+1.9 else (60+(14*math.sin(t*16) if st else 0),68),legs=False,look=.4,ly=.5 if t>p[1]+1.9 else 0,hold=pen if t>p[1]+1.9 else None)
        desk(620,900,900); books(330,598,3); P([(470,596),(650,596),(670,570),(490,570)],WH,8)
        blob(1010,598,.62,t,'lazy' if t<p[1]+1.2 else 'shock',look=-.6)
        if k>0:
            with T_(1450,520,.05*math.sin(t*30)*(st)*.5,k):
                EL(0,0,270,270,RE,14,seed=71); EL(0,0,215,215,WH,10,seed=72); R(-40,-335,80,60,YE,10,10)
                fr=lf/300; g.c.new_path(); g.c.move_to(0,0); g.c.arc(0,0,205,-math.pi/2,-math.pi/2+2*math.pi*max(fr,.001)); g.c.close_path(); g.c.set_source_rgba(*hx(YE)); g.c.fill()
                TX('%s:%s'%('٠١٢٣٤٥'[lf//60],''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in '%02d'%(lf%60))),0,0,170,K,'L',8,WH)
        kb=back(on(t,p[1]+.1,.35))*(1-on(t,p[2]-.25,.2))
        if kb>0: bubble(950,200,560,170,kb,(-250,170),False); TX('خمس دقائق بس!',950,198,88,GR,k=kb)
        TITLE('قاعدة الـ ٥ دقائق',t,p[0]+.5,RE,130,130,900,t1=p[1]-.05)
    else:
        outdoor(t,YE); u=t-p[2]; g0=820
        # stairs going left: first huge step
        xs=[1150,930,770,610,450,290,130,-60]; ys=[630,600,570,540,510,480,450]
        pts=[(1150,890)]
        for i in range(7): pts+=[(xs[i],ys[i]),(xs[i+1],ys[i])]
        P(pts+[(-60,890)],WH,11,seed=75); 
        c1=eio(on(t,p[2]+.2,1.6)); run=on(t,p[2]+2.1,1.9)
        if c1<1:
            # climb with struggling
            y=lp(890,630,c1); x=1290 if c1<.8 else lp(1290,1080,(c1-.8)/.2); y2=y if c1<.8 else y-70*math.sin((c1-.8)/.2*math.pi)
            sh=5*math.sin(t*35)*(c1<.85); fig(x+sh,y2,t,'det',.9,lh=(-105,-60),rh=(-85,-95),lf=(-60,-60-30*math.sin(t*9)),rf=(-10,-10+30*math.sin(t*9)),bk=(-1,-1),be=(1,1),look=-.5)
        else:
            q=run*6.2; i=min(int(q),6); f=q-i; X=[1050,850,690,530,370,210,60]; x=lp(X[i],X[min(i+1,6)],eio(f)); y=lp(ys[i],ys[min(i+1,6)],eio(f))-46*math.sin(math.pi*f)
            a,b,_=walk(t,13,40,40); j=run<1
            fig(x,y,t,'joy',.9,lh=(-85,-70),rh=(85,-70) ,lf=a if j else (-30,0),rf=b if j else (30,0),bk=(-1,-1),be=(-1,1),look=-.5)
        blob(1650,890,.8,t,'lazy' if c1<.9 else 'shock',look=-.8)
        k=back(on(t,p[2]+.3,.35)); TX('البداية',1560,470,150,RE,'L',12,WH,k); arrow((1420,540),(1190,720),K,13,on(t,p[2]+2.0,.3))
        k=back(on(t,p[2]+2.4,.35)); TX('الباقي أسهل',480,745,130,GR,'L',0,WH,k)
def pomo(t,p,D):
    if t<p[1]:
        deskset('#FFD9A8'); wk=on(t,.5,2.5); rest=t>p[0]+2.45
        ang=2*math.pi*(25/30*eio(wk)+ 5/30*on(t,p[0]+2.5,1.6))
        with T_(1420,480):
            EL(0,0,300,300,WH,14,seed=81)
            for a0,a1,c_ in((0,25/30,GR),(25/30,1,OR)):
                g.c.new_path(); g.c.move_to(0,0); g.c.arc(0,0,265,-math.pi/2+2*math.pi*a0,-math.pi/2+2*math.pi*a1); g.c.close_path(); g.c.set_source_rgba(*hx(c_)); g.c.fill_preserve(); g.c.set_source_rgba(*hx(K)); g.c.set_line_width(8); g.c.stroke()
            TX('٢٥',95,70,170,WH,'L',10,K,1+.12*(not rest)*abs(math.sin(t*5))); TX('٥',-85,-165,120,WH,'L',10,K,1+.2*rest*abs(math.sin(t*5)))
            L([(0,0),(225*math.sin(ang),-225*math.cos(ang))],16,RE); EL(0,0,20,20,K,0)
        if not rest: fig(560,900,t,'det',1.4,lh=(-90,68),rh=(60+16*math.sin(t*18),68),legs=False,ly=.6,hold=pen)
        else: r=eo(on(t,p[0]+2.45,.4)); fig(560,900,t,'joy',1.4,lh=(-85,lp(68,-125,r)),rh=(85,lp(68,-125,r)),legs=False,be=(-1,1),tilt=.12*math.sin(t*4))
        desk(620,900,900); books(330,598,3); P([(470,596),(650,596),(670,570),(490,570)],WH,8)
        TITLE('شغل ٢٥ • راحة ٥',t,p[0]+.4,RE,110,115,620)
    elif t<p[2]:
        # two rooms with a wall
        fill('#CFE8FA'); g.c.rectangle(1060,0,900,1080); g.c.set_source_rgba(*hx('#F7C6C0')); g.c.fill(); g.c.rectangle(0,860,W,220); g.c.set_source_rgba(*hx(TA)); g.c.fill(); L([(0,860),(W,860)],8)
        R(1030,-20,60,882,BR,10,4)
        fig(420,900,t,'det',1.2,lh=(-80,40),rh=(60+16*math.sin(t*18),40),legs=False,ly=.6,hold=pen); desk(460,900,720); P([(330,596),(500,596),(520,570),(350,570)],WH,8)
        sl=eo(on(t,p[1],.7)); R(1380,700,300,40,BR,9,8); L([(1420,740),(1420,870)],18);L([(1640,740),(1640,870)],18)
        phone(lp(700,1530,sl),lp(480,612,sl)-260*math.sin(math.pi*sl),1.1,(1-sl)*6,None if sl<1 else 'sad',t)
        k=back(on(t,p[1]+.5,.3)); TX('غرفة الدراسة',500,200,105,CO,'L',12,WH,k); TX('غرفة أخرى',1510,200,105,RE,'L',12,WH,k)
    else:
        # phone banished: gag, locked door
        fill('#F7C6C0'); g.c.rectangle(0,860,W,220); g.c.set_source_rgba(*hx(TA)); g.c.fill(); L([(0,860),(W,860)],8)
        R(1130,220,430,642,BR,12,8); R(1180,270,330,240,'#A5754B',8,8); R(1180,560,330,240,'#A5754B',8,8)
        sh=6*math.sin(t*50)*(on(t,p[2]+.8,.1)*(1-on(t,p[2]+1.6,.1)))
        for y,rt in((330,.25),(700,-.2)):
            with T_(1345,y,rt): R(-300,-32,600,64,YE,9,6); EL(-265,0,9,9,K,0);EL(265,0,9,9,K,0)
        EL(1345,505,42,46,None,16,a0=math.pi,a1=2*math.pi); R(1283,505,124,104,'#A9AEBB',10,14); EL(1345,548,13,13,K,0); L([(1345,548),(1345,580)],10)
        for i in range(2): u=(t*1.1+i/2)%1; TX('♪',1640+60*u,480-160*u,110,K,'D',k=.6+.5*u,a=1-u)
        r=eo(on(t,p[2]+.7,.4)); fig(660+sh,900,t,'happy' if t<p[2]+.6 else 'shock' if r<1 or t<p[2]+1.5 else 'tired',1.45,rh=(lp(75,150,r),lp(120,-10,r)),lh=(-75,120),lean=.12*r,look=.8)
        TITLE('نعم، غرفة أخرى!',t,p[2]+.05,RE,120,130,700)
def night(t,p,D):
    if t<p[1]:
        room(NV,'#3C4F92',t,'#16244d',.2,celest=lambda:moon(330,300,62)); 
        nightstand(1640); clock(1640,565,82,10,30,t,0)
        bed(t,900,860,hm='happy' if t<p[0]+1.7 else 'sleep'); 
        if t>p[0]+1.8: zzz(1290,470,t)
        TITLE('نشاط بكرا = نومة اليوم',t,p[0]+.3,YE,120,115)
        g_=0
    elif t<p[2]:
        fill(SK); cof=p[1]+3.45
        with T_(lp(960,1330,eio(on(t,cof-.4,.45))),500,0,lp(1,.86,eio(on(t,cof-.4,.45)))):
            R(-480,-330,960,660,WH,12,24); R(-480,-330,960,150,RE,12,24); TX('نفس الموعد كل يوم',0,-258,115,WH)
            for i,d in enumerate(('أحد','اثنين','ثلاثاء','أربعاء')):
                x=345-230*i; k=back(on(t,p[1]+.35+.35*i,.3)); TX(d,x,-120,68,K)
                clock(x,20,82*k+1,7,0,t,0,bells=False) if k>0 else 0; tick(x,215,.9,on(t,p[1]+.6+.35*i,.3))
        k=back(on(t,cof,.35))
        if k>0:
            with T_(430,560,0,k):
                EL(150,30,60,62,None,20); P([(-140,-90),(140,-90),(110,150),(-110,150)],WH,12); EL(0,-90,140,34,BR,11)
                for i in range(3): L([(-60+60*i+12*math.sin(t*4+y*.05+i),-150-y) for y in range(0,90,15)],9)
                cross(0,20,170,on(t,cof+.45,.35),32)
            TX('مساءً',430,260,130,NV,'L',12,WH,k)
    else:
        fill('#CDEFE3'); g.c.rectangle(0,860,W,220); g.c.set_source_rgba(*hx('#8CCDB6')); g.c.fill(); L([(0,860),(W,860)],8)
        R(1480,260,220,220,WH,10,16); R(1570,285,40,170,RE,0,4); R(1505,350,170,40,RE,0,4)
        fig(620,890,t,'tired',1.4,tilt=.12,look=.6); 
        def st(a,b): R(b[0]-20,b[1]-70,80,100,YE,8,8); L([(b[0]-5,b[1]-40),(b[0]+45,b[1]-40)],5); L([(b[0]-5,b[1]-15),(b[0]+35,b[1]-15)],5)
        fig(1190,890,t,'happy',1.45,shirt=WH,coat=True,lh=(-130,20+10*math.sin(t*5)),rh=(85,60),look=-.6,hold=st,hair=False)
        TITLE('استشر طبيباً',t,p[2]+1.4,GR,150,140)
def wheel(t,p,D):
    fill(SK); cloud(420,230,1.1); cloud(1760,350,.8)
    roll=p[1]+3.0; u=max(0,t-roll); strain=t>p[1]
    d=(18*on(t,p[1]+.6,2.3)+ 900*u*u*.32) if strain else 0; cam=0
    g.c.rectangle(0,820,W,260); g.c.set_source_rgba(*hx(GR)); g.c.fill(); L([(0,820),(W,820)],9,seed=48)
    if t<p[1]:
        # baby gag: energy isn't something you're born with
        x=960; fill('#F9D5DC'); g.c.rectangle(0,820,W,260); g.c.set_source_rgba(*hx(TA)); g.c.fill(); L([(0,820),(W,820)],9)
        R(x-260,700,520,150,WH,11,20); L([(x-230,850),(x-230,890)],18);L([(x+230,850),(x+230,890)],18)
        for i in range(6): L([(x-215+86*i,712),(x-215+86*i,842)],9)
        with T_(x,610,.05*math.sin(t*3),1.25): 
            face(70,'sleep',t,hair=False); L(Q((0,-70),(18,-100),(-6,-104),6),8); EL(0,34,18,14,RE,7); EL(0,34,7,7,YE,5)
        zzz(1110,480,t,WH)
        k=back(on(t,p[0]+.5,.35)); 
        if k>0:
            with T_(1430,430,.06,k): R(-150,-75,280,150,WH,11,18); R(130,-32,26,64,K,0,5); R(98,-55,24,110,RE,0,6)
            TX('الطاقة: ١٪',1430,570,85,K,'L',10,WH,k)
    else:
        r=235; x=880-d; y=880-r
        with T_(x,y,-d/r):
            EL(0,0,r,r,OR,14,seed=91); EL(0,0,r*.72,r*.72,YE,11,seed=92); 
            for i in range(6): a=i*math.pi/3; L([(0,0),(r*.7*math.cos(a),r*.7*math.sin(a))],16)
            EL(0,0,46,46,RE,11)
        TX('النشاط',x,y,140,WH,'L',14,K)
        sh=4*math.sin(t*38)*(1 if u==0 else 0)
        if u==0:
            fig(x+r+175+sh,890,t,'det',1.4,lean=-.42,lh=(-120,30),rh=(-112,62),lf=(10,0),rf=(95,0),hip=140,bk=(-1,-1),be=(1,1),look=-.5)
            for i in range(3): v=(t*1.7+i/3)%1; EL(x+r+110+60*i,430-70*v,9,13,CO,5,a=1-v)
        else:
            a,b,bo=walk(t,14,66,46); fx=x+r+200+60*u; fig(max(fx,520),890-bo*1.4,t,'joy',1.4,lean=-.15,lh=(-90,-30+20*math.sin(t*14)),rh=(60,30),lf=a,rf=b,bk=(-1,-1),look=-.6)
            for i in range(4): L([(x+r+60+30*i,600+70*i),(x+r+200+40*i,600+70*i)],9,WH)
        bx=1690; blob(bx,890,1.05,t,'lazy' if u==0 else 'shock',look=-.9)
        TITLE('أول دفعة هي الأصعب',t,p[1]+1.3,RE,130,125,1080)
def end(t,p,D):
    up=eio(on(t,p[1]-.35,.5)); sunk=t>=p[1]-.1
    room(mix('#F3C98B','#FFE08A',up),TA,t,'#CFEBFA',.12,wx=330,celest=lambda:sun(330,330,72,t,True))
    nightstand(1640); ring=1 if p[0]+.4<t<p[0]+2.2 else 0; clock(1640,565,82,7,0,t,ring)
    if not sunk:
        bed(t,900,860,hm='sleep' if t<p[0]+.7 else 'tired' if t<p[0]+2 else 'shock',headup=70*eo(on(t,p[0]+1.9,.4)))
        k=back(on(t,p[0]+2.2,.35)); shr=eio(on(t,p[0]+3.5,.6)); k*=1-shr
        if k>.02:
            bubble(740,280,740,390,k,(295,175))
            with T_(740,280,0,k*.92):
                for i,(s,c_) in enumerate((('دراسة',RE),('شغل',CO),('واجبات',GR),('مواعيد',OR),('رياضة',PU),('ترتيب',BR))):
                    kk=on(t,p[0]+2.3+.1*i,.25); 
                    with T_(200-200*(i%3),-55+(i//3)*115,.06*(-1)**i,back(kk)): R(-92,-48,184,96,c_,8,12); TX(s,0,-2,62,WH)
    else:
        # bed now holds the blob, hero standing
        with T_(120,0):
            bed(t,900,860,hm='sleep',bump=.0) if False else None
        with T_(1010,860):
            for q in(-420,420): L([(q,-90),(q,-10)],22,BR)
            R(450,-330,46,300,BR,9,10); R(-496,-230,40,200,BR,9,10); R(-456,-190,906,110,WH,9,16); R(230,-245,200,70,CR,8,30)
            blob(120,-185,1.05,t,'sleep'); P([(-466,-90),(-460,-200),(-100,-214),(120,-225),(330,-205),(336,-90)],CO,9,seed=34)
            for i in range(6): EL(-380+130*i,-150,16,16,YE,0,seed=40+i)
        zzz(1290,560,t,CO)
        u=t-p[1]; w=eo(on(t,p[1]-.1,.6)); a,b,bo=walk(t,10,46,34); mv=w<.98
        fig(lp(820,560,w),900-(bo if mv else 0),t,'joy',1.5,lh=(-95,lp(80,-95,back(on(t,p[1]+.8,.35)))),rh=(75,100),lf=a if mv else (-42,0),rf=b if mv else (42,0),be=(-1,-1),bk=(-1,-1) if mv else (1,-1))
        k=back(on(t,p[1]+.6,.4)); TX('أول ٥ دقائق',1130,230,215,RE,'L',16,WH,k*(1+.02*math.sin(t*5)))
F=dict(alarm=alarm,lazy=lazy,brain=brainS,phone=phoneS,light=light,move=move,desk=deskS,trap=trap,five=five,pomo=pomo,night=night,wheel=wheel,end=end)
TM=json.load(open('timing.json'))
WIPE={'brain':YE,'light':OR,'desk':CO,'night':PU,'end':RE}   # coloured wipe into these scenes
def frame(n,i,cap=True):
    s=TM[n]; t=i/30; g.b=int(t*7)+n; D=s['frames']/30
    g.c.save(); F[s['name']](t,[p[0] for p in s['ph']],D); g.c.restore()
    if cap:
        for a,b,c in s['ph']:
            if a-.05<=t<b+.3: cur=c; break
        else: cur=None
        if cur: caption(cur)
    col=WIPE.get(s['name'])
    if col and t<.27: q=eo(t/.27); g.c.rectangle(-W*q,0,W,H); g.c.set_source_rgba(*hx(col)); g.c.fill()
    nx=TM[n+1]['name'] if n+1<len(TM) else None
    if nx in WIPE and D-t<=.23: q=ei(1-(D-t)/.23) if D-t>1/29 else 1; g.c.rectangle(W*(1-q),0,W,H); g.c.set_source_rgba(*hx(WIPE[nx])); g.c.fill()
def new():
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H); g.c=C.Context(s); return s
