import numpy as np,soundfile as sf
x,sr=sf.read('music.wav'); m=x.mean(1); print('dur',len(m)/sr)
N=2048;H=480; w=np.hanning(N); n=(len(m)-N)//H; S=np.empty((n,N//2+1),np.float32)
for i in range(n): S[i]=np.abs(np.fft.rfft(m[i*H:i*H+N]*w))
fr=np.fft.rfftfreq(N,1/sr); L=np.log1p(20*S/S.max()*50); D=np.maximum(0,L[1:]-L[:-1])
def b(a,c): q=(fr>=a)&(fr<c); return D[:,q].mean(1)
O={'low':b(30,160),'mid':b(200,2000),'hi':b(4000,14000)}; on=sum(v/v.std() for v in O.values()); on-=np.convolve(on,np.ones(60)/60,'same'); on=np.maximum(0,on); np.savez('on.npz',on=on,**O)
fps=100.
# tempo per window
def tempo(a,b_):
    y=on[int(a*fps):int(b_*fps)]; best=[]
    t=np.arange(len(y))/fps
    for bpm in np.arange(50,180,.1):
        c=0
        for h in (1,2,4): c+=abs(np.dot(y,np.exp(-2j*np.pi*bpm/60*h*t)))*(1,.7,.4)[(1,2,4).index(h)]
        best.append((c/y.sum(),bpm))
    best.sort(reverse=True); r=[]
    for c,bp in best:
        if all(abs(bp-q)>3 for _,q in r): r.append((round(float(c),3),round(float(bp),1)))
        if len(r)==5: break
    return r
for a in range(0,int(len(m)/sr)-40,30): print(a,tempo(a,a+40))
R=np.array([np.sqrt((m[int(i*sr):int((i+4)*sr)]**2).mean()) for i in range(0,int(len(m)/sr)-3,4)]); print('rms dB/4s',np.round(20*np.log10(R+1e-9)).astype(int).tolist())
