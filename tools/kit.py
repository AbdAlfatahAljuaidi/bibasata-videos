import base
from base import *
import base as _b
REC=[]; NOW=[None]
def ev(kind,q): REC.append((NOW[0],kind,round(float(q),2)))
def pl(t,a,b=1e9,d=.3,snd='pop'): ev(snd,a); return _b.pl(t,a,b,d)
class Q:
    def __init__(s,p,e): s.p,s.e=p,e
    def __call__(s,i,f=0.): return s.p[i]+(s.e[i]-s.p[i])*f
def scene(name):
    def d(fn):
        def w(t,p,D,e):
            NOW[0]=name; r=fn(t,Q(p,e),D); return r if r else (lambda:None)
        _b.F[name]=w; return w
    return d
def END(title,typed,done=.7):
    """decorator: fn draws the closing line, then the question card"""
    def d(fn):
        def w(t,p,D,e):
            NOW[0]='end'
            if t>=p[1]-.1: return ask_end(t,p,title,typed,done)
            r=fn(t,Q(p,e),D); return r if r else (lambda:None)
        _b.F['end']=w; w.n=len(typed); _b.TYPN=len(typed); return w
    return d
def env(n,t,D,z=(1.,1.05),at=(960,560),amb=None,light=None,shake=None,glow=None,floor=None):
    sh=0
    if shake: ev('thud',shake); sh=9*math.exp(-6*(t-shake)) if t>shake else 0
    cam(at[0],at[1],lp(z[0],z[1],eio(t/D)),shake=sh,t=t); A_='#7c78a4'; Li=(960,560,640,'#6a6460',.85)
    if n=='stage': stg(*(floor or ()))
    elif n=='street': BG('street',street); A_='#86788e'
    elif n=='room': BG('bedb',bedroom,7); P([(-300,900),(2220,900),(2320,1300),(-400,1300)],lin(0,900,0,1200,'#8a5a8a','#4a2a5c'),8); A_='#6c669c'
    elif n=='study': BG('studyb',study,7); floorb('#c98552','#8d5a3b'); A_='#8a8070'
    elif n=='desk': BG('studyb',study,7); A_='#8a8070'
    elif n=='lab': BG('labb',labbg,8); floorb('#d9d3e6','#9f97bd'); A_='#8a8c90'
    elif n=='hall': BG('hall',hall); A_='#86827c'
    elif n=='river': BG('river',riverbg); rect(-MX,850,W+2*MX,300,lin(0,850,0,1100,'#8fd46a','#4f9d4a')); L([(-MX,850),(W+MX,850)],7); A_='#8c8c86'
    elif n=='ny': BG('ny',nybg); A_='#6c6890'
    elif n=='theatre': BG('thea',theatre); A_='#6a6090'
    elif n=='split':
        c=floor or('#ffb24a','#e0562c','#4a5aa8','#28306a'); rect(-MX,-MY,960+MX,1500,lin(0,0,0,1080,c[0],c[1])); rect(960,-MY,960+MX,1500,lin(0,0,0,1080,c[2],c[3])); L([(960,-200),(960,1300)],12); EL(480,945,380,62,lite(c[0],.25),7); EL(1440,945,380,62,lite(c[2],.2),7); A_='#8a869a'; Li=(960,560,1000,'#40404a',.6)
    AMB(amb or A_); LI.radial(*(light or Li)); G0(); n=='street' and lamps(); glow and GL.radial(*glow)
def desk(y=830,c=('#c47a4a','#8d4f33')): P([(-300,y),(2220,y),(2320,1300),(-400,1300)],lin(0,y,0,1200,*c),8)
POSE=dict(idle=((9,7),(9,7),('fist','fist')),open=((70,85),(70,85),('open','open')),up=((125,30),(125,30),('open','open')),ptR=((9,7),(88,4),('fist','point')),ptL=((88,4),(9,7),('point','fist')),think=((9,7),(34,-150),('fist','fist')),hips=((40,-95),(40,-95),('fist','fist')),read=((28,-70),(28,-70),('fist','fist')),phone=((9,7),(60,-168),('fist','fist')),head=((125,80),(125,80),('open','open')),wave=((9,7),(120,25),('fist','open')),holdR=((9,7),(35,60),('fist','fist')),cover=((42,158),(42,158),('open','open')))
FR1=FO('#ff8a3d','cap','#4a2a6b')
def Fg(t,x,mood='neutral',pose='idle',look=0,who=None,s=1.12,y=940,to=None,k=0,**kw):
    a=POSE[pose]; la,ra,hk=a
    if to and k>0: b=POSE[to]; la=tuple(lp(i,j,k) for i,j in zip(la,b[0])); ra=tuple(lp(i,j,k) for i,j in zip(ra,b[1])); hk=b[2] if k>.5 else hk
    if (to if k>.5 else pose)=='wave': ra=(120+14*math.sin(t*9),25)
    fig(t,who or HERO,**dict(dict(x=x,y=y,s=s,mood=mood,look=look,la=la,ra=ra,hk=hk),**kw))
def ph_(x,y,s=1.12,scr='#7ad0ff',sz=.55,k=1):
    q=handpos(x,y,s,60,-168,1); phonep(q[0],q[1]-10,sz,.2,scr)
def jump(t,q=0,h=40): return abs(math.sin(t*7))*h*(t>q)
def walk(t,v=260,d=1,s=1.12): return gait(v*t,d,s)
def X_(t,x,y,r,q,lw=26): ev('slap',q); crossm(x,y,r,on(t,q,.25),lw)
def V_(t,x,y,s,q): ev('ding',q); tickm(x,y,s,on(t,q,.3))
def boomc(t,q,x=960,y=460,n=46,sp=.7): ev('cheer',q); confetti(q,t,x,y,n,5,sp)
def ti(s,x,y,sz,k,c=()): gtitle(s,x,y,sz,k,*c)
def yawn(x,y,s,k,skin=WH):
    """open yawning mouth drawn over a figure's head; k 0..1"""
    if k<=.02: return
    hy=y-s*(181+140+70)
    with T(x,hy,0,s):
        P(ell(0,40,46,22+0*k,a0=0,a1=2*math.pi,n=14),skin,0,amp=0); EL(0,36,lp(8,24,k),lp(5,34,k),'#7c1530',6); EL(0,36+20*k,14*k,9*k,'#ff7b87',0)
        for sd in(-1,1): P(ell(sd*29,-5,22,27,n=12),skin,0,amp=0); L(ell(sd*29,-10,17,11,a0=.15,a1=2.99,n=8),7,sm=True); L([(sd*18,-40),(sd*46,-34)],7)
        k>.8 and EL(52,8,6,10,'#7ad0ff',3)
def yk(t,q,d=1.6): ev('yawn',q); return math.sin(math.pi*PC(t,q,q+d))**.6 if q<t<q+d else 0
def note_(x,y,s,c='#ffcf3f',rot=0,a=1):
    with T(x,y,rot,s): L([(22,20),(22,-70),(66,-56),(66,-30)],16,K,a=a); L([(22,20),(22,-70),(66,-56),(66,-30)],8,c,a=a); EL(6,24,24,18,c,6,a=a)
def wave_(x,y,w,amp,t,c,n=40,lw=9):
    pts=[(x-w/2+w*i/n,y+amp*math.sin(math.pi*i/n)*(math.sin(i*.9+t*9)*.6+math.sin(i*2.1+t*13)*.4)) for i in range(n+1)]; L(pts,lw+8,K,sm=True); L(pts,lw,c,sm=True)
def board(x,y,w,h,k=1,fn=None,c='#2a1f5c'):
    if k>.01:
        with T(x,y,0,k): R(-w/2,-h/2,w,h,c,9,26,sh=(-14,-12)); fn and fn()
def chat(x,y,s,rows,t,rot=0):
    """phone with a chat; rows=[(text,mine,time)]"""
    with T(x,y,rot,s):
        R(-270,-420,540,840,'#2a2f4a',11,60,sh=(-18,-12)); R(-236,-376,472,752,'#dff0ff',6,34); P(rr(-236,-376,472,92,30),'#36a58c',0); EL(170,-330,30,30,'#ff8a3d',5); TX('صديقي',40,-330,50,WH); yy=-230
        for tx,mine,q in rows:
            k=pl(t,q); 
            if k>.01:
                S_,w,h,_=tsurf(tx,52,K,K,'L',0,K,0); xx=(-206+w/2+24) if mine else (206-w/2-24)
                with T(xx,yy,0,k): R(-w/2-24,-42,w+48,84,'#c8f7a8' if mine else WH,5,26); TX(tx,0,-2,52)
            yy+=112
# ---------------- automatic sound: python3 kit.py autocue is run inside a video folder
def events():
    new(); out=set(); g.b=0
    for n,s in enumerate(TM):
        REC.clear(); D=s['frames']/30; t=.05
        while t<D: 
            c=g.c=C.Context(g.s); c.save(); _b.F[s['name']](t,[q[0] for q in s['ph']],D,[q[1] for q in s['ph']])(); c.restore(); t+=.45
        for nm,k,q in REC:
            if 0<=q<D-.05: out.add((round(s['start']+q,2),k,s['name']))
    return sorted(out)
def score(plan,hooks,seed=1):
    """plan: {scene: mood}; mood e.g. 'g mar C G Am F' | 's' | 'e Am F' | 't' ; hooks: list of (scene,phrase,frac,major)"""
    import alib as al
    E=events(); names=list(al.P); al.B=.56
    for j,nm in enumerate(names):
        m=plan.get(nm,'g vib C G Am F').split(); t0=al.P[nm][0]+.03; t1=al.P[nm][0]+al.P[nm][2]-.05
        if nm=='end': al.emo(al.A('end'),al.A('end',1)-.05,tuple(m[1:]) if m[0]=='e' else('F','C','G','Am'),62); al.groove(al.A('end',1),al.A('end',2)-.05,('C','F','G'),'vib',full=2,seed=seed*10+9); al.outro_(al.A('end',2,.15)); continue
        cuts=[al.frac(a,b,f) for a,b,f,mj in hooks if a==nm]; t1_=min(cuts) if cuts and m[0]=='t' else t1
        if m[0]=='g': al.groove(t0,t1,tuple(m[2:]),m[1],full=2,seed=seed*10+j)
        elif m[0]=='s': al.sneaky(t0,t1,lead=True)
        elif m[0]=='e': al.emo(t0,t1,tuple(m[1:]),60)
        elif m[0]=='t':
            al.tension(t0,t1_,43)
            if t1_<t1-.8: al.groove(t1_+.5,t1,('C','G','Am','F'),'mar',full=2,seed=seed*10+j)
    for a,b,f,mj in hooks: al.reveal(al.frac(a,b,f),mj)
    al.render(); r=random.Random(seed); last={}
    for t,k,nm in E:
        if t-last.get(k,-9)<.09: continue
        last[k]=t; x={'pop':lambda:al.pop(r.choice((.7,.85,1.,1.15))),'thud':al.thud,'slap':al.slap,'ding':lambda:al.ding(r.choice((1318,1568,1760))),'cheer':lambda:al.cheer(1.5),'whoosh':lambda:al.whoosh(.35),'click':al.click,'knock':al.knock,'door':al.door,'sad':al.sad,'type':al.typ,'gasp':al.gasp,'splash':al.splash,'step':al.step,'paper':al.paperf,'shutter':al.shutter,'yawn':lambda:(lambda d:np.concatenate([al.noise(.7,500,2400)*np.linspace(0,1,int(.7*al.SR))**1.4*.35,al.sw(260,150,.9)*np.sin(np.pi*np.linspace(0,1,int(.9*al.SR)))*.10]))(0),'note':lambda:al.ding(r.choice((1047,1175,1318,1568)))[:20000],'none':lambda:np.zeros(9)}[k]()
        al.at(t,x,{'pop':.75,'thud':1.3,'slap':.9,'ding':.75,'cheer':.55}.get(k,.8))
    al.endfx(typ_n=getattr(_b,'TYPN',14)); al.whooshes(); al.mixdown()
import random
# ---------------- thumbnail
def rays(cx,cy,cs,n=20,a=.12):
    rect(0,0,W,H,rad(cx,cy,1250,*cs)); [P([(cx,cy),(cx+1900*math.cos(q),cy+1900*math.sin(q)),(cx+1900*math.cos(q+.15),cy+1900*math.sin(q+.15))],WH,0,a=a,amp=0) for q in [i*2*math.pi/n for i in range(n)]]
def big(w,x,y,sz,c1='#ffe23f',c0=WH,rot=0): TX(w,x,y,sz,c0,c1,'L',18,'#1a0a24',15,1,rot)
def thumb(fn,cs,at=(960,520),out='thumb.jpg'):
    s=new(); g.b=0; g.cam=(960,540,1); LI.begin('#808080'); GL.begin('#000000'); rays(*at,cs); fn(2.3); s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3]; cv2.imwrite(out,cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA),[1,92])
