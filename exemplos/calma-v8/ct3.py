
import ren8 as R,sys,numpy as np,av
from PIL import Image,ImageDraw
from concurrent.futures import ProcessPoolExecutor
def g(L):
    r=R.Ren(); return [(n,r.frame(n).resize((1920,1080)).crop((0,770,660,1010))) for n in L]
if __name__=='__main__':
    L=[4176,1112,1382,2222,2432,3512,3542,3872,4120,1700,500,400]
    with ProcessPoolExecutor(4) as p: N=dict(x for o in p.map(g,[L[i::4] for i in range(4)]) for x in o)
    c=av.open('out2.mp4'); v=c.streams.video[0]; s=Image.new('RGB',(1330*2,244*6))
    for i,n in enumerate(L):
        c.seek(int((n/60-.02)/v.time_base),stream=v)
        for f in c.decode(v):
            if round(f.time*60)>=n: break
        o=f.to_image(width=1920,height=1080).crop((0,770,660,1010)); X=1330*(i%2); Y=244*(i//2); s.paste(o,(X,Y)); s.paste(N[n],(X+664,Y)); ImageDraw.Draw(s).text((X+4,Y+4),str(n),fill=(255,255,0))
    s.save('v/ct.png')
