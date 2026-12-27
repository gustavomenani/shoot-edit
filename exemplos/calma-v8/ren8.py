import numpy as np,json,sys,av,subprocess,os
from PIL import Image,ImageFilter,ImageChops
sys.argv_=sys.argv; H=os.path.dirname(os.path.abspath(__file__)).replace('\\','/'); E=H+'/../edit/'; SRC='C:/Users/USUARIO/Documents/CS2 EDIT/'; FF='C:/Users/USUARIO/Documents/LosslessCut-win-x64/resources/ffmpeg.exe'
pl=json.load(open(H+'/plan.json')); C=json.load(open(E+'clips.json')); SG=pl['segs']; NV,NF,X=pl['NV'],pl['NF'],pl['X']; MI=json.load(open(H+'/mi.json')) if os.path.exists(H+'/mi.json') else []
for s in SG: s['st']=np.array(s['st']); s['v']=np.array(s['v'])
RM=json.load(open(H+'/rm.json'))['m'] if os.path.exists(H+'/rm.json') else {}; PT={}
KF=np.array([k['f'] for k in pl['K']]); DIP=[f for f,k,_ in pl['cuts'] if k=='dip']; FAD=[f for f,k,_ in pl['cuts'] if k=='fade']; RND=[(f,X if k=='fade' else 0) for f,k,_ in pl['cuts'] if k in('fade','round')]
sm=lambda x:min(1,max(0,x))**2*(3-2*min(1,max(0,x)))
LK={k['clip']:k for k in pl['K'] if k['last'] and k['clip']!='h5'}
MASK=[]
class Rd:
    def __init__(s,path,t0=0,mi=False): s.c=av.open(path); s.v=s.c.streams.video[0]; s.v.thread_type='AUTO'; s.v.codec_context.thread_count=3; s.buf=[]; s.it=None; s.mi=mi; s.t0=t0; s.eof=False
    def fill(s,a,b):
        if s.it is None or (s.buf and a<s.buf[0][0]-.02) or (s.buf and a>s.buf[-1][0]+1.0): s.c.seek(int(max(0,(a-s.t0)-.05)/s.v.time_base),stream=s.v); s.it=s.c.decode(s.v); s.buf=[]; s.eof=False
        while not s.eof and (not s.buf or s.buf[-1][0]<b+.02):
            try: f=next(s.it)
            except StopIteration: s.eof=True; break
            t=s.t0+f.time
            if t>=a-.06: s.buf.append([t,f,None])
        while len(s.buf)>2 and s.buf[1][0]<a-.05: s.buf.pop(0)
    def arr(s,e):
        if e[2] is None: e[2]=e[1].to_ndarray(format='rgb24')
        return e[2]
    def near(s,t): s.fill(t-.02,t+.02); return s.arr(min(s.buf,key=lambda e:abs(e[0]-t)))
    def expo(s,t,w):                       # true shutter: every source frame weighs what it covers of the exposure
        s.fill(t-w/2-.02,t+w/2+.02); h=1/120; L=[]
        for e in s.buf:
            o=min(e[0]+h,t+w/2)-max(e[0]-h,t-w/2)
            if o>0: L.append((e,o))
        T=sum(o for _,o in L)
        L=[(e,o/T) for e,o in L if o/T>.10] or [(min(s.buf,key=lambda e:abs(e[0]-t)),1.)]
        if len(L)==1: return s.arr(L[0][0])
        T=sum(o for _,o in L); W=[int(round(256*o/T)) for _,o in L]; W[int(np.argmax(W))]+=256-sum(W); a=np.zeros((1080,1920,3),np.uint16)
        for (e,_),w_ in zip(L,W): a+=s.arr(e).astype(np.uint16)*np.uint16(w_)
        return ((a+128)>>8).astype(np.uint8)
yy,xx=np.mgrid[0:1080,0:1920]; r=np.sqrt(((xx-960)/1150)**2+((yy-540)/800)**2); VG=np.clip(1-.15*np.clip((r-.5)/.8,0,1)**1.7,0,1)
S4=int(os.environ.get('ESCALA','1')); OW,OH=1920*S4,1080*S4; _v=np.asarray(Image.fromarray(VG.astype(np.float32)).resize((OW,OH),Image.BILINEAR)); VIG=Image.fromarray(np.repeat((_v*255+np.random.default_rng(1).random(_v.shape)).clip(0,255).astype(np.uint8)[...,None],3,2)); DN=np.random.default_rng(2).integers(-1,2,(OH+64,OW+64,1),dtype=np.int16); Yw=np.array([.2126,.7152,.0722])
def lut(m,col):                           # chill grade: soft light, matte contrast, calm colours, nothing clipped
    K=LK_; gam=np.clip(np.log(K['mid'])/np.log(np.clip(m,.06,.6)),.60,1.25)
    def f(R,G,B):
        x=np.array([R,G,B],float); d=max(0,x[2]-max(x[0],x[1])); p=max(0,min(x[0],x[2])-x[1]); e=max(0,x[0]-max(x[1],x[2]))
        x+=np.array([0,.04*d+.10*e,-.06*d]); x=np.clip(x,0,1); Yi=max(x@Yw,1e-4); Yo=Yi**gam; g3=x**gam; x=.5*g3+.5*x*Yo/Yi      # lift half on luminance: colour keeps its depth
        s=x*x*(3-2*x); x=(1-K['con'])*x+K['con']*s; Y=x@Yw
        sh=1-sm((Y-.45)/.25); q=max(0,min(x[0],x[2])-x[1])*sh; x=x+np.array([0,.8*q,-.8*q])*K['mg']      # purple cast out of shaded stone, sky untouched
        wb=np.array(K['wb']); nb=1-sm((x[2]-max(x[0],x[1])-.03)/.10); x=x*(1+(wb-1)*nb*sh)                   # warm neutral stone
        r_=x[0]-x[2]
        if r_>0: s_=r_/max(x[0],1e-4); gt=x[2]+K['gd']*r_; x[1]+=max(0,gt-x[1])*K['gs']*(1-sm((s_-.50)/.25))      # salmon -> sand; real reds stay red
        Y=x@Yw
        c=x-Y; m_=np.abs(c).max(); og=sm((x[0]-x[2]-.22)/.30)*sm((Y-.15)/.25); c=c*(1-.34*og); c=c*(K['sat']*(1+K['vib']*np.exp(-m_/.10))*col); m_=np.abs(c).max(); c=c*(K['sc']*np.tanh(m_/K['sc'])/m_ if m_>1e-5 else 1)      # strong colours are eased, soft ones stay
        k=K['kn']; Yn=Y if Y<=k else k+(K['top']-k)*np.tanh((Y-k)/(K['top']-k)); c=c*(1-.35*sm((Y-.6)/.4)); x=Yn+c      # soft shoulder on luminance keeps the hue of the sky
        h=sm((Y-.18)/.55); lo,hi=np.array(K['lo']),np.array(K['hi']); w=lo+(hi-lo)*h; k_=1-sm(d*5)*.85; w=1+(w-1)*col*k_; x=x*w/(w@Yw)
        x=K['bl']+x*(1-K['bl']); return tuple(np.clip(np.where(x>.78,.78+.135*np.tanh((x-.78)/.135),x),0,1))
    return ImageFilter.Color3DLUT.generate(33,f)
LKS=[dict(mid=.27,con=.42,sat=.98,sc=.40,kn=.56,top=.84,bl=.004,vib=.15,mg=.45,wb=(1.02,1.008,.95),gd=.50,gs=.5,lo=(1.005,1.005,.985),hi=(1.02,1.008,.96)),
     dict(mid=.29,con=.48,sat=1.06,sc=.42,kn=.56,top=.84,bl=.004,vib=.20,mg=.60,wb=(1.03,1.01,.93),gd=.52,gs=.6,lo=(1.005,1.005,.98),hi=(1.02,1.01,.95))]
LK_=LKS[int(os.environ.get('LK','1'))]
def _fm(w,h,e):                           # feathered box; e = sides that touch the screen edge stay solid
    m=Image.new('L',(w+60,h+60)); m.paste(255,(8 if 'l' in e else 38,0 if 't' in e else 36,w+60 if 'r' in e else w+22,h+60 if 'b' in e else h+24)); return m.filter(ImageFilter.GaussianBlur(3)).crop((30,30,w+30,h+30))
FPS={c:[((806,1036,1114,1080),'b')] if c in('i6','h5') else [((888,1036,1032,1080),'b')] for c in C}; FPS['h5']=FPS['h5']+[((1692,0,1920,52),'tr')]
FM={}
def nofps(a,c):                           # blur the FPS / latency readouts
    im=Image.fromarray(a)
    for r,e in FPS[c]:
        w,h=r[2]-r[0],r[3]-r[1]
        if (r,e) not in FM: FM[(r,e)]=_fm(w,h,e)
        x=im.crop(r); im.paste(x.filter(ImageFilter.BoxBlur(12)).filter(ImageFilter.GaussianBlur(7)),r[:2],FM[(r,e)])
    return np.array(im)
HUD=[(0,836,660,1010),(1340,40,1920,300),(520,0,1400,92),(0,0,560,60),(440,960,1500,1080),(1640,740,1920,1080),(0,1000,300,1080),(0,270,280,330),(0,600,220,740)]
def hud(a,j,w,x_):                           # screen text does not move: keep it from the real frames
    A=Image.open(f'{H}/rin{x_}/{j+1:08d}.png').convert('RGB'); B=Image.open(f'{H}/rin{x_}/{j+2:08d}.png').convert('RGB'); im=Image.fromarray(a)
    for r in HUD:
        x=A.crop(r); y=B.crop(r); d=np.asarray(ImageChops.difference(x,y)).max(2); L=x.convert('L'); l=np.asarray(L).astype(int)-np.asarray(L.filter(ImageFilter.BoxBlur(9))).astype(int)
        t=(d<16)&(l>20); n=Image.fromarray((t*255).astype(np.uint8)).filter(ImageFilter.BoxBlur(3)).point(lambda v:255 if v>26 else 0); q=n.resize((max(1,n.width//4),max(1,n.height//4)),Image.BOX).point(lambda v:255 if v>60 else 0).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(1)).resize(n.size,Image.BILINEAR)
        im.paste(Image.blend(x,y,w),r[:2],q)
    return np.array(im)
CH=(0,772,612,1000); CF=np.zeros((228,612),np.float32); CF[8:-6,:]=1; CF[:,-40:]*=np.linspace(1,0,40)[None]; CF=np.asarray(Image.fromarray((CF*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))).astype(np.float32)/255
def box(x,k): 
    p=np.pad(x,((k+1,k),(k+1,k))+((0,0),)*(x.ndim-2),'edge').cumsum(0,dtype=np.float64).cumsum(1); n=2*k+1
    return (p[n:,n:]-p[:-n,n:]-p[n:,:-n]+p[:-n,:-n])/n/n
CM=dict(np.load(H+'/chat.npz')) if os.path.exists(H+'/chat.npz') else {}
def inkmap(a):                            # full-strength chat letters of one source frame
    x0,y0,x1,y1=CH; r=a[y0:y1,x0:x1].astype(np.float32); m=r.max(2); hp=m-box(m,8); ex=r[...,1]-np.maximum(r[...,0],r[...,2]); t=((hp>24)|(ex>30)).astype(np.float32)
    lf=np.convolve(t[:,6:90].mean(1),np.ones(9)/9,'same')>.13; t*=(np.convolve(lf,np.ones(15),'same')>0)[:,None]; return box(t,6)>.09
def chat(a,c,t):                          # union of the letters seen around this moment, so fading lines are covered too
    if c+'_t' not in CM: return a
    w=np.where((CM[c+'_t']>t-.95)&(CM[c+'_t']<t+.40))[0]
    M=np.unpackbits(CM[c+'_m'][w],axis=-1)[...,:612].any(0) if len(w) else None
    if M is None or not M.any(): return a
    M=M.copy(); B=M.copy(); M[11:]|=B[:-11]; M[21:]|=B[:-21]          # a new line slides in from one row below
    x0,y0,x1,y1=CH; r=a[y0:y1,x0:x1].astype(np.float32); m=r.max(2); q=np.asarray(Image.fromarray(m.astype(np.uint8)).filter(ImageFilter.RankFilter(17,80))).astype(np.float32)
    w_=(m<=q+1).astype(np.float32)+1e-4; bg=box(r*w_[...,None],10)/box(w_,10)[...,None]; dv=np.abs(r-bg).max(2); ch_=(r-m[...,None])-(bg-bg.max(2,keepdims=True)); cv=np.abs(ch_).max(2)      # letters: far from the dark ground between them, in light or in colour
    big=np.asarray(Image.fromarray((M*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)/255*CF
    bad=(((dv>13)|(cv>9))&(big>.02)).astype(np.float32); keep=np.clip(1-5*box(bad,1),0,1)+1e-4; f=0; W=0
    for k,g in ((6,1.),(14,.06),(34,.004)): f=f+g*box(r*keep[...,None],k); W=W+g*box(keep,k)
    f=box(f/W[...,None],3); S_=Image.fromarray(np.clip(f,0,255).astype(np.uint8)).resize((102,38),Image.BOX); md=np.asarray(S_.filter(ImageFilter.MedianFilter(17)).resize((612,228),Image.BICUBIC)).astype(np.float32)
    dc=np.abs((f-f.mean(2,keepdims=True))-(md-md.mean(2,keepdims=True))).max(2); g_=box(np.clip((dc-5)/6,0,1),5); f=f+(md-f)*np.clip(g_*1.8,0,1)[...,None]          # leftover colour blobs take the colour around them
    a=a.copy(); a[y0:y1,x0:x1]=np.clip(r+(f-r)*np.clip(big*1.6,0,1)[...,None]+np.random.default_rng(5).random(r.shape[:2])[...,None],0,255).astype(np.uint8); return a
GL=(353,354); GM=Image.fromarray(((np.clip(1.25-np.sqrt(((xx-960)/640)**2+((yy-860)/520)**2),0,.35)/.35)*255*(yy<965)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))
class Ren:
    def __init__(s): s.R={}; s.lc={}; s.bn={}
    def src(s,q,n):
        g=SG[q]; i=n-g['f0']; t=float(g['st'][i]); v=float(g['v'][i]); c=g['clip']; a=None
        m=RM.get(str(q))
        if v<.985 and m:                      # RIFE frame, 1/240 s grid between the real frames
            p=PT.setdefault(c,None)
            if p is None: p=PT[c]=np.loadtxt(E+f'x/{c}.pts')
            i_=min(max(int(np.searchsorted(p,t+1e-6))-1,m['i0']),m['i1']-1); x_=m['x']; k_=x_*(m['base']+i_-m['i0'])+int(round(min(1,max(0,(t-p[i_])/(p[i_+1]-p[i_])))*x_)); a=np.array(Image.open(f'{H}/rout{x_}/{k_+1:08d}.png').convert('RGB'))
            if k_%x_: a=hud(a,k_//x_,k_%x_/x_,x_)
            if c=='l7' and g['kind']=='exit' and x_==8 and k_//8 in GL:      # game clips through the player model here: dissolve it instead
                u=sm(((k_//8-GL[0])*8+k_%8)/16); A_,B_=(Image.open(f'{H}/rin8/{j+1:08d}.png').convert('RGB') for j in (GL[0],GL[1]+1)); im=Image.fromarray(a); im.paste(Image.blend(A_,B_,u),(0,0),GM); a=np.array(im)
        if c not in s.R: s.R[c]=Rd(SRC+C[c])
        if a is None: a=s.R[c].near(t) if abs(v-1)<.015 else s.R[c].expo(t,v*.80/60)
        k=LK.get(c)                           # game's white banner flash -> its finished VITORIA sign, faded in
        if k and g['kind']=='exit' and .015<t-k['src']<.74 and n>=k['f']:
            if c not in s.bn: s.bn[c]=Rd(SRC+C[c]).near(k['src']+.80)[186:274,756:1164].astype(np.float32)
            a=a.copy(); w_=(np.arange(88)[:,None,None]+.5)/88; f_=lambda r: np.stack([np.convolve(np.pad(r[...,j],8,'edge'),np.ones(17)/17,'valid') for j in range(3)],-1)
            up=f_(a[176:185,756:1164].astype(np.float32).mean(0)); dn=f_(a[275:284,756:1164].astype(np.float32).mean(0)); bg=up*(1-w_)+dn*w_; al=sm((n-k['f']-2)/13); a[186:274,756:1164]=np.clip(bg+(s.bn[c]-bg)*al+.5,0,255).astype(np.uint8)
        a=nofps(a,c)
        for cc,tm,(x0,y0,x1,y1) in MASK:
            if c==cc and t<tm: a=a.copy(); X0=max(0,x0-40); b=Image.fromarray(a[y0-40:y1+40,X0:x1+40]).filter(ImageFilter.GaussianBlur(13)); a[y0:y1,x0:x1]=np.asarray(b)[40:40+y1-y0,x0-X0:x1-X0]
        return a
    def layer(s,q,n,col,z=1.,ch=0.):      # source -> 4K in one Lanczos pass (zoom included), then colour
        k=(SG[q]['clip'],round(col*30)/30)
        if k not in s.lc: s.lc[k]=lut(MED[k[0]],k[1])
        im=Image.fromarray(s.src(q,n)); z=max(1.,z)
        up=lambda p,m:p.resize((OW,OH),Image.LANCZOS,box=(960*(1-1/m),540*(1-1/m),960*(1+1/m),540*(1+1/m)))
        if ch>=.0003: R_,G_,B_=im.split(); im=Image.merge('RGB',(up(R_,z+ch),up(G_,z),up(B_,max(1.,z-ch))))
        else: im=up(im,z)
        dx,dy=(n*37)%64,(n*53)%64; a=np.asarray(im).astype(np.int16)+DN[dy:dy+OH,dx:dx+OW]; return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(s.lc[k])
    def cam(s,n):                         # soft camera: zoom, colour fringe, radial blur
        i=np.searchsorted(KF,n,'right')-1; z=1.;ch=0.;bl=0.
        if i>=0 and not any(KF[i]<f and n>=f+x for f,x in RND):      # a round's zoom ends with that round
            k=pl['K'][i]; u=(n-KF[i])/60; a=.045 if k['last'] else .032; z+=a*min(1,(u+1/60)/.05)*np.exp(-u/.22); ch=(.0042 if k['last'] else .0030)*np.exp(-u/.075)
            if k['last']: z+=(.075 if i==len(KF)-1 else .045)*sm((u-.12)/(4.6 if i==len(KF)-1 else 1.7))      # slow push during the slow motion
        for f0,f1,back_ in pl['push']:      # held kill: camera leans in while the voice swells
            if f0<=n<f1: w=(n-f0)/(f1-f0); z+=.050*(np.sin(np.pi*min(1,w/.92))**2 if back_ else sm(w*1.05))
        for f,kd,_ in pl['cuts']:
            if kd!='fade' and 0<=n-f<14: z+=(.030 if kd=='hard' else .045)*(1-sm((n-f+1)/14))
        return z,ch,bl
    def rad(s,im,bl):                     # soft radial blur, only inside the dissolve
        if bl<.0008: return im
        o=im
        for j in range(1,5): m=1+bl*j; o=Image.blend(o,im.resize((OW,OH),Image.BILINEAR,box=(OW/2*(1-1/m),OH/2*(1-1/m),OW/2*(1+1/m),OH/2*(1+1/m))),1/(j+1))
        return o
    def leak(s,n):                        # warm light leak, drifts across at a round change
        o=np.zeros((68,120,3))
        for j,(f,_) in enumerate(RND):
            u=(n-f)/60
            if -.22<u<.50:
                e=(sm((u+.22)/.20) if u<0 else 1-sm(u/.50)); d=1 if j%2==0 else -1; x=60+d*(u*95-28); y=[14,52,30][j%3]
                g1=np.exp(-(((LX-x)/30)**2+((LY-y)/34)**2)); g2=np.exp(-(((LX-x-d*26)/16)**2+((LY-68+y)/44)**2))
                o+=e*(g1[...,None]*np.array([.33,.17,.06])+g2[...,None]*np.array([.21,.075,.05]))
        return o
    def frame(s,n):
        if n>=NV: return Image.new('RGB',(OW,OH))
        A=[q for q,g in enumerate(SG) if g['f0']<=n<g['f1']]; k0=KF[0]; col=sm((n-(k0-2))/16)
        z,ch,bl=s.cam(n)
        if len(A)>1:                      # round change: old shot drifts in, new one settles
            f=min(FAD,key=lambda f:abs(f-n)); w=(n-(f-X)+.5)/(2*X); im=s.rad(s.layer(A[0],n,col,z+.05*w*w),.0034*w); b=s.rad(s.layer(A[1],n,col,1+.055*(1-sm(w*.55))),.0034*(1-w)); im=Image.blend(im,b,sm(w))
        else:
            f=max([f for f in FAD if f<=n],default=-999); w=(n-(f-X)+.5)/(2*X)
            if n-f<X*2.7: z+=.055*(1-sm(w*.55))
            im=s.layer(A[0],n,col,z,ch)
        b=im.resize((240,135),Image.BOX).point([int(max(0,x-120)*1.25) for x in range(256)]*3).filter(ImageFilter.GaussianBlur(5)).resize((OW,OH),Image.BICUBIC); im=ImageChops.screen(im,b.point([int(x*.15) for x in range(256)]*3))
        im=ImageChops.multiply(im,VIG)
        l=s.leak(n)
        if l.max()>.004: im=ImageChops.screen(im,Image.fromarray((l*.75*255+.5).clip(0,255).astype(np.uint8)).resize((OW,OH),Image.BICUBIC))
        i=np.searchsorted(KF,n,'right')-1; g=1.; k0_=KF[0]
        if i>=0: u=(n-KF[i])/60; g+=.075*min(1,(u+1/60)/.034)*np.exp(-u/.18)
        if n<40: g*=sm((n+3)/40)
        if k0_<=n<k0_+50: g+=.09*np.exp(-(n-k0_)/14)
        if n>NV-110: g*=1-sm((n-(NV-110))/106)
        if abs(g-1)>.003: im=im.point(list(np.clip(np.arange(256)*g+.5,0,255).astype(int))*3)
        return im
LY,LX=np.mgrid[0:68,0:120].astype(float)
def med(c):
    R=Rd(SRC+C[c]); L=[]
    for g in SG:
        if g['clip']==c:
            for i in np.linspace(0,len(g['st'])-1,3).astype(int): a=R.near(float(g['st'][i])); L.append(np.median(a[200:850:8,300:1600:8]@Yw)/255)
    return c,float(np.mean(L))
if os.path.exists(H+'/med.json'): MED=json.load(open(H+'/med.json'))
VF='scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,unsharp=7:7:0.55:7:7:0,noise=c0s=2:c0f=t+u'
def chunk(a,b,out):
    p=subprocess.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r','60','-i','-','-vf',VF,'-c:v','libx264','-preset','fast','-crf','15','-maxrate','220M','-bufsize','300M','-profile:v','high','-level','5.2','-g','60','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',out],stdin=subprocess.PIPE,creationflags=0x4000); R=Ren()
    for n in range(a,b): p.stdin.write(R.frame(n).tobytes())
    p.stdin.close(); sys.exit(p.wait())
if __name__=='__main__':
    m=sys.argv[1]
    if m=='med':
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(6) as e: d=dict(e.map(med,sorted({g['clip'] for g in SG}))); print({k:round(v,3) for k,v in d.items()}); json.dump(d,open(H+'/med.json','w'))
    if m=='chunk': chunk(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    if m=='still':
        R=Ren(); L=[int(x) for x in sys.argv[3:]]; sh=Image.new('RGB',(960*2,540*((len(L)+1)//2))); S=[]
        for i,n in enumerate(L): f=R.frame(n); sh.paste(f.resize((960,540),Image.BOX),(960*(i%2),540*(i//2))); a=np.asarray(f.resize((64,36),Image.BOX)).astype(float); S.append(((a@Yw).mean(),(a.max(2)-a.min(2)).mean(),(a[...,0]-a[...,2]).mean()))
        sh.save(sys.argv[2]); print('lum sat warm',np.round(S,0).tolist(),np.mean(S,0).round(1))
