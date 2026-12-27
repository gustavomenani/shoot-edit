import numpy as np,soundfile as sf
m,sr=sf.read('music.wav'); print('music s',len(m)/sr); z=np.load('bt.npz'); print({k:z[k].shape for k in z.files}); B,ST=z['sm'],z['st']
N=4096;h=1024; w=np.hanning(N); m=m[:int(112*sr)]; mid=m.mean(1); sid=(m[:,0]-m[:,1])/2; n=(len(m)-N)//h; f=np.fft.rfftfreq(N,1/sr)
sp=lambda x:np.array([abs(np.fft.rfft(x[i*h:i*h+N]*w)) for i in range(n)])
M=sp(mid);S=sp(sid); C=np.maximum(0,M-S)[:,(f>250)&(f<3500)]
sw=np.lib.stride_tricks.sliding_window_view
H=np.median(sw(np.pad(C,((6,6),(0,0)),'edge'),13,axis=0),-1); P=np.median(sw(np.pad(C,((0,0),(12,12)),'edge'),25,axis=1),-1); har=H**2/(H**2+P**2+1e-9)*C
t=(np.arange(n)*h+N/2)/sr; voc=(har**2).sum(1); lo=(M[:,f<150]**2).sum(1); tot=(M**2).sum(1); db=lambda x:10*np.log10(x+1e-9); nb=min(len(B)-1,196)
print('drum by mod4',[round(float(np.median(ST[k:nb:4])),1) for k in range(4)],'low by mod4',[round(float(np.median([db(lo[(t>=B[i]-.03)&(t<B[i]+.12)].mean()) for i in range(k+4,nb,4)])),1) for k in range(4)])
q=lambda a,i:db(a[(t>=B[i])&(t<B[i+1])].mean()); V=[q(voc,i) for i in range(nb)]; T=[q(tot,i) for i in range(nb)]; v0=np.median(V)
for i in range(0,nb-3,4): print(i,'%.2f'%B[i],'voc',' '.join('%+5.1f'%(x-v0) for x in V[i:i+4]),'| tot %.1f'%np.mean(T[i:i+4]),'| drum',' '.join('%4.0f'%x for x in ST[i:i+4]))
