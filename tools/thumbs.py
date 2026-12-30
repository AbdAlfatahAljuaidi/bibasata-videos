import sys,os; V=sys.argv[1]; os.chdir('/home/claude/v/'+V); sys.path[:0]=['/home/claude/v/'+V,'/home/claude/v']
from sc import *
s=new(); g.b=0; t=2.3; g.cam=(960,540,1); LI.begin('#808080'); GL.begin('#000000')
def rays(cx,cy,cs,n=20,a=.12):
    rect(0,0,W,H,rad(cx,cy,1250,*cs)); [P([(cx,cy),(cx+1900*math.cos(q),cy+1900*math.sin(q)),(cx+1900*math.cos(q+.15),cy+1900*math.sin(q+.15))],WH,0,a=a,amp=0) for q in [i*2*math.pi/n for i in range(n)]]
def big(w,x,y,sz,c0,c1,sc='#1a0a24',rot=0): TX(w,x,y,sz,c0,c1,'L',18,sc,15,1,rot)
if V=='a':
    rays(1250,470,('#ff8a50','#d8263c','#6a0f34','#2a0820')); fig(t,x=470,y=1270,s=1.95,mood='sad',look=.6,ly=-.3,legs=True,shadow=False,la=(70,95),ra=(70,95),hk=('open','open')); redword(1330,400,2.05,t,1,-.05,True)
    for i,(w,x,y,r) in enumerate((('رائع!',1010,760,-.1),('أحسنت!',1330,800,.08),('مبدع!',1650,745,-.06))):
        with group(.95): chip(w,x,y,84,'#3aa05c',1,r)
    big('كلمة واحدة!',1330,965,190,WH,'#ffe23f')
elif V=='b':
    rays(960,520,('#ffe98a','#ffb030','#f2601c','#a02818')); fig(t,x=960,y=1290,s=1.9,mood='scared',shadow=False,la=(100,70),ra=(100,70),hk=('open','open'))
    speech('نعم، طبعاً!',1500,330,150,'#c8f7a8',1,(-1,1),.05); no_(400,330,1.55,1,-.08); big('فمك',1560,650,150,WH,'#8dff6a'); big('رأسك',400,650,150,WH,'#ff8a7a'); big('لماذا لا ترفض؟',960,960,200,WH,'#ffe23f')
elif V=='c':
    rays(1000,480,('#8fe0ff','#3f7ae0','#3a2a9a','#150c40')); r=np.random.RandomState(3)
    for i in range(11): cal(200+170*i+r.uniform(-20,20),220+150*math.sin(i*.9)+r.uniform(-30,30),.62,MON[i],'٣٠',CO[(i*3)%8],1,r.uniform(-.5,.5))
    trainp(1180,900,1.75,t,['٢٠٢٦','٢٠٢٦']); fig(t,x=380,y=1180,s=1.75,mood='shock',look=.7,shadow=False,la=(110,30),ra=(110,30),hk=('open','open'),lean=-.08,sway=-1.6); big('أين ذهبت السنة؟',1130,470,215,WH,'#ffe23f'); 
elif V=='d':
    rays(1250,500,('#fff2a8','#ffb02c','#8a3a9a','#1c0f48')); R(1050,-60,560,1240,lin(1050,0,1610,0,'#fffbe6','#ffe08a'),14,10); P([(1050,-60),(870,60),(870,1200),(1050,1180)],'#a85f35',12)
    fig(t,FUT,x=1330,y=1210,s=1.85,mood='angry',look=-.8,shadow=False,la=(88,3),ra=(40,-95),hk=('point','fist')); fig(t,x=430,y=1300,s=1.85,mood='shock',look=.8,shadow=False,la=(70,85),ra=(50,95),hk=('open','open')); big('أنت بعد سنة!',560,150,205,WH,'#ffe23f'); big('٢٠٢٨',1760,170,150,'#fff2a8','#ff9d1c',rot=.08)
elif V=='e':
    rays(1330,520,('#ffd0f0','#e0489a','#6a1f8a','#1c0a40')); 
    with T(1330,560,.10): phonep(0,0,4.1,0,'#ff6b9d',lambda:None); eyes(170,'smug',t,-.5,0,'#ff6b9d'); mouth(165,'smug',t,-.5,0)
    fig(t,x=470,y=1290,s=1.85,mood='shock',look=.8,shadow=False,la=(70,85),ra=(70,85),hk=('open','open')); [chip(w,x,y,80,c,1,r) for w,x,y,c,r in(('٩٩+',1610,170,'#ff3b30',.12),('إشعار!',1690,820,'#ffb21c',-.1))]; big('لماذا فتحته؟',700,150,205,WH,'#ffe23f')
elif V=='f':
    rays(960,560,('#ffb0b8','#e8324a','#7a0f38','#24081c')); fig(t,x=960,y=1330,s=2.0,mood='scared',shadow=False,la=(70,85),ra=(70,85),hk=('open','open')); heartp(960,850,1.5); [L([(960+sd*(190+60*i),850-120-20*i),(960+sd*(230+60*i),850),(960+sd*(190+60*i),850+120+20*i)],16,WH,a=.8,sm=True) for sd in(-1,1) for i in(0,1)]
    for w,x,y,r in(('اهدأ!',330,430,-.08),('اهدأ!',1590,430,.08)): speech(w,x,y,150,WH,1,(1 if x<900 else -1,1),r); crossm(x,y,130,1,34)
    big('لا تهدأ!',960,135,230,WH,'#ffe23f')
elif V=='g':
    rays(960,540,('#d0f0ff','#4a8ae0','#2a3a9a','#0f1040')); 
    for i in range(8):
        x=110+243*i; 
        if 600<x<1320: continue
        fig(t,crowd(i),x=x,y=1190,s=1.35,mood='joy',shadow=False,la=(110,30),ra=(110,30),hk=('open','open'))
    EL(960,650,450,520,'#fff2c8',12,col='#ffe08a',a=.9); fig(t,x=960,y=1290,s=1.8,mood='smile',shadow=False,la=(28,-70),ra=(28,-70),hold=lambda a,b:(headph(),book(0,a[1]-8,0,'#ff8a3d',1.2))); big('أحب الجلوس وحدي',960,140,205,WH,'#ffe23f')
elif V=='h':
    rays(1300,500,('#c0b0ff','#5a48c8','#2a1f7a','#0f0a34')); 
    for f,x,y,r in((trav_,1050,330,-.08),(win_,1420,300,.06),(laugh_,1740,360,.12),(bikej,1200,720,.05),(food_,1610,740,-.07)): polaroid(x,y,1.75,r,f)
    fig(t,x=430,y=1300,s=1.9,mood='sad',look=.7,ly=-.3,shadow=False); big('وأنا؟',430,170,260,WH,'#ffe23f')
elif V=='i':
    rays(1200,520,('#c8f4ff','#36a5c7','#1f5a8a','#0c1f40')); pot(1300,1010,2.0,t,.42); [chip(w,x,y,100,c,1,r) for w,x,y,c,r in(('درس',1160,250,'#ff8a3d',-.2),('قانون',1430,170,'#9a6bff',.15),('تاريخ',1330,370,'#36c76a',.05))]; fig(t,x=430,y=1300,s=1.85,mood='shock',look=.8,shadow=False,la=(110,40),ra=(110,40),hk=('open','open')); big('نسيت كل شيء!',560,140,190,WH,'#ffe23f')
elif V=='j':
    with T(-190,60,0,1.12): bathbg(); 
    with T(-250,130,0,1.25): shower(t,mood='joy',la=(130,25),ra=(130,25))
    bulb(1560,420,2.5,1,.12); big('وجدتها!',480,330,250,WH,'#ffe23f',rot=-.06); big('لماذا هنا؟',480,930,190,WH,'#8dff6a')
g.s.flush(); a=np.frombuffer(g.s.get_data(),np.uint8).reshape(H,W,4); cv2.imwrite('thumb.jpg',cv2.resize(a[...,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,92])
