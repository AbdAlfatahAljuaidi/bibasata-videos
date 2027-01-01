from kit import *
Q_=base.Q
def bag(x,y,s=1,c='#d8344a'):
    with T(x,y,0,s): L(ell(0,-450,110,120,a0=math.pi,a1=2*math.pi,n=12),34,K,sm=True); L(ell(0,-450,110,120,a0=math.pi,a1=2*math.pi,n=12),18,dark(c,.2),sm=True); R(-230,-450,460,450,c,10,50,sh=(-14,-12)); R(-160,-270,320,200,dark(c,.15),8,30)
def suit(x,y,s=1,c='#e08a1c'):
    with T(x,y,0,s): R(-50,-330,100,70,None,14,16); R(-170,-280,340,260,c,10,28,sh=(-12,-10)); [L([(q,-276),(q,-24)],10,dark(c,.3)) for q in(-90,90)]; [EL(q,-10,20,20,'#3a4066',6) for q in(-110,110)]
def bill(x,y,s=1,rot=0,k=1):
    if k>.01:
        with T(x,y,rot,s*k): R(-150,-76,300,152,'#8fd6a0',8,10,sh=(-10,-8)); R(-130,-58,260,116,None,4,8,col='#3f8f5a'); EL(0,0,46,46,'#dff6e4',5); TX('١٠',0,4,64,'#2a6a42')
def cup(x,y,s=1,c='#ff8a3d',t=0):
    with T(x,y,0,s): L(ell(72,-52,34,34,a0=-1.5,a1=1.6,n=10),14,K,sm=True); P([(-70,-110),(70,-110),(56,0),(-56,0)],c,8,sh=(-8,-6)); EL(0,-110,70,16,'#7a4a2a',6); [L([(q+9*math.sin(t*4+j*.9+q),-140-14*j) for j in range(7)],7,WH,sm=True,a=.8) for q in(-26,22)]
def face(x,y,s,mood='smile',t=0,flip=False,who=None,look=0):
    """hero head with a star sticker on one cheek, so a mirrored face is visible"""
    with T(x,y,0,-s if flip else s,s): bust(0,0,1,who or HERO,t,mood,look); star(50,-84,15,'#ff8a3d',4)
def mirror(x,y,w,h,fn,c='#c98552'):
    R(x-w/2-30,y-h/2-30,w+60,h+60,c,11,50,sh=(-14,-10))
    with clip(rr(x-w/2,y-h/2,w,h,36)): rect(x-w/2,y-h/2,w,h,lin(x-w/2,y-h/2,x+w/2,y+h/2,'#e4f6ff','#9fd0f0')); fn(); L([(x-w*.34,y-h*.18),(x-w*.14,y-h*.4)],16,WH,a=.55)
def tub(x,y,s,c,t,ice=0):
    with T(x,y,0,s):
        P([(-210,-150),(210,-150),(170,0),(-170,0)],'#c8d4ea',9,sh=(-12,-10)); EL(0,-150,210,44,c,8)
        [R(-130+110*i,-180+6*math.sin(t*3+i),62,50,'#e8fbff',6,8) for i in range(ice)]
def wind(x,y,s,c='#fff2a8'): R(x-60*s,y-60*s,120*s,120*s,c,8,8)
def warm(x,y,w,t,c='#ffb25a',n=3,h=120): [L([(x+(i-(n-1)/2)*w+12*math.sin(j*.9+t*4+i),y-h*j/8) for j in range(9)],9,c,sm=True,a=.85) for i in range(n)]
def baby(x,y,s,t,mood='joy'):
    with T(x,y,0,s):
        EL(0,-110,130,118,'#8fd0ff',9,sh=(-12,-10)); [EL(q*120,-130+10*math.sin(t*6)*q,34,26,'#ffd9c0',7) for q in(-1,1)]; [EL(q*70,-10,46,32,'#8fd0ff',8) for q in(-1,1)]
        EL(0,-300,140,128,'#ffe4d0',9,sh=(-12,-10)); [EL(q*84,-262,34,26,'#ff9ab0',0,a=.8) for q in(-1,1)]; L(Q_((-6,-424),(40,-480),(50,-420)),9,sm=True)
        for q in(-1,1): EL(q*48,-312,20,26,K,0); EL(q*48-6,-322,7,8,WH,0)
        P([(-34,-262),(34,-262),(18,-226),(-18,-226)],'#a01a3c',6,sm=True)
