from kit import *
def Y(t,x,q,who=None,s=1.1,y=940,mood='tired',d=1.6,**k):
    """figure that yawns at time q with hand near the mouth"""
    v=yk(t,q,d); Fg(t,x,mood if v<.05 else 'tired',who=who,s=s,y=y,**dict(dict(la=(lp(9,60,v),lp(7,60,v)),ra=(lp(9,60,v),lp(7,60,v))),**k)); yawn(x,y,s,v,(who or HERO)['skin']); return v
@scene('hook')
def hook(t,q,D):
    s2=q(1)-.1
    if t<s2:
        h=q(0,.62); env('stage',t,s2,shake=h,z=(1,1.08)); Fg(t,960,'smug' if t<h else 'joy','ptR',look=0,s=1.25,la=(40,-95)); return lambda:(ti('تحدي!',960,125,190,pl(t,.3),FR),chip('ممنوع التثاؤب',960,850,104,'#d8263c',pl(t,h)))
    env('street',t,D); X0=(260,610,960,1310,1660); dd=(D-s2-.8)/5
    for i,x in enumerate(X0): Y(t,x,s2+.35+dd*i*.8,None if i==0 else crowd((4,1,6,3)[i-1]),1.05,d=1.7,mood='neutral',look=-.6 if i else .3)
    return lambda:ti('هاااه...',960,170,190,pl(t,q(1,.45)))
@scene('word')
def word(t,q,D):
    env('study',t,D); h=q(0,.68); v=yk(t,h,1.7); page(1250,500,760,700,.03,pl(t,.1,snd='paper'),[('التثاؤب',PC(t,.6,1.2)),('التثاؤب',PC(t,1.2,1.7)),('التثاؤب',PC(t,1.7,2.1))],'اقرأ:',110); Y(t,480,h,s=1.2,d=1.7,mood='neutral',look=.7); return lambda:ti('أمسكتك!',480,250,150,pl(t,h+.4),FR)
@scene('mirror')
def mirror(t,q,D):
    s2=q(1)-.1; h=q(1,.52); env('stage',t,D); 
    if t<s2: brainguy(1240,935,1.2,t,'happy',-.6,la=(110+20*math.sin(t*5),30),ra=(35,30)); Fg(t,560,'happy',la=(35,30),ra=(110+20*math.sin(t*5),30),hk=('open','open'),look=.6,s=1.2); return lambda:ti('مقلّد محترف',960,150,170,pl(t,q(0,.5)))
    R(910,170,60,700,'#c98552',8,20); m='neutral' if t<q(1,.05) else 'joy'
    if t<h: Fg(t,500,m,look=.6,who=crowd(4),s=1.2); Fg(t,1400,'neutral' if t<q(1,.3) else 'joy',look=-.6,s=1.2)
    else: Y(t,500,h,crowd(4),1.2,look=.6); Y(t,1400,h+.6,s=1.2,look=-.6)
    return lambda:(chip('هو',500,200,90,'#d8a01c',pl(t,s2+.1)),chip('أنت',1400,200,90,'#2f7fe0',pl(t,s2+.25)))
@scene('study')
def study_(t,q,D):
    s2=q(1)-.1
    if t<s2:
        env('street',t,D); [Fg(t,x+60*t*d,'smile',who=crowd(i),s=.95,look=d,**gait(60*t+40*i,d,.95)) for i,(x,d) in enumerate(((820,1),(1150,-1),(1560,1)))]; fig(t,RES,x=330,y=950,s=1.15,mood='smile',look=.7,coat=True,la=(35,60),ra=(60,85),hk=('open','open')); return lambda:(ti('نراقب...',420,250,150,pl(t,.7)),[EL(1000,560,lp(0,520,back(on(t,1.0,.4))),lp(0,330,back(on(t,1.0,.4))),None,14,col='#ffe08a',a=.8) if t>1.0 else None])
    env('split',t,D,z=(1,1),floor=('#ffb24a','#e0562c','#5a6090','#30355c')); a=q(1,.35); W_=1.8
    for i,x in enumerate((230,480,730)): Y(t,x,a+.45*i,(HERO,crowd(4),crowd(1))[i],1.0,d=W_,mood='smile',look=.4)
    for i,x in enumerate((1200,1450,1700)): Fg(t,x,'neutral' if i or t<a else 'tired',who=(crowd(6),crowd(3),crowd(2))[i],s=1.0,look=-.4)
    Y(t,1200,a,crowd(6),1.0,d=W_,mood='neutral') if t>a else None
    return lambda:(ti('أهل وأصدقاء',480,180,130,pl(t,s2+.2),FG),ti('غرباء',1440,180,130,pl(t,s2+.4),('#e8ecf8','#97a2c0')))
@scene('feel')
def feel(t,q,D):
    env('stage',t,D); X0=(260,610,960,1310,1660); C0='#5a6a9a'
    for i,x in enumerate(X0):
        a=.5+.38*i; k=on(t,a,.3); w=crowd(i+3) if i else HERO; Fg(t,x,'sad' if k<.5 else 'joy','idle',who=w,s=1.02,y=930-jump(t+.1*i,a,24),to='up',k=k); LI.radial(x,600,260,'#8a7a3a',k); ev('note',a)
    return lambda:([heartp((X0[i]+X0[i+1])/2,330+20*math.sin(t*4+i),.6*pl(t,.75+.38*i)) for i in range(4) if t>.75+.38*i],ti('الفرح أيضاً!',960,150,180,pl(t,q(0,.6)),FG))
@scene('sit')
def sit(t,q,D):
    h=q(0,.55); env('river',t,D,glow=(1680,140,300,'#4a4010',.8)); g_=eio(PC(t,.5,h)); x=lp(760,1180,g_); Fg(t,250,'angry',who=FO('#5d6886','spike'),s=1.05,la=(40,-95),ra=(40,-95)); cloudp([(200,330,50),(260,310,60),(320,335,48)],'#6a7090'); 
    [Fg(t,xx,'joy',who=crowd(w),s=1.05,y=940-jump(t+i*.2,h,20),look=-.4,la=(70,85),ra=(70,85),hk=('open','open')) for i,(xx,w) in enumerate(((1440,0),(1700,5)))]; Fg(t,x,'worry' if t<.5 else 'happy',look=.8 if t>.5 else -.6,**gait(420*g_,1,1.12) if 0<g_<1 else {})
    return lambda:(rule(t,1),batteryp(1430,250,1.2,lp(.2,1,eio(PC(t,h,D-.2))),None) if t>h else None)
@scene('smile')
def smile(t,q,D):
    env('street',t,D); h=q(0,.4); Fg(t,420,'happy' if t<h else 'joy','wave',look=.7,s=1.15); 
    for i,x in enumerate((900,1250,1600)): a=h+.5+.5*i; k=on(t,a,.25); Fg(t,x,'bored' if k<.5 else 'joy','idle',who=crowd((6,3,1)[i]),look=-.6,s=1.05,to='wave',k=k); ev('ding',a)
    return lambda:(rule(t,2),speech('مرحباً!',560,250,120,'#fff2c0',pl(t,h),(-.7,1)))
@END('هل تثاءبت؟','نعم! ثلاث مرات')
def end(t,q,D):
    h=q(0,.45); env('ny',t,3); a=on(t,h,.3); Fg(t,700,'happy','ptR',look=.7,s=1.15); Fg(t,1240,'sad' if t<h else 'joy','idle',who=crowd(3),look=-.6,s=1.15,to='up',k=a); GL.radial(1240,560,380,'#5a4a18',a); return lambda:ti('يوم أجمل!',960,150,180,pl(t,h+.1),FG)
def TH(t):
    fig(t,x=560,y=1330,s=2.1,mood='tired',shadow=False,la=(60,60),ra=(60,60)); yawn(560,1330,2.1,1); fig(t,crowd(4),x=1420,y=1330,s=2.1,mood='tired',shadow=False,la=(60,60),ra=(60,60)); yawn(1420,1330,2.1,1,crowd(4)['skin']); big('ستتثاءب الآن!',960,150,220)
THC=('#dfe0ff','#7a7af0','#3a2a9a','#120c40')
