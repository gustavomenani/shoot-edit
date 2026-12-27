import sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw
import ren8 as R
OUT=sys.argv[1] if len(sys.argv)>1 else 'out.mp4'; KK=list(enumerate(R.pl['K'])); CC=list(enumerate(R.pl['cuts']))
def f(p):
    rd=R.Rd(OUT); o=[];q=[]
    for i,k in KK[p*13:(p+1)*13]:
        t=Image.new('RGB',(400,116))
        for j,d in enumerate((-2,-1,0,1,3)): a=Image.fromarray(rd.near((k['f']+d)/60)).resize((1920,1080)); t.paste(a.crop((1150,955,1310,1055)).resize((80,50)),(80*j,14)); t.paste(a.crop((800,430,1120,630)).resize((80,50)),(80*j,65))
        ImageDraw.Draw(t).text((2,1),f"{i+1} {k['clip']}#{k['k']+1} f{k['f']}  -2 -1 [0] +1 +3",fill=(255,255,0)); o.append((i,t))
    return o
def g(p):
    rd=R.Rd(OUT); o=[]
    for i,(c,kd,_) in CC[p*12:(p+1)*12]:
        t=Image.new('RGB',(480,106)); D=(-1,0) if kd!="fade" else (-9,0,9) if kd=='fade' else (-16,0,20)
        for j,d in enumerate(D): t.paste(Image.fromarray(rd.near((c+d)/60)).resize((160,90)),(160*j,15))
        ImageDraw.Draw(t).text((2,1),f'{c} {kd} {c/60:.2f}s',fill=(255,255,0)); o.append((i,t))
    return o
if __name__=='__main__':
    with ProcessPoolExecutor(5) as e: A=sorted([x for L in e.map(f,range(5)) for x in L],key=lambda x:x[0]); B=sorted([x for L in e.map(g,range(5)) for x in L],key=lambda x:x[0])
    s=Image.new('RGB',(405*5,118*13)); [s.paste(t,(405*(i%5),118*(i//5))) for i,t in A]; s.save('v/kills.png'); s=Image.new('RGB',(485*4,108*16)); [s.paste(t,(485*(i%4),108*(i//4))) for i,t in B]; s.save('v/cuts.jpg')
