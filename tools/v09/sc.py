from kit import *
def worm(x,y,s,t,mood='smug',c='#8fd14f',mic=False):
    with T(x,y,0,s):
        for i in range(5,0,-1): EL(-74*i+20,14*math.sin(t*6+i*1.1)-6,52-3*i,50-3*i,rad(-74*i,-20,70,lite(c,.4),c,dark(c,.12)),7)
        EL(0,-40,82,80,rad(-20,-66,110,lite(c,.45),c),8,sh=(-12,-10)); [(L([(q,-112),(q*1.7,-160)],8),EL(q*1.7,-164,12,12,'#ff6b9d',5)) for q in(-30,34)]
        with T(0,-36): eyes(74,mood,t,.4,0,c); mouth(74,mood if int(t*5)%2 else 'joy',t,.4,0)
        mic and (R(84,-60,26,96,'#3a3f5a',6,8,sh=(-4,-4)),EL(97,-78,30,30,'#aab8d8',6))
def notes(t,x,y,n=5,sp=1.,r=300,seed=1):
    for i in range(n): u=(t*.35*sp+i/n)%1; note_(x+(i-(n-1)/2)*r/n*1.6+26*math.sin(t*3+i),y-260*u,1.1,CO[(i*3+seed)%8],.2*math.sin(t*4+i),min(1,u*5)*(1-u))
def gumhead(x,y,s,t,r):
    hy=y-s*353
    if r>.05:
        with T(x+18*s,hy,0,s): EL(r*.55,4,r,r*.95,rad(-r*.3,-r*.3,r*1.6,'#ffe0ee','#ff8fc0','#ff5a9d'),6); EL(r*.2,-r*.4,r*.2,r*.13,WH,0,a=.8)
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1
    if t<s2:
        env('street',t,s2,amb='#a8a0a0',light=(960,500,900,'#5a5a4a',.8)); Fg(t,960,'joy','idle',s=1.2,y=940-jump(t,0,20)); R(1330,560,260,250,'#ff6b9d',9,20,sh=(-14,-12)); [EL(1460,q_,r_,r_,'#2a2f4a',7) for q_,r_ in((626,34),(730,58+6*abs(math.sin(t*9))))]; notes(t,1460,540,5); ev('note',.4); ev('note',.9); ev('note',1.4); return lambda:ti('لا لا لا!',960,160,190,pl(t,.4))
    u=t-s2; env('room',u,2.5,amb='#4a4688',z=(1.02,1.12),light=(1060,560,560,'#7a6a90',.9)); 
    with T(0,0): bedscene(t,'tired',.3,-.4)
    for i in range(5): ev('note',s2+.3+.3*i)
    return lambda:([note_(1090+150*math.cos(t*1.6+i*1.26)*1.5,330+100*math.sin(t*1.6+i*1.26),1.2,CO[(i*3)%8],.2*math.sin(t*4+i)) for i in range(5)],ti('لا لا لا!',960,140,170,pl(t,s2+.4)),ti('الثالثة صباحاً',420,300,110,pl(t,s2+.9),('#dfe8ff','#7f9bff')))
@scene('worm')
def worm_(t,q,D):
    h=q(0,.6); env('stage',t,D,shake=h,floor=('#4a8a5a','#1f4a3a')); Fg(t,560,'think' if t<h else 'shock','think' if t<h else 'open',look=.7,s=1.2); x=lp(2200,1420,eo(PC(t,h-.15,h+.35))); worm(x,860,1.5,t,mic=True); t>h and notes(t,1500,600,4); return lambda:ti('دودة الأذن!',1000,170,210,pl(t,h),('#e4ffb0','#35c46a'))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; env('stage',t,D); m='happy' if t<s2 else 'worry'; brainguy(420,935,1.25,t,m,.6,la=(35,30),ra=(88,4)); a=PC(t,q(0,.2),q(0,.9)) if t<s2 else ((t-s2)*.75)%1*.62/.62*.6
    def over():
        R(740,430,1000,150,'#1a1430',9,40,sh=(-12,-10)); e_=.6; w=1000-60
        with clip(rr(770,456,w,98,30)): rect(770+w*(1-min(a,e_ if t>=s2 else a*.6)),456,w,98,lin(770,0,1710,0,'#ff8a3d','#ffd84a')); rect(770,456,w*.4,98,'#5a6090')
        TX('؟ ؟ ؟',960,500,80,WH,a=.9); note_(770+w*(1-(a*.6 if t<s2 else a)),470,1.3,'#ff6b9d',.1); chip('البداية',1610,680,70,'#ff8a3d',pl(t,.5)); chip('النهاية؟',900,680,70,'#5a6090',pl(t,q(1,.2)))
        ti('الجزء السهل',1230,270,150,pl(t,q(0,.45),s2)); ti('من البداية!',1230,270,170,pl(t,q(1,.6)),FR)
        if t>s2: ev('whoosh',q(1,.35)); ev('whoosh',q(1,.75))
    return over
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; env('lab',t,D); r=26+34*(.5+.5*math.sin(t*2.6))
    for i,x in enumerate((430,820,1210)): Fg(t,x,'smile' if t<s2 else 'happy','idle',who=crowd((4,1,6)[i]),s=1.08,y=940); gumhead(x,940,1.08,t,r if t<s2 else 18+10*math.sin(t*6+i))
    fig(t,RES,x=1650,y=935,s=1.08,mood='smile',look=-.7,coat=True,la=(35,60)); n=lp(1,.38,eio(PC(t,q(1,.2),q(1,.8))))
    def over():
        t<s2 and ti('علكة!',820,170,190,pl(t,q(0,.4)),('#ffe0ee','#ff5a9d'))
        if t>s2:
            for i in range(8): x_=280+185*i; k=1-cl((i/8-n)*8+1) if i/8>n-.12 else 1; note_(x_,320,1.7,CO[(i*3)%8],.1*math.sin(t*4+i),k); (i/8>=n) and X_(t,x_+14,300,46,q(1,.2)+(1-i/8)*.9,16)
            ti('مرات أقل!',960,150,170,pl(t,q(1,.6)),FG)
    return over
@scene('full')
def full(t,q,D):
    env('theatre',t,D,light=(960,560,760,'#8a7a5a',.9)); h=q(0,.68); Fg(t,560,'happy' if t<h else 'joy','idle',look=.6,s=1.15,to='up',k=on(t,h,.25)); a=PC(t,.4,h)
    def over():
        rule(t,1); R(880,400,860,130,'#1a1430',9,40,sh=(-12,-10)); 
        with clip(rr(904,422,812,86,28)): rect(904+812*(1-a),422,812,86,lin(904,0,1716,0,'#35c46a','#b8f08a'))
        note_(904+812*(1-a),440,1.3,'#ff6b9d',.1); ti('النهاية!',1310,680,190,pl(t,h),FG); boomc(t,h,1310,560)
    return over
@scene('puzzle')
def puzzle(t,q,D):
    env('desk',t,D); fig(t,x=960,y=1010,s=1.2,legs=False,shadow=False,mood='think' if t<q(0,.8) else 'happy',look=.4,ly=.5,ra=(34,-150)); desk(850); N=[(0,'٥'),(4,'٢'),(8,'٩'),(2,'٧'),(6,'٤'),(1,'١'),(3,'٨'),(5,'٦'),(7,'٣')]
    x=lp(1500,2300,ei(on(t,q(0,.62),.6))); worm(x,840,1.05,t,'worry'); ev('whoosh',q(0,.62))
    def over():
        rule(t,2); board(420,470,470,470,pl(t,.35),lambda:([R(-205+140*(i%3),-205+140*(i//3),130,130,WH,5,10) for i in range(9)],[TX(n,-140+140*(i%3),-142+140*(i//3),100,'#4a2ac0',k=pl(t,.7+.28*j,snd='click')) for j,(i,n) in enumerate(N)]))
        speech('ليس عدلاً!',1390,420,90,'#e4ffb0',pl(t,q(0,.6),q(0,.95)),(.7,1))
    return over
@scene('gum')
def gum(t,q,D):
    h=q(0,.86); env('stage',t,D,floor=('#d85a9a','#7a2a6a'),shake=h); r=lp(8,150,eio(PC(t,.5,h))) if t<h else 0; Fg(t,960,'smug' if t<h else 'joy','hips',s=1.35); gumhead(960,940,1.35,t,r); t>h and [EL(960+(150+500*on(t,h,.4))*math.cos(a),560+(100+400*on(t,h,.4))*math.sin(a),22,18,'#ff8fc0',5,a=1-on(t,h+.1,.5)) for a in np.linspace(0,6,12)]
    return lambda:(rule(t,3),ti('فرقعة!',960,170,210,pl(t,h),('#ffe0ee','#ff5a9d')))
@END('أغنية رأسك؟','لا لا لا لا...')
def end(t,q,D):
    env('stage',t,3,glow=(960,560,420,'#3a2a10',.7)); 
    brainguy(960,935-jump(t,0,26),1.5,t,'joy',0,la=(110+20*math.sin(t*6),30),ra=(110-20*math.sin(t*6),30)); notes(t,420,700,4); notes(t,1500,700,4,seed=3); L(ell(960,650,300,290,a0=3.45,a1=5.97,n=14),26,K,sm=True); L(ell(960,650,300,290,a0=3.45,a1=5.97,n=14),14,'#ff3b4e',sm=True); return lambda:ti('يحب الموسيقى!',960,140,170,pl(t,q(0,.5)),FG)
def TH(t):
    worm(1440,930,2.5,t,'smug',mic=True); fig(t,x=470,y=1290,s=1.9,mood='shock',look=.8,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); [note_(x,y,2.4,c,r) for x,y,c,r in((980,430,'#ffcf3f',-.1),(1780,430,'#ff6b9d',.15))]; big('أغنية عالقة!',1000,160,220)
THC=('#e8ffb0','#5ac45a','#1f7a6a','#0c2a40')
