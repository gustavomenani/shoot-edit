import numpy as np,json,sys
from PIL import Image,ImageDraw
W=sys.argv[1]; pl=json.load(open(W+'/plan.json')); ex=pl['extra']; sh=Image.new('L',(10*250,4*110)); d=ImageDraw.Draw(sh)
for i,(f,c,a,v) in enumerate(ex):
    t=np.loadtxt(f'{W}/x/{c}.pts'); am=np.fromfile(f'{W}/x/{c}.am',np.uint8).reshape(-1,44,80); k=np.argmin(abs(t-a)); x,y=(i%10)*250,(i//10)*110
    for m,o in enumerate((-5,8,)):
        sh.paste(Image.fromarray(am[np.clip(k+o,0,len(am)-1)]).resize((120,66)),(x+m*124,y+22))
    d.text((x+2,y+4),f'{i} {c} {a}',fill=255)
sh.save(W+'/v/amm.png')
