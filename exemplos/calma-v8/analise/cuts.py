import numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw
import render as R
def f(p):
    rd=R.Rd('out.mp4'); o=[]
    for i,(c,kd) in enumerate(R.CUT):
        if i%5!=p: continue
        t=Image.new('RGB',(320*2,196))
        for j,d in enumerate((-1,0)): t.paste(Image.fromarray(rd.near((c+d)/60)).resize((320,180)),(320*j,16))
        ImageDraw.Draw(t).text((3,2),f'{c} {kd} {c/60:.2f}s',fill=(255,255,0)); o.append((i,t))
    return o
if __name__=='__main__':
    with ProcessPoolExecutor(5) as e: A=sorted([x for L in e.map(f,range(5)) for x in L],key=lambda x:x[0])
    s=Image.new('RGB',(640*4,196*9)); [s.paste(t,(640*(i%4),196*(i//4))) for i,t in A]; s.save('v/cuts.jpg')
