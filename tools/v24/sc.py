from kit import *
def bubbles(t,txt,n,D):
    P_=((300,250),(1620,270),(280,520),(1650,540),(430,390),(1500,400),(330,760),(1600,790))
    for i in range(n): x,y=P_[i%8]; chip(txt,x,y+8*math.sin(t*3+i),62,CO[(i*3)%8],1,.05*math.sin(i*2))
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.65); env('stage',t,D,shake=h if t>s2 else None); 
    if t<s2: b=q(0,.6); Fg(t,1000,'think' if t<b else 'joy','think' if t<b else 'open',look=-.5,s=1.2); return lambda:(speech('السمك ينسى بسرعة!',560,240,92,WH,pl(t,.3),(-.6,1)),ti('هههه!',1420,300,170,pl(t,b)))
    n=min(8,int((t-s2)/((h-s2)/8))+1); [ev('pop',s2+.05+(h-s2)/8*i) for i in range(8)]; Fg(t,960,'worry' if t<h else 'wide','head' if t<h else 'idle',s=1.2); return lambda:(bubbles(t,'السمك ينسى',n,D),ti('صدّقت!',960,150,190,pl(t,h),FR))
@scene('ex')
def ex(t,q,D):
    s2=q(1)-.1; h=q(1,.35); b=q(1,.7); env('stage',t,D,shake=h if t>s2 else None); m='sad' if t<s2 else 'angry' if t<b else 'joy'; brainguy(960,935,1.5,t,m,0,la=(35,30),ra=(35,30)); GL.radial(960,560,480,'#6a5a18',on(t,b,.4)); return lambda:(meter(1560,820,520,.1 if t<b else lp(.1,1,eo(PC(t,b,b+.7))),'#ff4a3c' if t<b else '#35c46a','نستخدم',80),ti('كذبة!',420,300,200,pl(t,h,b),FR),ti('كله!',420,300,220,pl(t,b),FG))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; env('lab',t,D); n=1 if t<s2 else 1+min(3,int((t-s2)/((D-s2)/4))); [ev('paper',s2+(D-s2)/4*i) for i in range(4)]; Fg(t,340,'think' if n<3 else 'smile','think',who=crowd(4),look=.7,s=1.1); 
    if t<s2: page(960,470,620,520,-.02,pl(t,.2),[('جملة صحيحة',PC(t,.4,1.2)),('جملة خاطئة',PC(t,1.2,2.2))],'اقرأ',92); return
    return lambda:(chip('جملة خاطئة',960,330,110,'#a0203a',1+.1*math.exp(-5*((t-s2)%((D-s2)/4)))),chip('المرة '+'١٢٣٤'[n-1],960,500,84,'#2a1f5c',1),meter(1560,800,520,(.15,.35,.6,.9)[n-1],'#35c46a','أصدّق',84))
@scene('why')
def why(t,q,D):
    h=q(0,.55); env('room',t,D,light=(960,560,760,'#8a7a6a',.95)); brainguy(620,935,1.3,t,'happy' if t<h else 'joy',.6,la=(35,30),ra=(70,60)); chip('معلومة قديمة',1330,560,110,'#e08a1c',1,.03*math.sin(t*3)); return lambda:(speech('أنا أعرفك!',700,250,110,'#ffe0ea',pl(t,h),(-.2,1)),heartp(1000,430,.9*pl(t,h+.3)))
@scene('who')
def who(t,q,D):
    a=q(0,.35); b=q(0,.75); env('study',t,D); Fg(t,560,'think','think',look=.7,s=1.18); chip('خبر عجيب!',1300,560,120,'#a0203a',1); EL(1330,560,250,190,'#bfe6ff',0,a=.18); EL(1330,560,250,190,None,22,col='#3a3f6a'); L([(1510,700),(1660,860)],44,K); L([(1510,700),(1660,860)],26,'#8a5a30'); return lambda:(rule(t,1),ti('من قال؟',480,200,140,pl(t,a)),ti('أين الدليل؟',1200,200,150,pl(t,b)))
@scene('stop')
def stop(t,q,D):
    h=q(0,.35); env('street',t,D); Fg(t,620,'happy' if t<h else 'det','phone',look=.7,s=1.2); ph_(620,940,1.2); return lambda:(rule(t,2),chip('إرسال',1280,480,150,'#2f7fe0',pl(t,.2)),X_(t,1280,480,170,h,40),chip('تأكد أولاً',1280,740,110,'#35a06a',pl(t,q(0,.8))))
@scene('good')
def good(t,q,D):
    h=q(0,.4); env('ny',t,D,light=(960,560,800,'#7a6a5a',.95)); Fg(t,960,'happy' if t<h else 'joy','idle',s=1.25,to='up',k=on(t,h,.3)); return lambda:(rule(t,3),[chip(w,x,y,84,c,pl(t,h+.3*i)) for i,(w,x,y,c) in enumerate((('أنا أتعلم',380,330,'#2f7fe0'),('أنا أستطيع',1500,430,'#35a06a'),('سأحاول',420,620,'#e08a1c')))])
@END('أي كذبة صدّقتها؟','أن السمك ينسى!')
def end(t,q,D):
    h=q(0,.5); env('stage',t,3,shake=h); Fg(t,560,'det' if t<h else 'joy','ptR',look=.7,s=1.18); [chip('كذبة',1300,330+130*i,110,mix('#a0203a','#5d6886',i/4),1) for i in range(4)]; return lambda:(X_(t,1300,520,260,h,44),ti('تبقى كذبة!',960,140,170,pl(t,h+.2),FR))
def TH(t):
    [chip('صدّقني!',x,y,92,c,1,r) for x,y,c,r in((1560,430,'#d8263c',.1),(1350,610,'#e08a1c',-.08),(1620,790,'#7a4fd8',.06),(1330,950,'#2f7fe0',-.05))]; fig(t,x=520,y=1310,s=2.0,mood='shock',look=.8,shadow=False,la=(125,80),ra=(125,80),hk=('open','open')); big('كذبة صدّقتها!',900,150,235)
THC=('#ffe0e0','#ff5a5a','#8a1a4a','#200828')
