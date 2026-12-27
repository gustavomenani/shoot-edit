import subprocess,glob,numpy as np
from concurrent.futures import ThreadPoolExecutor
B='C:/Users/USUARIO/Documents/LosslessCut-win-x64/resources/ffmpeg'; W,H=320,180
def rd(a):
    p=subprocess.run([B,'-v','error',*a,'-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True); return np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W,3),p.stderr.decode()[-300:]
fs=sorted(glob.glob('c8/*.mp4'))
with ThreadPoolExecutor(5) as p: old=p.submit(rd,['-i','out3.mp4']); R=list(p.map(lambda f:rd(['-threads','3','-i',f]),fs)); O,e=old.result()
N=np.concatenate([r[0] for r in R]); print('frames',len(N),len(O),'errors',[r[1] for r in R if r[1]],e)
Y=np.array([.2126,.7152,.0722],np.float32); g=lambda x:(x.astype(np.float32)@Y); cc=[];d=[];st=[];pv=None
for i in range(len(N)):
    a,b=g(N[i]),g(O[i]); cc.append(np.corrcoef(a.ravel(),b.ravel())[0,1] if a.std()>2 and b.std()>2 else 1); d.append(9 if pv is None else np.abs(a-pv).mean()); pv=a
    m=N[i].max(2).astype(float); mo=O[i].max(2); st.append((a.mean(),(m>235).mean()*100,(mo>235).mean()*100,b.mean()))
cc=np.array(cc);d=np.array(d);st=np.array(st); print('same picture as v6: min corr',cc.min().round(3),'at',cc.argsort()[:6],'median',np.median(cc).round(4))
print('still frames before the end:',np.where(d[:4550]<.02)[0][:10],'black:',np.where(st[:,0]<3)[0][[0,-1]],(st[:,0]<3).sum())
print('mean/clip new, clip v6, mean v6',st[:4500].mean(0).round(2),'worst clip new/old',st[:,1].max().round(2),st[:,2].max().round(2))
