import sys,os,json,subprocess,shutil
K_=sys.argv[1]; MODE=sys.argv[2] if len(sys.argv)>2 else 'full'
ROOT='/home/claude/v'; SRC=f'{ROOT}/s/{K_}' if K_ in 'nabc' else f'{ROOT}/{K_}'
os.chdir(SRC); sys.path[:0]=[SRC]+([] if K_=='n' else [ROOT])
from sc import *
import soundfile as sf; from eng import _kw
sys.path.append(ROOT+'/s'); from shorts import SH
cv2.setNumThreads(1); new(); S=SH[K_]; IX={s['name']:i for i,s in enumerate(TM)}; OUT=f'{ROOT}/s/out'; os.makedirs(OUT,exist_ok=True)
segs=[]
for q in S['cut']:
    n=IX[q[0]]; s=TM[n]; ph=s['ph']; a,b=(q[1],q[2]) if len(q)>1 and q[1] is not None else (0,len(ph)-1); w,cx=q[3] if len(q)>3 else (1680,960)
    f0=0 if a==0 else int((ph[a][0]-.14)*30); f1=s['frames'] if b==len(ph)-1 else int(min(ph[b][1]+.22,ph[b+1][0]-.06)*30); segs.append((n,f0,f1,w,cx,a,b))
TOT=sum(x[2]-x[1] for x in segs)
VW,VH=1080,1920; CY=440; CH=694
def surf(w,h): return C.ImageSurface(C.FORMAT_ARGB32,w,h)
def arr(s): s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_width(),4)
def onc(s,fn):
    o=(g.c,g.b,g.boil); g.c=C.Context(s); g.b=0
    try: fn()
    finally: g.c,g.b,g.boil=o
def basef():
    a,b,c_=S.get('bg',('#7a4dff','#3a1fa8','#150a45')); rect(0,0,VW,VH,rad(540,800,1250,a,b,c_)); 
    for i in range(18): q=i*2*math.pi/18; P([(540,830),(540+2200*math.cos(q),830+2200*math.sin(q)),(540+2200*math.cos(q+.17),830+2200*math.sin(q+.17))],WH,0,a=.05,amp=0)
    soft(540,CY+CH+20,620,60,'#0a0420',.6); P(rr(-20,CY-12,VW+40,CH+24,0),'#ffd23f',0,amp=0); rect(0,CY,VW,CH,'#0d0826')
    L_=S['title']; ys=(150,310) if len(L_)==2 else (230,)
    for i,(w,y) in enumerate(zip(L_,ys)):
        z=170
        while tsurf(w,z,WH,WH,'L',15,'#1a0a24',11)[1]>1000: z-=6
        TX(w,540,y,z,WH if i==0 else '#fff2a8',WH if i==0 else '#ffb21c','L',15,'#1a0a24',11)
    P(rr(390,1498,300,84,42),'#150a45',0,amp=0,a=.65); TX('ببساطة',540,1538,58,'#ffd84a','#ffb21c','L',0)
bs=surf(VW,VH); onc(bs,basef); BASE=arr(bs).copy()
_c={}
def chunks(p):
    ws=p[2].split(); n=max(1,math.ceil(len(ws)/6)); fw=lambda w:font('L',100).getlength(w,**_kw(w))
    def nl(c):
        r,x=1,0
        for w in c:
            if x and x+fw(w)>860: r+=1; x=0
            x+=fw(w)+26
        return r
    while 1:
        k=math.ceil(len(ws)/n); cs=[ws[i:i+k] for i in range(0,len(ws),k)]
        if max(map(nl,cs))<=2: break
        n+=1
    W_=[len(w)+1.5 for w in ws]; tot=sum(W_); t=p[0]; d=p[1]-p[0]; o=[]; j=0
    for c in cs:
        tt=[]
        for w in c: e=t+d*W_[j]/tot; tt.append((t,e)); t=e; j+=1
        o.append((c,tt))
    return o
def capimg(ws,hi):
    k=(tuple(ws),hi)
    if k in _c: return _c[k]
    z=100; f=font('L',z); sp=26; ln=[[]]; x=0
    for i,w in enumerate(ws):
        l=f.getlength(w,**_kw(w))
        if ln[-1] and x+l>860: ln.append([]); x=0
        ln[-1].append((i,w,l)); x+=l+sp
    if len(ln)==2 and len(ln[1])==1 and len(ln[0])>2: ln[1].insert(0,ln[0].pop())
    s=surf(VW,300)
    def dr():
        c=g.c; H0=132; y0=150-H0*len(ln)/2
        for r,l in enumerate(ln):
            tw=sum(q[2] for q in l)+sp*(len(l)-1); x=540+tw/2
            for i,w,wl in l:
                on_=i==hi; S_,sw,sh,top=tsurf(w,z,'#ffe23f' if on_ else WH,'#ffb21c' if on_ else WH,'L',12,'#150a2a',7); xx=x-wl/2-sw/2; yy=y0+r*H0-sum(f.getmetrics())/2+H0/2+top-6*on_
                c.set_source_surface(S_,round(xx),round(yy)); c.paint(); x-=wl+sp
    onc(s,dr); _c[k]=arr(s).copy(); return _c[k]
def blend(dst,im):
    al=im[...,3:].astype(np.uint16); dst[...,:3]=np.minimum(255,im[...,:3]+((dst[...,:3].astype(np.uint16)*(255-al)+127)//255)).astype(np.uint8)
end_s=surf(VW,130)
def e_(): R(110,14,860,100,'#ff3b4e',7,50,sh=(-10,-8)); TX('اشترك: فكرة جديدة كل يوم' if K_[0]=='v' and K_[1:]>='18' else 'الفيديو الكامل على القناة',540,60,66,WH,WH,'L',0)
onc(end_s,e_); ENDP=arr(end_s).copy()
def comp(k,i,done):
    n,f0,f1,w,cx,a,b=segs[k]; fr=frame(n,i,False) if K_!='n' else frame(n,i,False); o=BASE.copy(); t=i/30
    x0=int(max(0,min(W-w,cx-w/2))); h=int(round(w*CH/VW)); 
    if h<=H: cr=fr[(H-h):H,x0:x0+w]; o[CY:CY+CH]=cv2.resize(cr,(VW,CH),interpolation=cv2.INTER_AREA)
    else: hh=int(H*VW/w); y=CY+(CH-hh)//2; o[CY:CY+CH]=cv2.GaussianBlur(cv2.resize(fr[:,240:1680],(VW//8,CH//8)),(0,0),4).repeat(8,0).repeat(8,1)[:CH,:VW] if False else cv2.resize(cv2.GaussianBlur(cv2.resize(fr[:,240:1680],(135,101)),(0,0),5),(VW,CH)); o[y:y+hh]=cv2.resize(fr[:,x0:x0+w],(VW,hh),interpolation=cv2.INTER_AREA)
    cv2.rectangle(o,(0,CY+CH),(int(VW*done/TOT),CY+CH+12),(78,59,255,255),-1)
    for q in TM[n]['ph'][a:b+1]:
        if q[0]-.05<=t<q[1]+.25:
            cs=chunks(q); c=next((c for c in cs if t<c[1][-1][1]),cs[-1]); hi=next((j for j,(u,v) in enumerate(c[1]) if t<v),len(c[0])-1); blend(o[1160:1460],capimg(c[0],hi)); break
    if k==len(segs)-1: blend(o[1474:1604],ENDP)
    return o
if MODE=='sheet':
    T_=[]
    for k,x in enumerate(segs):
        for u in(.3,.85): i=int(x[1]+(x[2]-1-x[1])*u); T_.append(cv2.resize(comp(k,i,sum(z[2]-z[1] for z in segs[:k])+i-x[1])[...,:3],(360,640),interpolation=cv2.INTER_AREA))
    while len(T_)%6: T_.append(np.zeros_like(T_[0]))
    cv2.imwrite(f'{OUT}/{K_}.jpg',np.vstack([np.hstack(T_[i:i+6]) for i in range(0,len(T_),6)])); print(K_,TOT/30)
else:
    P_=int(sys.argv[3]); done=0
    for k,(n,f0,f1,*_) in enumerate(segs):
        if k%2==P_:
            o=f'{OUT}/{K_}_{k:02d}'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','18','-preset','veryfast','-threads','2',o+'.t.mp4'],stdin=subprocess.PIPE)
            for i in range(f0,f1): p.stdin.write(cv2.cvtColor(comp(k,i,done+i-f0),cv2.COLOR_BGRA2RGB).tobytes())
            p.stdin.close(); assert p.wait()==0; os.rename(o+'.t.mp4',o+'.mp4')
        done+=f1-f0
    if P_==0:
        m,sr=sf.read('mix.wav'); A_=[]
        for n,f0,f1,*_ in segs:
            s0=int(round((TM[n]['start']+f0/30)*sr)); L0=int(round((f1-f0)/30*sr)); x=m[s0:s0+L0]; x=np.vstack([x,np.zeros((L0-len(x),x.shape[1]))]); r=int(.03*sr); x=x.copy(); x[:r]*=np.linspace(0,1,r)[:,None]; x[-r:]*=np.linspace(1,0,r)[:,None]; A_.append(x)
        A_=np.vstack(A_); r=int(.4*sr); A_[-r:]*=np.linspace(1,0,r)[:,None]; sf.write(f'{OUT}/{K_}.wav',A_,sr)
        open(f'{OUT}/{K_}.txt','w').write(''.join(f"file '{K_}_{k:02d}.mp4'\n" for k in range(len(segs))))
