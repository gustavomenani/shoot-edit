import numpy as np,sys,glob,os
W=sys.argv[1]
for p in sorted(glob.glob(W+'/x/*.pts')):
    n=os.path.basename(p)[:-4]; t=np.loadtxt(p); 
    k=np.fromfile(f'{W}/x/{n}.kf',np.uint8).reshape(-1,440,8,3).astype(int); N=min(len(t),len(k)); 
    sm=os.path.getsize(f'{W}/x/{n}.sm')//5184
    r,g,b=k[:N,...,0],k[:N,...,1],k[:N,...,2]
    red=((r>g+60)&(r>b+60)&(r>95)).any(2)           # (N,440)
    # segment count of length>=20
    cnt=np.zeros(N,int)
    for i in range(N):
        d=np.diff(np.concatenate([[0],red[i].astype(int),[0]])); s=np.where(d==1)[0]; e=np.where(d==-1)[0]
        cnt[i]=((e-s)>=22).sum()
    # stable change events
    ev=[];cur=cnt[0]
    for i in range(1,N-4):
        if cnt[i]!=cur and (cnt[i:i+4]==cnt[i]).all(): ev.append((round(float(t[i]),3),int(cnt[i]))); cur=cnt[i]
    dt=np.diff(t[:N])
    print(n,open(f'{W}/x/{n}.st').read().strip(),'pts',len(t),'fr',len(k),sm,'dt max %.3f med %.4f n>20ms %d'%(dt.max(),np.median(dt),(dt>.02).sum())); print('   ',cnt[0],ev)
