"""templates for 6-8 minute videos: one scene = background + actors whose mood/pose change per phrase + overlays tied to a phrase"""
from extra import *
def idx(t,q):
    i=0
    for j in range(1,len(q.p)):
        if t>=q(j)-.1: i=j
    return i
def pk(s,i): s=s.split('|'); return s[min(i,len(s)-1)]
def act(x,moods,poses='idle',look=.6,s=1.15,who=None,y=940,hop=None):
    def d(t,q,i):
        p0=pk(poses,max(0,i-1)); p1=pk(poses,i); yy=y-(jump(t,q(hop),22) if hop is not None and t>q(hop) else 0)
        Fg(t,x,pk(moods,i),p0 if i else p1,look=look,who=who,s=s,y=yy,to=p1 if p0!=p1 and i else None,k=on(t,q(i),.25) if i else 0)
        if p1=='phone': ph_(x,yy,s)
    return d
def br(x,moods,s=1.25,look=.6,y=935,arms='side'):
    def d(t,q,i):
        up=pk(arms,i); a=dict(side=((35,30),(35,30)),up=((110,30),(110,30)),pt=((35,30),(88,4)),open=((70,60),(70,60)))[up]
        brainguy(x,y,s,t,pk(moods,i),look,la=a[0],ra=a[1])
    return d
def SC(name,bg,actors,ov,pre=None,shake=None,**kw):
    """ov: list of (phrase, fraction, fn(t,a,b)[, last_phrase]); b = end of the phrase (or of last_phrase)"""
    @scene(name)
    def f(t,q,D):
        n=len(q.p); i=idx(t,q); env(pk(bg,i),t,D,shake=q(*shake) if shake else None,**kw); r=pre(t,q,D,i) if pre else None
        for a in actors: a(t,q,i)
        def over():
            r and r()
            for o in ov:
                p,fr,fn=o[:3]; l=o[3] if len(o)>3 else p; a=q(p,fr); b=q(l+1)-.12 if l+1<n else 1e9
                if a-.02<=t<b+.3: fn(t,a,b)
                elif t<a: ev('pop',a)
        return over
T_=lambda s,x,y,z,c=():(lambda t,a,b:ti(s,x,y,z,pl(t,a,b),c))
C_=lambda s,x,y,z,c='#2f7fe0',r=0:(lambda t,a,b:chip(s,x,y,z,c,pl(t,a,b),r))
Sp=lambda s,x,y,z,c=WH,d=(0,1):(lambda t,a,b:speech(s,x,y,z,c,pl(t,a,b),d))
Xx=lambda x,y,r,w=26:(lambda t,a,b:X_(t,x,y,r,a,w) if t<b else None)
Vv=lambda x,y,s:(lambda t,a,b:V_(t,x,y,s,a) if t<b else None)
Hh=lambda x,y,s:(lambda t,a,b:heartp(x,y+10*math.sin(t*4+x),s*pl(t,a,b)+.01))
def door3(x,y,s,o,num,c,t=0,k=1,inside=None):
    """a standing door, o 0..1 how open"""
    if k<.02: return
    with T(x,y,0,s*k):
        R(-150,-470,300,470,'#5a3a2a',10,10,sh=(-14,-10)); rect(-124,-444,248,444,rad(0,-220,280,'#fff6c0','#ffd870','#e0a040'))
        if inside and o>.3: inside()
        w=248*(1-.82*o); P([(-124,-444),(-124+w,-444-26*o),(-124+w,26*o),(-124,0)],c,9); o<.5 and EL(-124+w-26,-215,11,11,'#ffcf3f',4); TX(num,-124+w/2,-300,150*(1-.8*o)+1,WH,st=9,sc=K)
def staff(x,y,w,ys,k,t,c='#ffcf3f',hi=None,panel=True):
    """a melody line: ys heights 0..1, k 0..1 how much is played"""
    panel and R(x-w/2-50,y-200,w+100,400,'#2a1f5c',10,26,sh=(-14,-12)); [L([(x-w/2,y-120+60*j),(x+w/2,y-120+60*j)],4,'#5a4f9c') for j in range(5)]; n=len(ys); m=k*n
    P0=[(x-w/2+w*(i+.5)/n,y+130-260*v) for i,v in enumerate(ys)]; j=int(m); j>1 and L(P0[:j],8,'#8a7fd0',sm=False)
    for i in range(min(n,j+1)):
        u=cl(m-i); u>.02 and note_(P0[i][0]-20,P0[i][1],(1.25 if i!=hi else 1.9)*u*(1+.12*math.sin(t*9+i)*(i==j)),'#ff4a6a' if i==hi else c)
def speaker(x,y,s,t,c='#ff6b9d'):
    with T(x,y,0,s): R(-130,-400,260,400,c,10,24,sh=(-14,-12)); [EL(0,q_,r_,r_,'#2a2f4a',7) for q_,r_ in((-310,44),(-145,86+7*abs(math.sin(t*9))))]; EL(0,-145,34,34,'#5a6090',5)
import inspect as _i, base as _b
_src=_i.getsource(_b.page).replace('y0=-h/2+70','y0=-h/2+max(70,size*1.1)'); exec(_src)
def year_(x,y,s,txt,k,top='سنة',c='#8a5a3a'):
    cal(x,y,s,top,'',c,k)
    if k>.01: TX(txt,x,y+38*s,92*s*k,'#2a1f3d')
