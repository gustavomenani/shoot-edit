import numpy as np,soundfile as sf,json,sys
W=sys.argv[1]; K=json.load(open(W+'/kills.json'))
for n,ks in K.items():
    t=np.loadtxt(f'{W}/x/{n}.pts'); am=np.fromfile(f'{W}/x/{n}.am',np.uint8).reshape(-1,44,80).astype(float)
    # digits are bright: binary bright mask change
    b=(am>150).astype(float); d=np.abs(np.diff(b,axis=0)).mean((1,2)); d=np.concatenate([[0],d])
    x,sr=sf.read(f'{W}/x/{n}.wav'); m=x.mean(1); h=240; e=np.sqrt((m[:len(m)//h*h].reshape(-1,h)**2).mean(1)); L=20*np.log10(e+1e-5); rise=np.concatenate([[0]*3,L[3:]-L[:-3]])
    print(n,'audio rms dB %.1f max %.1f'%(20*np.log10(np.sqrt((m**2).mean())+1e-9),L.max()))
    for k in ks:
        w=(t>k-.75)&(t<k+.1); idx=np.where(w)[0]; top=idx[np.argsort(-d[idx])[:3]]
        a=[(i*h/sr) for i in range(int((k-.75)*sr/h),int((k+.1)*sr/h)) if i<len(L)]
        ia=[int(q*sr/h+.5) for q in a]; pk=sorted(ia,key=lambda i:-L[i])[:1]; rs=sorted(ia,key=lambda i:-(rise[i]+ (L[i]+20)*.5))[:3]
        print('  k%.3f ammo '%k,' '.join('%+.3f(%.2f)'%(t[i]-k,d[i]) for i in top),'| aud ',' '.join('%+.3f(%.0f,%.0f)'%(i*h/sr-k,rise[i],L[i]) for i in rs),'| pk %+.3f %.0f'%(pk[0]*h/sr-k,L[pk[0]]))
