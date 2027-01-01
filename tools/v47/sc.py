from extra import *
KID=dict(FR1)
def medal(x,y,s):
    with T(x,y,0,s): P([(-50,-150),(0,-60),(50,-150),(80,-150),(20,-30),(-20,-30),(-80,-150)],'#d8263c',7); EL(0,20,70,70,'#ffcf3f',9,sh=(-8,-6)); star(0,20,40,WH,5)
def easel(x,y,s,k):
    """drawing on a stand, k 0..1 how much is drawn"""
    with T(x,y,0,s):
        L([(-150,-60),(-200,130)],16,'#8a5530'); L([(150,-60),(200,130)],16,'#8a5530'); R(-230,-420,460,380,'#fffdf4',10,6,sh=(-12,-10))
        k>.05 and EL(-130,-340,38*min(1,k*4),38*min(1,k*4),'#ffcf3f',7); k>.25 and (R(0,-240,150,140,'#ff8a5a',8,4),P([(-20,-240),(75,-330),(170,-240)],'#d8263c',8)); k>.5 and L([(-210,-98),(210,-98)],14,'#35a06a'); k>.7 and heartp(-120,-180,.6,'#ff4a6a')
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1; a=q(1,.3); h=q(1,.72); env('study',t,D); easel(1180,880,1.15,PC(t,.2,s2) if t<h else 0); m='joy' if t<h else 'bored'; x=640 if t<h else lp(640,420,eio(PC(t,h,h+.6))); d=1 if t<h or t>h+.6 else -1
    Fg(t,x,m,'idle',who=KID,look=.7*d if t<h else -.6,s=.95,**(dict(ra=(78+12*math.sin(t*8),14)) if t<a or t<s2 else {} if not h<t<h+.6 else gait(x,-1,.95))); return lambda:(medal(x+10,lp(200,420,eio(PC(t,a,a+.35))) if t<h else 735,1.1 if t<h else .5) if t>a and t>s2 else None,ti('لا أريد!',500,250,140,pl(t,h),FR),[heartp(430+50*i,420-70*i,.5) for i in range(2)] if t<s2 and t>.5 else None)
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1; a=q(0,.35); h=q(1,.55); env('hall' if t<s2 else 'lab',t,D)
    if t<s2: fig(t,RES,x=330,y=940,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(70,60),hk=('fist','open')); [Fg(t,x,'happy' if t<a+.2*i else 'joy','idle',who=crowd(w),s=.82,look=-.5,ra=(60,40)) for i,(x,w) in enumerate(((900,4),(1230,1),(1560,2)))]; return lambda:([medal(x,360,.85*pl(t,a+.2*i)+.01) for i,x in enumerate((900,1230,1560))],speech('ارسموا!',480,200,100,WH,pl(t,q(0,.75)),(-.2,1)))
    Fg(t,330,'bored',who=crowd(4),look=.6,s=.95); medal(330,760,.55); Fg(t,1650,'joy','up',who=crowd(1),look=-.6,s=.95); board(990,520,880,700,1); meter(790,790,450,.8-.42*eo(PC(t,h,h+.7)),'#ff5a4a','مع جائزة',72); meter(1190,790,450,.8,'#35c46a','بدونها',80); return lambda:(ti('وقت الرسم',990,255,100,pl(t,s2+.1)),ti('أقل!',790,470,110,pl(t,h+.5),FR))
@scene('why')
def why(t,q,D):
    s2=q(1)-.1; h=q(0,.6); b=q(1,.62); f=t<s2; env('stage',t,D); brainguy(520,935,1.3,t,'joy' if f else ('think' if t<b else 'wide'),.7,la=(35,30),ra=(88,4)); easel(1320,820,1.0,1 if f else .4) if f or t<b else medal(1320,640,2.2); return lambda:(chip('قبل' if f else 'بعد',1320,170,110,'#35a06a' if f else '#d8263c',pl(t,.1 if f else s2+.05)),heartp(900,420,1.3*pl(t,h)+.01) if f else None,speech('أين جائزتي؟',560,230,110,'#ffd0c8',pl(t,b),(0,1)) if not f else None)
@scene('you')
def you(t,q,D):
    h=q(0,.6); env('room',t,D,light=(960,560,800,'#8a7a6a',.95)); Fg(t,760,'joy' if t<h else 'tired','open' if t<h else 'head',s=1.22); guitar(1180,760,1.35,.25); return lambda:([note_(960+150*i,380-60*((t*.6+i*.3)%1),1.1,CO[(i*3)%8],.1,1-((t*.6+i*.3)%1)) for i in range(4)] if t<h else None,clockf(1560,330,140,t*3,0,pl(t,h)),chip('عمل... عمل...',740,210,110,'#5d6886',pl(t,h)))
@scene('fun')
def fun(t,q,D):
    h=q(0,.55); env('river',t,D); x=lp(420,1500,PC(t,.1,D+.3)); bike(x,965,2.2,t); fig(t,x=x-36,y=860,s=.86,mood='joy',look=.7,shadow=False,la=(60,20),ra=(70,10),legs=False); return lambda:(rule(t,1),ti('للمتعة فقط!',960,190,150,pl(t,h),FG))
@scene('word')
def word(t,q,D):
    a=q(0,.25); h=q(0,.62); env('study',t,D); easel(960,880,.85,1); Fg(t,400,'smile' if t<h else 'joy','idle',look=.7,s=1.2,to='open',k=on(t,h,.3)); Fg(t,1500,'neutral' if t<h else 'joy','idle',who=KID,look=-.7,s=.9,to='up',k=on(t,h,.3)); return lambda:(gtitle('٢',1760,150,200,pl(t,.25)),speech('سأعطيك مالاً',480,200,96,WH,pl(t,a,h-.1),(-.2,1)),X_(t,480,200,110,q(0,.45),24) if t<h-.1 else None,speech('أعجبني رسمك!',520,200,104,'#c8f7a8',pl(t,h),(-.2,1)))
@END('ما هي هوايتك؟','الرسم على الحائط!')
def end(t,q,D):
    h=q(0,.5); env('ny',t,3,light=(960,560,860,'#8a7a5a',.95)); easel(1300,880,1.05,1); Fg(t,700,'happy' if t<h else 'joy','ptR' if t<h else 'up',look=.6,s=1.2); return lambda:[heartp(520+230*i,300+14*math.sin(t*4+i),.7*pl(t,h+.12*i)+.01) for i in range(3)]
def TH(t):
    easel(1400,1010,1.75,1); fig(t,KID,x=480,y=1310,s=1.8,mood='bored',look=-.5,shadow=False,la=(40,-95),ra=(40,-95)); medal(480,1000,1.3); big('جائزة أفسدت كل شيء!',960,145,190)
THC=('#fff0e0','#ffa86a','#c04a5a','#34101c')
