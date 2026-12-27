import json,numpy as np,av,os,sys,subprocess,time
from concurrent.futures import ProcessPoolExecutor
SRC='C:/Users/USUARIO/Documents/CS2 EDIT/'; EXE='../rife_dl/rife-ncnn-vulkan-20221029-windows/'
def ext(a):
    path,t0,jobs=a; c=av.open(path); s=c.streams.video[0]; s.thread_type='AUTO'; n=0
    for ts,base in jobs:
        c.seek(int(max(0,ts[0]-.05)/s.time_base),stream=s); w=set(range(len(ts)))
        for f in c.decode(s):
            j=int(np.argmin(abs(ts-f.time)))
            if abs(ts[j]-f.time)<.002 and j in w: f.to_image().save(f'rin{base[0]}/{base[1]+j+1:08d}.png',compress_level=1); w.discard(j); n+=1
            if f.time>ts[-1]+.02 or not w: break
        assert not w,(path,ts[0],w)
    return n
if __name__=='__main__':
    pl=json.load(open('plan.json')); C=json.load(open('../edit/clips.json')); RM={}; J={}; N={4:0,8:0}; [os.makedirs(f'{d}{x}',exist_ok=True) for d in('rin','rout') for x in N]
    for q,s in enumerate(pl['segs']):
        v=np.array(s['v']); st=np.array(s['st']); w=np.where(v<.985)[0]
        if not len(w): continue
        t=np.loadtxt(f"../edit/x/{s['clip']}.pts"); i=max(0,np.searchsorted(t,st[w[0]])-1); k=min(len(t)-1,np.searchsorted(t,st[w[-1]])+1); x=8 if v.min()<.5 else 4; RM[int(q)]=dict(x=x,base=int(N[x]),i0=int(i),i1=int(k)); J.setdefault(s['clip'],[]).append((t[i:k+1],(x,N[x]))); N[x]+=int(k-i+1)
    json.dump(dict(n=N,m=RM),open('rm.json','w')); T=time.time(); print(N,flush=True)
    with ProcessPoolExecutor(5) as p: print('source frames',sum(p.map(ext,[(SRC+C[c],0,j) for c,j in J.items()])),round(time.time()-T),'s',flush=True)
    for x in N:
        r=subprocess.run([EXE+'rife-ncnn-vulkan.exe','-i',f'rin{x}','-o',f'rout{x}','-m','rife-v4.6','-n',str(x*N[x]),'-j','2:1:3'],creationflags=0x4000,capture_output=True,text=True); print('rife',x,r.returncode,len(os.listdir(f'rout{x}')),x*N[x],round(time.time()-T),'s',flush=True)
    print('DONE')
