import cairocffi as C, numpy as np, math, json, cv2
from PIL import Image, ImageDraw, ImageFont
from contextlib import contextmanager
W,H=1920,1080; MX,MY=200,120
K='#191327'; WH='#FFFFFF'
rng=np.random.RandomState(4); NZ=rng.uniform(-1,1,(64,3,512))
class G: pass
g=G(); g.b=0; g.c=None; g.cam=(960,540,1); g.boil=1
def hx(h,a=1): return tuple(int(h[i:i+2],16)/255 for i in(1,3,5))+(a,)
def cl(x): return 0. if x<0 else 1. if x>1 else x
def on(t,a,d=.35): return cl((t-a)/d)
def eio(x): x=cl(x); return x*x*(3-2*x)
def eo(x): x=cl(x); return 1-(1-x)**3
def ei(x): x=cl(x); return x**3
def back(x): x=cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2 if x>0 else 0
def lp(a,b,k): return a+(b-a)*k
def mix(a,b,k):
    A,B=hx(a),hx(b); return '#'+''.join('%02x'%round(255*lp(A[i],B[i],k)) for i in range(3))
def lite(c,k): return mix(c,WH,k)
def dark(c,k): return mix(c,'#1a1236',k)
def _st(p,cs):
    n=len(cs)
    for i,c in enumerate(cs):
        if isinstance(c,tuple): p.add_color_stop_rgba(i/(n-1),*hx(c[0],c[1]))
        else: p.add_color_stop_rgba(i/(n-1),*hx(c))
    return p
def lin(x0,y0,x1,y1,*cs): return _st(C.LinearGradient(x0,y0,x1,y1),cs)
def rad(x,y,r,*cs): return _st(C.RadialGradient(x,y,0,x,y,r),cs)
def src(f,a=1):
    if isinstance(f,str): g.c.set_source_rgba(*hx(f,a))
    else: g.c.set_source(f)
def _qd(c,a,b,d): c.curve_to(a[0]+(b[0]-a[0])*2/3,a[1]+(b[1]-a[1])*2/3,d[0]+(b[0]-d[0])*2/3,d[1]+(b[1]-d[1])*2/3,*d)
def path(p,closed=True,sm=False,amp=1.,seed=1,dx=0,dy=0):
    c=g.c; n=len(p); q=NZ[seed%64][g.b%3]; amp*=g.boil
    if not sm and amp:
        o=[]; m=n if closed else n-1
        for i in range(m):
            x0,y0=p[i];x1,y1=p[(i+1)%n]; k=max(1,int(math.hypot(x1-x0,y1-y0)/70)); o+=[(x0+(x1-x0)*j/k,y0+(y1-y0)*j/k) for j in range(k)]
        if not closed: o.append(p[-1])
        p=o; n=len(p)
    p=[(x+dx+amp*q[(2*i)%512],y+dy+amp*q[(2*i+1)%512]) for i,(x,y) in enumerate(p)]
    if not sm or n<3:
        c.move_to(*p[0]); [c.line_to(*z) for z in p[1:]]
        if closed: c.close_path()
        return
    md=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
    if closed:
        s=md(p[-1],p[0]); c.move_to(*s)
        for i in range(n): e=md(p[i],p[(i+1)%n]); _qd(c,s,p[i],e); s=e
        c.close_path()
    else:
        c.move_to(*p[0]); s=p[0]
        for i in range(1,n-1): e=md(p[i],p[i+1]) if i<n-2 else p[-1]; _qd(c,s,p[i],e); s=e
def pen(lw,col=K,a=1):
    c=g.c; c.save(); c.rotate(-.7); c.scale(1.18,.78); c.set_line_width(lw); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND); src(col,a); c.stroke(); c.restore()
def P(pts,fill=None,lw=6,closed=True,sm=False,amp=1.,seed=1,col=K,a=1,sh=None,hi=None):
    c=g.c
    if fill:
        c.new_path(); path(pts,closed,sm,amp,seed); src(fill,a); c.fill()
        for s,cc,al in((sh,'#1a1050',.3),(hi,'#ffffff',.38)):
            if s:
                c.save(); path(pts,closed,sm,amp,seed); c.clip(); c.new_path(); c.rectangle(-9999,-9999,19999,19999); path(pts,closed,sm,amp,seed,s[0],s[1]); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.set_source_rgba(*hx(cc,(s[2] if len(s)>2 else al)*a)); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING); c.restore()
    if lw: c.new_path(); path(pts,closed,sm,amp,seed); pen(lw,col,a)
def L(pts,lw=7,col=K,seed=2,a=1,sm=False): P(pts,None,lw,False,sm,.8,seed,col,a)
def ell(x,y,rx,ry=None,rot=0,a0=0,a1=2*math.pi,n=16):
    ry=ry or rx; full=a1-a0>6.28; cr,sr=math.cos(rot),math.sin(rot); p=[]
    f=1/math.cos(math.pi/n)*.985 if full else 1
    for i in range(n if full else n+1):
        th=a0+(a1-a0)*i/n; u,v=rx*f*math.cos(th),ry*f*math.sin(th); p.append((x+u*cr-v*sr,y+u*sr+v*cr))
    return p
def EL(x,y,rx,ry=None,fill=None,lw=6,rot=0,seed=3,a0=0,a1=2*math.pi,col=K,a=1,sh=None,hi=None,amp=None):
    full=a1-a0>6.28; m=max(rx,ry or rx); P(ell(x,y,rx,ry,rot,a0,a1,16 if m>14 else 10),fill,lw,full,True,(1.4 if m>40 else .5 if m>12 else 0) if amp is None else amp,seed,col,a,sh,hi)
def rr(x,y,w,h,r=14):
    p=[]; r=min(r,w/2,h/2)
    for cx,cy,s in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):
        for d in(0,30,60,90): th=math.radians(s+d); p.append((cx+r*math.cos(th),cy+r*math.sin(th)))
    return p
def R(x,y,w,h,fill=None,lw=6,r=12,seed=5,col=K,a=1,sh=None,hi=None): P(rr(x,y,w,h,r),fill,lw,True,False,.8,seed,col,a,sh,hi)
def Q(a,b,c_,n=10): return [((1-u)**2*a[0]+2*u*(1-u)*b[0]+u*u*c_[0],(1-u)**2*a[1]+2*u*(1-u)*b[1]+u*u*c_[1]) for u in[i/n for i in range(n+1)]]
@contextmanager
def T(x=0,y=0,rot=0,sx=1,sy=None):
    c=g.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(sx or 1e-3,(sx if sy is None else sy) or 1e-3)
    try: yield
    finally: c.restore()
@contextmanager
def clip(pts,sm=False):
    c=g.c; c.save(); c.new_path(); path(pts,True,sm,0); c.clip()
    try: yield
    finally: c.restore()
@contextmanager
def group(a):
    g.c.push_group()
    try: yield
    finally: g.c.pop_group_to_source(); g.c.paint_with_alpha(cl(a))
def rect(x,y,w,h,f,a=1): g.c.new_path(); g.c.rectangle(x,y,w,h); src(f,a); g.c.fill()
def soft(x,y,rx,ry,col='#120a30',a=.45):
    with T(x,y,0,1,ry/rx): g.c.new_path(); g.c.arc(0,0,rx,0,7); g.c.set_source(rad(0,0,rx,(col,a),(col,a*.6),(col,0))); g.c.fill()
def brush(x,y,w,h,col,n=60,ang=0,ln=160,lw=14,a=.10,seed=0):
    r=np.random.RandomState(seed); c=g.c; c.save(); c.rectangle(x,y,w,h); c.clip(); c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(n):
        px,py=x+r.rand()*w,y+r.rand()*h; l=ln*(.4+r.rand()); th=ang+r.uniform(-.12,.12); c.set_source_rgba(*hx(col,a*(.4+r.rand()))); c.set_line_width(lw*(.4+r.rand())); c.new_path(); c.move_to(px,py); c.rel_curve_to(l*.3*math.cos(th),l*.3*math.sin(th)+r.uniform(-8,8),l*.6*math.cos(th),l*.6*math.sin(th)+r.uniform(-8,8),l*math.cos(th),l*math.sin(th)); c.stroke()
    c.restore()
# ---------- text
_f={};_t={}
def font(n,s):
    if (n,s) not in _f:
        f=ImageFont.truetype('fonts/'+('Lalezar-Regular.ttf' if n=='L' else 'BalooBhaijaan2%5Bwght%5D.ttf'),s,layout_engine=ImageFont.Layout.RAQM)
        if n=='B': f.set_variation_by_axes([800])
        _f[n,s]=f
    return _f[n,s]
def _kw(s): return dict(direction='rtl' if any(ch=='٪' or '\u0600'<=ch<'\u0660' or '\u066a'<ch<'\u0700' for ch in s) else 'ltr',language='ar')
def _rgb(h): return np.array([int(h[i:i+2],16) for i in(1,3,5)],'f')
def tsurf(s,size,c0,c1,fn,st,sc,ex):
    k=(s,size,c0,c1,fn,st,sc,ex)
    if k not in _t:
        f=font(fn,size); kw=_kw(s); p=st+6; b=f.getbbox(s,stroke_width=st,**kw); w,h=int(b[2]-b[0])+12,int(b[3]-b[1])+12+ex; o=(6-b[0],6-b[1])
        def mask(sw): im=Image.new('L',(w,h)); ImageDraw.Draw(im).text(o,s,font=f,fill=255,stroke_width=sw,**kw); return np.asarray(im).astype('f')/255
        m=mask(0); out=np.zeros((h,w,3),'f'); al=np.zeros((h,w),'f')
        def over(mm,col):
            nonlocal out,al; out=out*(1-mm[...,None])+col*mm[...,None]; al=al+mm-al*mm
        if st or ex:
            ms=mask(st) if st else m; e=ms.copy()
            for j in range(1,ex+1): e[j:]=np.maximum(e[j:],ms[:-j])
            if ex: over(e,_rgb(dark(sc,.35)))
            if st: over(ms,_rgb(sc))
        ys=np.where(m.max(1)>.2)[0]; y0,y1=(ys[0],ys[-1]) if len(ys) else (0,1); gr=np.clip((np.arange(h)-y0)/(y1-y0+1),0,1)[:,None,None]; col=_rgb(c0)*(1-gr)+_rgb(c1)*gr; col=np.repeat(col,w,1)
        if st>5:
            hi=np.clip(m-np.roll(m,5,0),0,1)*.75; col=col*(1-hi[...,None])+255*hi[...,None]
        over(m,col)
        q=np.dstack([out[...,2],out[...,1],out[...,0],al*255]).clip(0,255).astype(np.uint8).copy()
        S=C.ImageSurface(C.FORMAT_ARGB32,w,h,bytearray(q.tobytes()),w*4); _t[k]=(S,w,h,b[1]-6)
    return _t[k]
def TX(s,x,y,size=90,c0=K,c1=None,fn='L',st=0,sc=K,ex=0,k=1,rot=0,a=1):
    if k<=.01 or a<=0: return 0
    S,w,h,_=tsurf(s,size,c0,c1 or c0,fn,st,sc,ex); c=g.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); c.set_source_surface(S,-w/2,-h/2); c.paint_with_alpha(cl(a)); c.restore(); return w
def caption(s,a=1):
    S,w,h,top=tsurf(s,54,WH,WH,'B',7,'#120c22',0); m=font('B',54).getmetrics(); c=g.c
    c.save(); c.new_path(); path(rr(960-w/2-34,1000-46,w+68,92,46),True,False,0); c.set_source_rgba(.05,.03,.12,.5*a); c.fill()
    c.set_source_surface(S,round(960-w/2),round(1000-sum(m)/2+top)); c.paint_with_alpha(a); c.restore()
# ---------- light + glow layers (quarter size)
class Layer:
    def __init__(s): s.s=C.ImageSurface(C.FORMAT_RGB24,W//4,H//4); s.c=C.Context(s.s)
    def begin(s,col):
        c=s.c; c.identity_matrix(); c.set_operator(C.OPERATOR_SOURCE); c.set_source_rgb(*hx(col)[:3]); c.paint(); c.set_operator(C.OPERATOR_ADD); c.scale(.25,.25); s.used=False
        x,y,z=g.cam; c.translate(960,540); c.scale(z,z); c.translate(-x,-y)
    def radial(s,x,y,r,col,a=1,ry=None):
        if a<=0: return
        c=s.c; s.used=True; c.save(); c.translate(x,y); c.scale(1,(ry or r)/r); c.new_path(); c.arc(0,0,r,0,7); c.set_source(rad(0,0,r,(col,a),(col,a*.55),(col,a*.18),(col,0))); c.fill(); c.restore()
    def poly(s,pts,col,a=1):
        if a<=0: return
        c=s.c; s.used=True; c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source(col) if not isinstance(col,str) else c.set_source_rgba(*hx(col,a)); c.fill()
    def cone(s,x,y,tx,ty,w,col,a=1,w0=16,ry=.24):
        "beam from lamp x,y to a pool centred tx,ty"
        s.poly([(x-w0,y),(x+w0,y),(tx+w,ty),(tx-w,ty)],lin(x,y,tx,ty,(col,a*.9),(col,a*.55)))
        c=s.c; c.save(); c.translate(tx,ty); c.scale(1,ry); c.new_path(); c.arc(0,0,w,0,math.pi); c.set_source_rgba(*hx(col,a*.55)); c.fill(); c.restore()
    def pool(s,x,y,w,col,a=1,ry=.24):
        c=s.c; s.used=True; c.save(); c.translate(x,y); c.scale(1,ry); c.new_path(); c.arc(0,0,w,0,7); c.set_source_rgba(*hx(col,a)); c.fill(); c.restore()
    def arr(s,blur):
        s.s.flush(); a=np.frombuffer(s.s.get_data(),np.uint8).reshape(H//4,W//4,4)
        if blur: a=cv2.GaussianBlur(a,(0,0),blur)
        return cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)
LI=Layer(); GL=Layer()
r_=np.random.RandomState(9); _n=sum(cv2.resize(r_.randn(H//s+2,W//s+2).astype('f'),(W,H),interpolation=cv2.INTER_CUBIC)*w for s,w in((1,1.6),(2,1.4),(6,1.1),(40,1.3),(160,1.6)))
yy,xx=np.mgrid[0:H,0:W]; _v=1-.30*np.clip((((xx-960)/1150)**2+((yy-540)/720)**2)-.35,0,1)
PAPER=np.repeat(((248+_n*2.1)*_v).clip(0,255).astype(np.uint8)[...,None],4,2)
_bg={}
def BG(name,fn,blur=0):
    if name not in _bg:
        s=C.ImageSurface(C.FORMAT_RGB24,W+2*MX,H+2*MY); o=(g.c,g.b,g.boil); g.c=C.Context(s); g.b=0; g.c.translate(MX,MY); fn(); g.c,g.b,g.boil=o; s.flush()
        if blur: a=np.frombuffer(s.get_data(),np.uint8).reshape(H+2*MY,W+2*MX,4); a[:]=cv2.GaussianBlur(a,(0,0),blur)
        s.mark_dirty(); _bg[name]=s
    g.c.save(); g.c.set_source_surface(_bg[name],-MX,-MY); g.c.get_source().set_filter(C.FILTER_BILINEAR); g.c.paint(); g.c.restore()
def cam(x=960,y=540,z=1.,shake=0,t=0):
    if shake: x+=shake*math.sin(t*61); y+=shake*math.cos(t*47)
    g.cam=(x,y,z); c=g.c; c.translate(960,540); c.scale(z,z); c.translate(-x,-y)
# ---------- people
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1e-3,min(math.hypot(dx,dy),l1+l2-1)); th=math.atan2(dy,dx)
    q=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))))*bend
    return (a[0]+l1*math.cos(th+q),a[1]+l1*math.sin(th+q)),(a[0]+d*math.cos(th),a[1]+d*math.sin(th))
def tube(a,b,l1,l2,bend,w,col,o=5):
    e,f=ik(a,b,l1,l2,bend); return limbp(a,e,f,w,col,o)
def limbp(a,e,f,w,col,o=5):
    c=g.c; m=lambda p,q,k:(lp(p[0],q[0],k),lp(p[1],q[1],k)); p1,p2=m(a,e,.6),m(e,f,.4)
    def pt(dx=0,dy=0): c.new_path(); c.move_to(a[0]+dx,a[1]+dy); c.line_to(p1[0]+dx,p1[1]+dy); c.curve_to(lp(p1[0],e[0],.7)+dx,lp(p1[1],e[1],.7)+dy,lp(p2[0],e[0],.7)+dx,lp(p2[1],e[1],.7)+dy,p2[0]+dx,p2[1]+dy); c.line_to(f[0]+dx,f[1]+dy)
    c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
    pt(); c.set_line_width(w+2*o); src(K); c.stroke()
    if w>4:
        pt(); c.set_line_width(w); src(col); c.stroke()
        pt(w*.2,w*.12); c.set_line_width(w*.5); src(dark(col,.45),.35); c.stroke()
        pt(-w*.2,-w*.12); c.set_line_width(w*.24); src(lite(col,.6),.55); c.stroke()
    return f,math.atan2(f[1]-e[1],f[0]-e[0])
def hand(x,y,ang,col,kind='fist',s=1,fl=1):
    with T(x,y,ang,s,s*fl):
        if kind=='open':
            for q in(-.75,-.28,.18,.62): L([(6,0),(6+25*math.cos(q),25*math.sin(q))],17); 
            L([(0,-2),(4,-25)],17)
            for q in(-.75,-.28,.18,.62): L([(6,0),(6+25*math.cos(q),25*math.sin(q))],9,col)
            L([(0,-2),(4,-25)],9,col); EL(3,0,14,14,col,0)
        elif kind=='point': L([(6,-4),(36,-6)],17); L([(6,-4),(36,-6)],9,col); EL(4,0,15,15,col,5,sh=(-4,-4))
        else: EL(5,0,16,15,col,5,sh=(-4,-4)); L([(2,-9),(12,-12)],5)
def shoe(x,y,d,col,s=1,rot=0):
    with T(x,y,rot,s*d,s): P([(-16,-22),(8,-24),(20,-12),(40,-8),(46,4),(-18,4)],col,5,sm=False,seed=8,sh=(-3,-6)); L([(-18,5),(46,5)],7,lite(col,.7)); 
def hair(r,st,col,t,sway=0):
    s=r/80
    def sp(b,tip,w): 
        a=math.atan2(tip[1]-b[1],tip[0]-b[0])+1.57; P([(b[0]-w*math.cos(a),b[1]-w*math.sin(a))]+[(lp(b[0],tip[0],.6)+6*s,lp(b[1],tip[1],.6))]+[tip]+[(b[0]+w*math.cos(a),b[1]+w*math.sin(a))],col,4,sm=False,amp=.4,seed=12)
    if st=='tuft':
        for b,tp in((-20,(-44,-34)),(0,(-8,-50)),(20,(34,-42)),(34,(58,-22))): sp((b*s,-r*.93),((tp[0]+sway*14)*s,-r+tp[1]*s),7*s)
    elif st=='spike':
        p=[(-r*.98,-r*.1)]
        for i in range(7): a=math.pi*(1.02+.96*i/6); p+=[(r*1.32*math.cos(a+.05),r*1.32*math.sin(a+.05)),(r*.98*math.cos(a+.17),r*.98*math.sin(a+.17))]
        p=p[:-1]+[(r*.98,-r*.12),(r*.5,-r*.52),(0,-r*.42),(-r*.5,-r*.55)]; P(p,col,5,sh=(-8,-8),seed=12)
    elif st=='curly':
        cs=[(r*1.0*math.cos(a),r*.98*math.sin(a),r*.36) for a in np.linspace(math.pi*.97,2.03*math.pi,8)]
        for x,y,q in cs: EL(x,y,q+4,q+4,K,0)
        for x,y,q in cs: EL(x,y,q,q,rad(x-q*.3,y-q*.3,q*1.3,lite(col,.25),col),0)
    elif st=='long':
        P([(-r*1.02,r*.75),(-r*1.18,-r*.1),(-r*.8,-r*1.02),(0,-r*1.25),(r*.8,-r*1.02),(r*1.18,-r*.1),(r*1.02,r*.75),(r*.72,r*.6),(r*.8,-r*.2),(r*.2,-r*.62),(-r*.35,-r*.45),(-r*.82,-r*.12),(-r*.72,r*.6)],col,5,sm=True,sh=(-9,-6),seed=12)
    elif st=='cap':
        P([(r*math.cos(a)*1.04,r*math.sin(a)*1.04-4) for a in np.linspace(math.pi*1.03,1.97*math.pi,12)],col,5,sh=(-8,-6),seed=12); P([(-r*1.0,-r*.12),(-r*1.62,-r*.02),(-r*1.55,r*.1),(-r*.5,-r*.02),(r*.98,-r*.14)],dark(col,.25),5,sm=False)
    elif st=='pony':
        P(Q((r*.8,-r*.6),(r*1.9,-r*.9+8*sway),(r*1.5,r*.5),8)+Q((r*1.5,r*.5),(r*1.3,-r*.3),(r*.9,-r*.2),6),col,5,sh=(-6,-6)); P([(r*math.cos(a)*1.05,r*math.sin(a)*1.05) for a in np.linspace(math.pi*1.02,1.98*math.pi,12)]+[(r*.4,-r*.5),(-r*.4,-r*.55)],col,5,sh=(-8,-6),seed=12)
def eyes(r,mood,t,look,ly,skin,glow=None):
    s=r/80; ex=29*s; y=-5*s+ly*13*s; lx=look*20*s; o=5.5*s; bl=(t*.31+r*.013)%1>.968
    for sd in(-1,1):
        q=1-.14*max(0,sd*look); x=sd*ex*q+lx; by=y-31*s
        if mood in('sleep',) or (bl and mood not in('shock','dead','scared')): L(ell(x,y+2*s,15*s,9*s,a0=.15,a1=2.99,n=8),o*1.2,sm=True); 
        elif mood=='joy': L(ell(x,y+8*s,15*s,17*s,a0=3.45,a1=5.97,n=8),o*1.35,sm=True)
        elif mood=='dead': L([(x-12*s,y-12*s),(x+12*s,y+12*s)],o*1.4);L([(x+12*s,y-12*s),(x-12*s,y+12*s)],o*1.4)
        elif mood in('shock','scared'):
            EL(x,y,22*s,26*s,rad(x,y-6*s,30*s,WH,WH,'#c9d3ee'),o,seed=14); EL(x+look*7*s,y+ly*6*s,7.5*s,8.5*s,K,0); EL(x+look*7*s-3*s,y-4*s,2.6*s,2.6*s,WH,0)
        elif mood=='wide': EL(x,y,20*s,22*s,WH,o,seed=14); EL(x+look*8*s,y+ly*8*s,10*s,11*s,K,0); EL(x+look*8*s-4*s,y+ly*8*s-5*s,3.6*s,3.6*s,WH,0)
        else:
            EL(x,y,11*s,16*s,K,0); EL(x-3.5*s,y-6*s,3.8*s,4.6*s,WH,0); EL(x+3*s,y+6*s,2*s,2.2*s,WH,0,a=.7)
            if mood in('tired','bored','smug'):
                d=(3 if mood=='tired' else -2)*s; P([(x-18*s,y-20*s),(x+18*s,y-20*s),(x+17*s,y+d),(x-17*s,y+d)],skin,0,amp=0); L([(x-17*s,y+d),(x+17*s,y+d)],o)
            if mood=='tired': L(ell(x,y+17*s,15*s,8*s,a0=.4,a1=2.74,n=6),3*s,dark(skin,.4),sm=True)
        if mood in('sad','tired','scared','worry'): L([(x-15*s*sd,by-7*s),(x+14*s*sd,by+5*s)],o*1.3)
        elif mood in('det','angry'): L([(x-15*s*sd,by+12*s),(x+15*s*sd,by-1*s)],o*1.5)
        elif mood in('think','bored'): L([(x-14*s,by+(-9 if sd>0 else 5)*s),(x+14*s,by+(-4 if sd>0 else 5)*s)],o*1.2)
        elif mood not in('dead','sleep'): L(ell(x,by+7*s-(6*s if mood in('shock','wide') else 0),16*s,11*s,a0=3.75,a1=5.67,n=6),o*1.2,sm=True)
def mouth(r,mood,t,look,ly,talk=0):
    s=r/80; x=look*17*s; y=36*s+ly*9*s; o=5.5*s
    if mood in('joy','happy'):
        p=[(x+30*s*math.cos(a),y-10*s+(32 if mood=='joy' else 25)*s*math.sin(a)) for a in np.linspace(0,math.pi,12)]; P(p,'#7c1530',o,seed=15)
        with clip(p): EL(x,y+17*s,17*s,11*s,'#ff7b87',0); rect(x-30*s,y-11*s,60*s,8*s,WH)
        P(p,None,o,seed=15)
    elif mood in('shock','scared'): EL(x,y+4*s,13*s,17*s,'#7c1530',o); EL(x,y+12*s,7*s,6*s,'#ff7b87',0)
    elif mood=='sleep': EL(x,y,8*s,(7+3*math.sin(t*2.2))*s,'#7c1530',o*.8)
    elif mood in('sad','tired','worry','dead'): L(Q((x-19*s,y+7*s),(x,y-9*s),(x+19*s,y+7*s),6),o*1.2,sm=True)
    elif mood in('det','smug'): L(Q((x-18*s,y+1*s),(x+4*s,y+11*s),(x+22*s,y-7*s),6),o*1.3,sm=True)
    elif mood=='angry': L(Q((x-20*s,y+8*s),(x,y-4*s),(x+20*s,y+8*s),6),o*1.4,sm=True)
    elif mood=='smile': L(Q((x-22*s,y-3*s),(x,y+18*s),(x+22*s,y-3*s),8),o*1.3,sm=True)
    else: L([(x-14*s,y+1*s),(x+14*s,y-1*s)],o*1.2)
def head(r,skin=WH,mood='neutral',t=0,look=0,ly=0,hs='tuft',hc=K,blush=.35,sway=0,glasses=False):
    s=r/80
    if hs=='long': P([(-r*1.05,r*.9),(-r*1.15,-r*.2),(0,-r*1.2),(r*1.15,-r*.2),(r*1.05,r*.9)],dark(hc,.3),5,sm=True)
    EL(0,0,r,r*.98,rad(-r*.35,-r*.4,r*1.75,lite(skin,.45),skin,skin,mix(skin,'#6a6fb0',.35)),7*max(.75,s),seed=7,sh=(-r*.13,-r*.12,.13),hi=(r*.07,r*.08,.35))
    if blush:
        for sd in(-1,1): soft(sd*47*s+look*16*s,20*s+ly*9*s,20*s,12*s,'#ff5a78',blush)
    eyes(r,mood,t,look,ly,skin); mouth(r,mood,t,look,ly)
    if glasses:
        for sd in(-1,1): EL(sd*29*s+look*20*s,-4*s+ly*13*s,25*s,24*s,None,5*s,col='#2b2f57')
        L([(-6*s+look*20*s,-6*s),(6*s+look*20*s,-6*s)],5*s,'#2b2f57')
    hair(r,hs,hc,t,sway)
HO='#2f7fe0'
HERO=dict(skin='#ffffff',top=HO,arm=HO,leg='#2c3464',shoe='#f0563f',hand='#ffffff',hs='tuft',hc=K,hood=True)
def FO(col,hs='spike',hc=None,**k): return dict(dict(skin=col,top=col,arm=col,leg=col,shoe=dark(col,.35),hand=lite(col,.2),hs=hs,hc=hc or dark(col,.55),hood=False),**k)
PZ=dict(x=0,y=0,s=1,rot=0,hip=181,lean=0,tilt=0,lf=(-40,0),rf=(40,0),la=(9,7),ra=(9,7),bk=(1,-1),look=0,ly=0,mood='neutral',hk=('fist','fist'),fd=(-1,1),sway=0,legs=True,fr=(0,0),side=0)
def kf(t,ks):
    ks=[(k[0],dict(PZ,**k[1])) if i==0 else k for i,k in enumerate(ks)]; cur=dict(ks[0][1])
    if t<=ks[0][0]: return cur
    for a,b in zip(ks,ks[1:]):
        nx=dict(cur,**b[1]); e=b[2] if len(b)>2 else eio
        if t>=b[0]: cur=nx; continue
        u=e((t-a[0])/(b[0]-a[0])); o={}
        for k,v in nx.items():
            w=cur[k]
            if k=='side': o[k]=w if u<.5 else v; continue
            if isinstance(v,(int,float)) and not isinstance(v,bool): o[k]=lp(w,v,u)
            elif isinstance(v,tuple) and isinstance(v[0],(int,float)): o[k]=tuple(lp(i,j,u) for i,j in zip(w,v)) if k not in('bk','fd') else (v if u>.5 else w)
            else: o[k]=v if u>.35 else w
        return o
    return cur
def fig(t,look_=HERO,shirt=None,shadow=True,hold=None,coat=False,**kw):
    p=dict(PZ,**kw); D=look_; s=p['s']; br=2.5*math.sin(t*2.3+p['x']*.01)
    if shadow: soft(p['x'],p['y']+4,115*s,20*s)
    with T(p['x'],p['y'],p['rot'],s):
        hp=(0,-p['hip']); ln=p['lean']; n=(140*math.sin(ln),-p['hip']-140*math.cos(ln)+br); cx,sx=math.cos(ln),math.sin(ln)
        sv=p['side']; hs=[None,None]; w1=50 if shirt else 44 if D['hood'] or coat else 38; sh=(n[0],n[1]+26)
        def arm(i):
            A,E=p['la' if i==0 else 'ra']; sd=-1 if i==0 else 1; off=(w1-9)*(.12 if sv else 1); A,E=math.radians(A),math.radians(E); a=(sh[0]+sd*off*cx,sh[1]+sd*off*sx+(4 if sv else 0)); l_=ln*.6*sd
            e=(a[0]+76*sd*math.sin(A+l_),a[1]+76*math.cos(A+l_)); f=(e[0]+76*sd*math.sin(A+E+l_),e[1]+76*math.cos(A+E+l_))
            col='#ffffff' if shirt else D['arm']
            if sv and i==0: col=dark(col,.28)
            hs[i]=limbp(a,e,f,18,col); q=hs[i]; hand(q[0][0],q[0][1],q[1],D['hand'],p['hk'][i],1,(-1 if i==0 else 1) if not sv else sv)
        if sv: arm(0)
        if p['legs']:
            for f,b,d,o,fr in((p['lf'],p['bk'][0],p['fd'][0],-1,p['fr'][0]),(p['rf'],p['bk'][1],p['fd'][1],1,p['fr'][1])):
                e,_=tube((o*(4 if sv else 15),hp[1]-4),(f[0],f[1]-12),88,88,b,19,dark(D['leg'],.3) if sv and o<0 else D['leg']); shoe(e[0],e[1]+12,d,D['shoe'],.95,fr)
        sh=(n[0],n[1]+26)
        def pt(u,v): # u across, v down torso 0..1
            return (lp(n[0],hp[0],v)+u*cx,lp(n[1]+4,hp[1]+10,v)+u*sx)
        tc=shirt or D['top']; ws=.84 if sv else 1; w1*=ws; w2=46 if shirt else 40 if coat else 34 if D['hood'] else 29
        b=[pt(-w1*.55,0),pt(-w1,.16),pt(-w2-2,.6),pt(-w2,1.0 if not coat else 1.45),pt(0,1.04 if not coat else 1.5),pt(w2,1.0 if not coat else 1.45),pt(w2+2,.6),pt(w1,.16),pt(w1*.55,0)]
        P(b,lin(n[0]-50,0,n[0]+55,0,lite(tc,.22),tc,dark(tc,.28)),6,seed=9,sm=False,sh=(-11,-4,.22))
        if shirt: # silly duck shirt
            x,y=pt(0,.48); EL(x,y,34,33,'#fff3b0',5); EL(x-12,y-8,5,7,K,0);EL(x+12,y-8,5,7,K,0); P([(x-20,y+6),(x,y-1),(x+20,y+6),(x+12,y+20),(x-12,y+20)],'#ff7a1a',4)
        elif coat: L([pt(0,.12),pt(0,1.48)],4); P([pt(-20,-.02),pt(0,.34),pt(20,-.02)],'#7fc4f2',4); [EL(*pt(9,.55+.25*i),3.5,3.5,K,0) for i in range(3)]; R(pt(12,.5)[0]+3,pt(12,.5)[1]-10,20,24,None,3)
        elif D['hood']:
            P([pt(-20,.66),pt(20,.66),pt(26,.93),pt(-26,.93)],dark(tc,.12),4,seed=10); P([pt(-38,.1),pt(-30,-.08),pt(0,.04),pt(30,-.08),pt(38,.1),pt(16,.24),pt(0,.27),pt(-16,.24)],dark(tc,.2),5,sm=True,seed=11)
            for u in(-9,9): L([pt(u,.24),pt(u*1.1,.46)],4,WH)
        with T(n[0]+72*math.sin(ln+p['tilt']),n[1]-70*math.cos(ln+p['tilt']),ln+p['tilt']): head(80,D['skin'],p['mood'],t,p['look'],p['ly'],D['hs'],D['hc'],sway=p['sway'],glasses=D.get('glasses',False))
        if not sv: arm(0)
        arm(1)
        if hold: hold(hs[0][0],hs[1][0])
def bust(x,y,s,D,t,mood='neutral',look=0,ly=0,tilt=0,w=62):
    with T(x,y+2*math.sin(t*2+x),0,s):
        P([(-w*.5,-46),(-w,-14),(-w*1.12,90),(w*1.12,90),(w,-14),(w*.5,-46)],lin(-w,0,w,0,lite(D['top'],.2),D['top'],dark(D['top'],.3)),6,seed=9,sh=(-12,-4,.22))
        with T(0,-112,tilt): head(76,D['skin'],mood,t,look,ly,D['hs'],D['hc'],glasses=D.get('glasses',False))
CO=['#ff8a3d','#36c7b0','#9a6bff','#8fd14f','#ffcf3f','#ff6b9d','#4db6ff','#f2604c']
HS=['spike','long','cap','curly','tuft','pony']
def crowd(i,**k): return FO(CO[i%8],HS[(i*5+i//6)%6],**k)
def gait(dist,d,s=1,st=60,up=30,swing=32,flex=22):
    """feet/arms for a walk of `dist` px travelled in direction d (+1 right). Planted foot never slides."""
    ph=dist/(4*st*s)
    def foot(q):
        q%=1
        if q<.5: return (d*st*(1-4*q),0),0
        u=(q-.5)*2; return (d*(-st+2*st*eio(u)),-up*math.sin(math.pi*u)),d*.55*math.sin(math.pi*u)*(1-1.6*u)
    (L_,r1),(R_,r2)=foot(ph),foot(ph+.5); w=swing*math.cos(2*math.pi*ph)
    return dict(lf=L_,rf=R_,fr=(r1,r2),fd=(d,d),bk=(-d,-d),side=d,hip=172+5*abs(math.sin(2*math.pi*ph)),la=(w*d,-flex*d),ra=(w*d,flex*d),sway=.35*math.sin(4*math.pi*ph))
def star(x,y,r,col='#ffd84a',lw=4,rot=0): P([(x+(r if i%2==0 else r*.45)*math.sin(i*math.pi/5+rot),y-(r if i%2==0 else r*.45)*math.cos(i*math.pi/5+rot)) for i in range(10)],col,lw)
def cloudp(cs,col=WH,lw=5,a=1):
    for i,(x,y,q) in enumerate(cs): EL(x,y,q+lw,q+lw,K,0,seed=60+i,a=a)
    for i,(x,y,q) in enumerate(cs): EL(x,y,q,q,col,0,seed=60+i,a=a)
def bubble(x,y,w,h,k,tail=None,col=WH):
    if k<=0: return
    with T(x,y,0,k):
        n=12; q=min(w,h)*.25; cs=[(w*.43*math.cos(2*math.pi*i/n),h*.4*math.sin(2*math.pi*i/n),q) for i in range(n)]
        for i,(a,b,r) in enumerate(cs): EL(a,b,r+5,r+5,K,0,seed=60+i)
        for i,(a,b,r) in enumerate(cs): EL(a,b,r,r,col,0,seed=60+i)
        EL(0,0,w*.45,h*.42,col,0)
        if tail:
            for u,r in((1.,20),(1.22,12)): EL(tail[0]*u,tail[1]*u,r,r,col,5)
def book(x,y,rot,col,s=1):
    with T(x,y,rot,s): P([(-46,-32),(46,-32),(46,32),(-46,32)],col,5,sh=(-8,-6)); L([(-34,-30),(-34,30)],5,dark(col,.4)); R(-16,-18,44,16,lite(col,.75),3,3); L([(-44,37),(46,37)],7,'#efe6d0')
def paper(x,y,rot,s=1):
    with T(x,y,rot,s): P([(-28,-36),(28,-34),(26,36),(-27,34)],'#fffdf4',4); [L([(-16,-20+12*i),(16,-19+12*i)],3,'#8fa0c4') for i in range(4)]
def gtitle(s,x,y,size,k,c0='#fff2a8',c1='#ff9d1c',sc='#2a1440',rot=0,a=1): return TX(s,x,y,size,c0,c1,'L',11,sc,10,k,rot,a)
# ---------- compose
def finish(frame,light=None,gl=False,blurL=9,blurG=7):
    if light: cv2.multiply(frame,LI.arr(blurL),dst=frame,scale=1/128)
    if gl: cv2.add(frame,GL.arr(blurG),dst=frame)
