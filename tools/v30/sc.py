from kit import *
MASK='#2a2f4a'
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; h=q(1,.65); env('theatre',t,D,light=(960,500,800,'#c0a060',.95) if t<s2 else (960,560,380,'#5a5a8a',.9)); trophy(1330,900,1.7); Fg(t,960,'joy' if t<s2 else 'worry','up' if t<s2 else 'idle',s=1.25,y=940-(jump(t,.2,22) if t<s2 else 0)); t<s2 and [EL(210+250*i,1075-16*abs(math.sin(t*9+i)),66,70,CO[i%8],7) for i in range(7)]; t<s2 and boomc(t,.25,960,360); return lambda:(ti('برافو!',960,170,190,pl(t,.2,s2)),speech('هذا حظ فقط!',620,240,110,'#d8c8ff',pl(t,h),(.8,.7)))
@scene('name')
def name(t,q,D):
    h=q(0,.55); env('stage',t,D,shake=h); Fg(t,560,'worry','idle',look=.5,s=1.2); R(474,434,172,56,MASK,7,20); [EL(560+sd*38,462,17,15,WH,0) for sd in(-1,1)]; [EL(560+sd*38+4,462,7,9,K,0) for sd in(-1,1)]; return lambda:(chip('ظاهرة المحتال',1260,470,130,'#7a4fd8',pl(t,h)),ti('أنا؟!',560,220,130,pl(t,h+.4),FR))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; h=q(1,.5); env('lab',t,D); fig(t,RES,x=300,y=940,s=1.05,mood='smile',look=.7,coat=True,la=(28,-70),ra=(28,-70)); fig(t,dict(RES,skin='#ffb08a',arm='#ffb08a',leg='#a05a4a',hs='long' if False else 'curly',hc='#5a2a1a'),x=560,y=940,s=1.05,mood='smile',look=.7,coat=True,la=(28,-70),ra=(28,-70)); [Fg(t,x,'smile' if t<h else 'sad','idle',who=crowd(w),s=1.05,look=-.5) for x,w in((930,1),(1330,3) if False else (1240,6),(1550,5))]; [trophy(x,700,.6) for x in()]; return lambda:([chip(j,x,300,72,c,pl(t,q(0,.4)+.15*i,s2)) for i,(j,x,c) in enumerate((('طبيبة',930,'#2f7fe0'),('أستاذة',1240,'#35a06a'),('مديرة',1550,'#e08a1c')))],[speech('لا أستحق!',x,300,58,WH,pl(t,h+.18*i),(0,1)) for i,x in enumerate((930,1240,1550))])
@scene('why')
def why(t,q,D):
    a=q(0,.35); h=q(0,.7); env('split',t,D,z=(1,1)); Fg(t,480,'worry','idle',s=1.2); Fg(t,1440,'joy','hips',who=crowd(4),s=1.2); return lambda:(chip('أنت من الداخل',480,170,84,'#7a4fd8',pl(t,.2)),chip('هم من الخارج',1440,170,84,'#e08a1c',pl(t,h-.3)),cloudp([(230,400,70),(320,370,80),(300,440,70)],WH,6) if t>a and False else None,ti('خائف!',480,290,96,pl(t,a),FR),ti('واثق!',1440,290,96,pl(t,h),FG))
@scene('write')
def write(t,q,D):
    env('desk',t,D); fig(t,x=420,y=1010,s=1.2,legs=False,shadow=False,mood='happy',look=.7,ly=.3,ra=(60,40)); desk(850); a=q(0,.25); page(1150,500,860,680,.02,pl(t,.15,snd='paper'),[('درست كل يوم',PC(t,a,a+.5)),('سألت معلمي',PC(t,a+.55,a+1.05)),('لم أستسلم',PC(t,a+1.1,a+1.6))],'نجحت لأني:',104); return lambda:rule(t,1)
@scene('thanks')
def thanks(t,q,D):
    a=q(0,.15); h=q(0,.62); env('street',t,D); Fg(t,560,'happy' if t<h else 'joy','idle',look=.7,s=1.2,to='open',k=on(t,h,.3)); Fg(t,1360,'joy','up' if t<h else 'idle',who=crowd(4),look=-.6,s=1.18); return lambda:(gtitle('٢',160,150,200,pl(t,.25)),speech('أنت رائع!',1360,230,110,WH,pl(t,a),(0,1)),speech('شكراً',620,230,130,'#c8f7a8',pl(t,h),(0,1)))
@scene('talk')
def talk(t,q,D):
    h=q(0,.6); env('ny',t,D,light=(960,560,800,'#8a7a5a',.95)); Fg(t,640,'worry' if t<h else 'joy','idle',look=.7,s=1.2); Fg(t,1280,'smile' if t<h else 'joy','idle',who=crowd(1),look=-.7,s=1.2,to='open',k=on(t,h,.3)); return lambda:(gtitle('٣',200,170,200,pl(t,.25)),speech('أخاف كثيراً',640,250,88,WH,pl(t,.3,h),(0,1)),speech('وأنا أيضاً!',1280,240,110,'#fff2c0',pl(t,h),(0,1)))
@END('بماذا تفتخر؟','تعلمت القراءة وحدي!')
def end(t,q,D):
    h=q(0,.6); env('theatre',t,3,light=(960,520,620,'#c0a070',.95)); Fg(t,960,'think' if t<h else 'joy','idle',s=1.25,to='up',k=on(t,h,.3)); trophy(1330,900,1.7); return lambda:(chip('مجرد حظ',470,420,130,'#5d6886',pl(t,.1)),X_(t,470,420,120,q(0,.4),22),ti('أنت!',960,170,200,pl(t,h),FG),boomc(t,h,960,380))
def TH(t):
    trophy(1450,1010,3.0); fig(t,x=560,y=1310,s=2.0,mood='worry',look=.7,shadow=False,la=(70,85),ra=(70,85),hk=('open','open')); big('هل كان حظاً؟',940,150,235)
THC=('#fff0b0','#ffc040','#b0602a','#2a1408')
