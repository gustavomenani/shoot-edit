import numpy as np,json,sys
from concurrent.futures import ProcessPoolExecutor
import av
from PIL import Image,ImageDraw
W=sys.argv[1]; SRC='C:/Users/USUARIO/Documents/CS2 EDIT/'
def seek_frame(c,s,t):
    c.seek(int(max(0,t-.02)/s.time_base),stream=s)
    for f in c.decode(s):
        if f.time>=t-.004: return f
def job(a):
    n,fn,S=a; c=av.open(SRC+fn); s=c.streams.video[0]; s.thread_type='AUTO'; out=[]
    for i,x in enumerate(S):
        f=seek_frame(c,s,x+.02); im=f.to_image(width=400,height=225); ImageDraw.Draw(im).text((150,5),f'{n} #{i+1} {x:.2f}',fill=(255,255,0)); out.append(im)
    return n,out
if __name__=='__main__':
    K=json.load(open(W+'/kills.json')); C=json.load(open(W+'/clips.json')); SH={}; ALL={}
    for n,ks in K.items():
        t=np.loadtxt(f'{W}/x/{n}.pts'); am=np.fromfile(f'{W}/x/{n}.am',np.uint8).reshape(-1,44,80).astype(float); b=(am>150).astype(float); d=np.concatenate([[0],np.abs(np.diff(b,axis=0)).mean((1,2))])
        r=[]
        for k in ks:
            lo=.32 if (n=='i6' and k>29) else .2
            idx=np.where((t>k-lo)&(t<k-.02))[0]; thr=.5*d[idx].max(); r.append(34.344 if (n=='f5' and k>34) else round(float(t[idx[d[idx]>=thr][0]]),4))
        SH[n]=r
        ev=[];last=-1
        for i in np.where(d>.055)[0]:
            if t[i]-last>.12: ev.append(round(float(t[i]),2))
            last=t[i]
        ALL[n]=ev; print(n,'shot-feed',[round(a-b,3) for a,b in zip(r,ks)],'gaps',[round(b-a,2) for a,b in zip(r,r[1:])]); print('    ammo events',ev)
    json.dump(SH,open(W+'/shots.json','w')); json.dump(ALL,open(W+'/ammo.json','w'))
    with ProcessPoolExecutor(6) as p: R=list(p.map(job,[(n,C[n],SH[n]) for n in SH]))
    sh=Image.new('RGB',(400*7,225*12))
    for r,(n,o) in enumerate(R):
        for c,im in enumerate(o): sh.paste(im,(400*c,225*r))
    sh.crop((0,0,2800,1350)).save(W+'/v/k1.jpg'); sh.crop((0,1350,2800,2700)).save(W+'/v/k2.jpg')
