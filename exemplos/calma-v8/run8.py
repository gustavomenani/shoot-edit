import subprocess,sys,os,json,time
from concurrent.futures import ThreadPoolExecutor
import ren8 as R
N=R.NF; S=180; J=[(a,min(N,a+S)) for a in range(0,N,S)]; late=[]
J.sort(key=lambda j:any(g['f0']<j[1] and g['f1']>j[0] for g in late)); T=time.time()
def f(j):
    o=f'c8/{j[0]:05d}.mp4'
    if os.path.exists(o+'.ok'): return
    r=subprocess.run([sys.executable,'ren8.py','chunk',str(j[0]),str(j[1]),o],creationflags=0x4000,capture_output=True,text=True)
    n=subprocess.run([R.FF.replace('ffmpeg','ffprobe'),'-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',o],capture_output=True,text=True).stdout.strip().strip(',')
    ok=r.returncode==0 and n==str(j[1]-j[0]); print(o,n,ok,round(time.time()-T),r.stderr[-200:],flush=True)
    if ok: open(o+'.ok','w').close()
with ThreadPoolExecutor(5) as p: list(p.map(f,J))
L=sorted(x for x in os.listdir('c8') if x.endswith('.mp4')); assert all(os.path.exists(f'c8/{x}.ok') for x in L) and len(L)==len(J)
open('list8.txt','w').write(''.join(f"file 'c8/{x}'\n" for x in L))
print(subprocess.run([R.FF,'-v','error','-y','-f','concat','-safe','0','-i','list8.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','384k','-aac_tns','0','-aac_pns','0','-movflags','+faststart','out8.mp4'],capture_output=True,text=True)); print('assembled',os.path.getsize('out8.mp4'))
