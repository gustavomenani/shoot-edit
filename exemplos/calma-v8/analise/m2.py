import numpy as np
z=np.load('on.npz'); on=z['on']; fps=100.
# dynamic-programming beat tracking around 113.4 bpm (allows small live drift)
P=60/113.4*fps; w=np.exp(-.5*(np.arange(-3,4)/1.2)**2); o=np.convolve(on,w,'same'); o/=o.std(); n=len(o); C=o.copy(); B=-np.ones(n,int); lo,hi=int(P*.9),int(P*1.1)+1
for i in range(hi,n):
    r=np.arange(i-hi,i-lo+1); s=C[r]-140*np.log((i-r)/P)**2; j=s.argmax()
    if s[j]>0: C[i]=o[i]+s[j]; B[i]=r[j]
i=n-200+C[n-200:].argmax(); bt=[]
while i>=0: bt.append(i); i=B[i]
bt=np.array(bt[::-1])/fps; d=np.diff(bt); print(len(bt),'beats first',bt[:4],'last',bt[-3:])
for a in range(0,len(bt)-32,32): p=np.polyfit(np.arange(32),bt[a:a+32],1); print('beat',a,'t %.2f bpm %.2f resid ms %.0f'%(bt[a],60/p[0],1000*np.abs(bt[a:a+32]-np.polyval(p,np.arange(32))).max()))
np.save('beats.npy',bt)
# strength of position within bar (4 beats) and sub-beat
for nm in('low','mid','hi'):
    v=np.convolve(z[nm],w,'same'); e=np.array([v[max(0,int(t*fps)-3):int(t*fps)+5].max() for t in bt]); print(nm,[round(float(e[k::4].mean()/e.mean()),2) for k in range(4)],'8:',[round(float(e[k::8].mean()/e.mean()),2) for k in range(8)])
    h=[]
    for f in np.arange(0,1,1/12): h.append(np.mean([v[int((bt[i]+f*d[i])*fps)] for i in range(4,len(d)-4)]))
    print('  sub',np.round(np.array(h)/max(h),2))
