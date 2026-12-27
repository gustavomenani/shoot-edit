import sys,ren8 as R
from PIL import Image,ImageDraw
from concurrent.futures import ProcessPoolExecutor
def g(L):
    r=R.Ren(); return [r.frame(n).resize((480,270),Image.BOX) for n in L]
if __name__=='__main__':
    L=[int(x) for a in sys.argv[2:] for x in (range(int(a.split('-')[0]),int(a.split('-')[1])+1) if '-' in a else [a])]; C=[L[i::3] for i in range(3)]
    with ProcessPoolExecutor(3) as p: O=list(p.map(g,C))
    s=Image.new('RGB',(480*5,270*((len(L)+4)//5)))
    for k,(c,o) in enumerate(zip(C,O)):
        for n,im in zip(c,o): i=L.index(n); ImageDraw.Draw(im).text((230,4),str(n),fill=(255,255,0)); s.paste(im,(480*(i%5),270*(i//5)))
    s.save(sys.argv[1],quality=90)
