import numpy as np,soundfile as sf
x,sr=sf.read('music.wav'); m=x.mean(1); bt=np.load('beats.npy')
# --- exact attack of each beat (1 ms envelope, broadband + highs)
F=np.fft.rfft(m); f=np.fft.rfftfreq(len(m),1/sr)
def env(a,b):
    G=F.copy(); G[(f<a)|(f>b)]=0; y=np.fft.irfft(G,len(m)); w=int(.005*sr); return np.sqrt(np.convolve(y*y,np.ones(w)/w,'same'))[::48]
E=[env(40,180),env(300,3000),env(4000,14000)]; fl=np.zeros(len(E[0]))
for e in E: l=np.log(e+e.max()*.01); d=np.maximum(0,l[6:]-l[:-6]); d=np.pad(d,(3,3)); fl+=np.convolve(d/d.std(),np.ones(5)/5,'same')
i=np.arange(len(bt)); sm=np.array([np.polyval(np.polyfit(i[max(0,k-8):k+9],bt[max(0,k-8):k+9],1),k) for k in i])
for it in range(3):
    r=[]
    for k in i:
        c=int(sm[k]*1000); a=max(0,c-45); w=fl[a:c+46]; q=np.exp(-.5*((np.arange(a,a+len(w))-c)/22)**2); j=(w*q).argmax(); r.append(((a+j)/1000,w[j]))
    r=np.array(r); wt=np.minimum(r[:,1],np.percentile(r[:,1],80)); sm=np.array([np.polyval(np.polyfit(i[max(0,k-6):k+7],r[max(0,k-6):k+7,0],1,w=wt[max(0,k-6):k+7]+.1),k) for k in i])
off=1000*(r[:,0]-sm); print('attack vs smooth beat ms: median %.0f, p10 %.0f p90 %.0f'%(np.median(off),*np.percentile(off,[10,90]))); print('median strength per beat pos',[round(float(np.median(r[k::4,1])),1) for k in range(4)])
np.savez('bt.npz',sm=sm,at=r[:,0],st=r[:,1])
# --- chroma per half bar: repetition lag and similarity to find phrases
C=[]
for k in range(0,len(sm)-2,2):
    y=m[int(sm[k]*sr):int(sm[k+2]*sr)]; P=np.abs(np.fft.rfft(y*np.hanning(len(y)),1<<17)); q=np.fft.rfftfreq(1<<17,1/sr); c=np.zeros(12); s=(q>80)&(q<1500); np.add.at(c,(np.round(12*np.log2(q[s]/440))%12).astype(int),P[s]**2); c=np.sqrt(c); C.append(c/np.linalg.norm(c))
C=np.array(C); C-=C.mean(0); C/=np.linalg.norm(C,axis=1)[:,None]; S=C@C.T
print('lag(bars):sim',[(l//2,round(float(np.mean(np.diag(S,l))),2)) for l in range(4,66,4)])
N=['A','A#','B','C','C#','D','D#','E','F','F#','G','G#']; C2=np.array(C)
for b in range(0,len(C)//2,8): print(b,'%.1fs'%sm[4*b],' '.join('/'.join(N[np.argmax(C[2*(b+j)+h])] for h in(0,1)) for j in range(8) if 2*(b+j)+1<len(C)))
