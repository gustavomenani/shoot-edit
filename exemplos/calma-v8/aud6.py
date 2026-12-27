import numpy as np,soundfile as sf,json,glob
SR=48000; pl=json.load(open('plan.json')); N=int(round(pl['NF']/60*SR)); R=glob.glob('C:/Users/USUARIO/Documents/sounds-2026*/sounds/weapons')[0]
m,_=sf.read('music.wav'); mus=m[:N].copy(); print('music peak',abs(mus).max(),'rms dB',10*np.log10((mus**2).mean()))
def load(f,L,fade,lp):
    x,sr=sf.read(R+'/'+f,always_2d=True); x=np.repeat(x,2,1) if x.shape[1]==1 else x[:,:2]; n=int(len(x)*SR/sr); Xf=np.fft.rfft(x,axis=0); K=n//2+1; Y=np.zeros((K,2),complex); k=min(K,len(Xf)); Y[:k]=Xf[:k]; fr=np.arange(K)*SR/n
    Y*=((fr/70)**2/(1+(fr/70)**2)/np.sqrt(1+(fr/lp)**4))[:,None]; y=np.fft.irfft(Y,n,axis=0); y/=abs(y).max(); on=np.argmax(abs(y).max(1)>.1); y=y[max(0,on-48):][:int(L*SR)].copy(); f=int(fade*SR); y[-f:]*=np.linspace(1,0,f)[:,None]**1.5; return y
g1=load('ssg08/ssg08_01.wav',1.1,.7,5500); zs=load('taser/taser_shoot.wav',.9,.5,7000); fx=np.zeros((N,2))
# small soft room so the shot sits inside the song
def room(y,seed):
    rg=np.random.default_rng(seed); L=int(.55*SR); ir=rg.standard_normal((L,2))*np.exp(-np.arange(L)/(.13*SR))[:,None]; ir[:int(.012*SR)]=0; F=np.fft.rfft(ir,axis=0); fr=np.fft.rfftfreq(L,1/SR); F*=((fr/250)**2/(1+(fr/250)**2)/(1+(fr/3000)**2))[:,None]; ir=np.fft.irfft(F,L,axis=0); n=len(y)+L; w=np.fft.irfft(np.fft.rfft(y,n,axis=0)*np.fft.rfft(ir,n,axis=0),n,axis=0); w*=.16*abs(y).max()/abs(w).max(); w[:len(y)]+=y; return w
g1=room(g1,1); zs=room(zs,2)
def put(y,t,g): i=int(round(t*SR)); e=min(N,i+len(y)); fx[i:e]+=y[:e-i]*g
for k in pl['K']: put(zs if k['zeus'] else g1,k['t'],.30 if k['zeus'] else .255 if k['burst'] else .29)
c=0
for f,cn,t,ok in pl['ex']:
    if ok: put(g1,f/60,.09); c+=1
gm=10**(1.2/20); mus*=gm; fo=int(4.2*SR); mus[-fo:]*=(np.cos(np.linspace(0,np.pi,fo))*.5+.5)[:,None]; mix=mus+fx
C=10**(-1.5/20); pk=abs(mix).max(1); g=np.minimum(1,C/np.maximum(pk,1e-9)); w=int(.004*SR)
from numpy.lib.stride_tricks import sliding_window_view as sw
gm_=sw(np.pad(g,(w,w),constant_values=1),2*w+1).min(1); gs=np.convolve(np.pad(gm_,(w,w),mode='edge'),np.ones(2*w+1)/(2*w+1),'valid'); out=mix*gs[:,None]
S=[10*np.log10((fx[int(k['t']*SR):int(k['t']*SR)+4800]**2).mean()/(mus[int(k['t']*SR):int(k['t']*SR)+4800]**2).mean()) for k in pl['K']]
print('missed',c,'gun-music dB med %.1f min %.1f max %.1f'%(np.median(S),min(S),max(S)),'limit max dB %.1f, >1dB %.2f%%'%(-20*np.log10(gs.min()),100*(gs<.89).mean())); sf.write('mix.wav',out,SR,subtype='PCM_24')
