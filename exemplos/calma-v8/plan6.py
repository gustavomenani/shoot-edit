import numpy as np,json
E='../edit/'; z=np.load('bt.npz'); SM,AT,ST=z['sm'],z['at'],z['st']; SH=json.load(open(E+'shots.json')); AM=json.load(open(E+'ammo.json')); F=60
B=np.where((ST>7)&(abs(AT-SM)<.03),AT,SM)
for t in (26.659,51.540): i=int(np.argmin(abs(B-t))); B[i]=AT[i]
B[61]=32.456; B[25]=13.478; B[49]=26.164; B[65]=34.629; B[81]=43.116; B[129]=68.481
fr=lambda b:int(round(B[b]*F)); nst=np.clip(ST/np.median(ST),0,2); X=6
PL=[('d5',[3,5,7,9,11]),('j6',[13,15,17,19,20,21]),('c5',[23,27,29,31,33]),('k6',[35,37,39,43,44,45]),('e5',[47,51,52,53,55]),('g5',[57,59,61,63,67]),('b5',[69,71,75,76,77]),('a5',[79,83,85,87,89]),('i6',[91,92,93,95,99,101]),('f5',[103,105,107,108,109]),('h5',[113,115,117,119,121]),('l7',[123,124,125,127,128,131,135])]
BREATH={'f5'}; END=144; ORDER=[p[0] for p in PL]
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
PTS={c:np.loadtxt(E+f'x/{c}.pts') for c in ORDER}
back=lambda S,v:S-np.cumsum(v[::-1])[::-1]/F
fwd=lambda S,v:S+(np.cumsum(v)-v)/F
segs=[];K=[];cuts=[];push=[]
def add(c,f0,f1,st,v,kind): segs.append(dict(clip=c,f0=f0,f1=f1,st=st,v=v,kind=kind))
for p,(c,bk) in enumerate(PL):
    S=np.array([PTS[c][np.argmin(abs(PTS[c]-s))] for s in SH[c]])+1/F; n=len(S); assert n==len(bk),c
    k0=[fr(x) for x in bk]; brk=c in BREATH
    s0=0 if p==0 else fr(bk[0]-1)-(X if ORDER[p-1] in BREATH else 0); m=k0[0]-s0; v=np.ones(m); room=S[0]-PTS[c][0]-.03
    if m/F>room: v*=room*F/m; print(c,'entry slowed',round(v[0],2))
    add(c,s0,k0[0],back(S[0],v),v,'entry'); L=[]
    for k in range(n):
        K.append(dict(clip=c,p=p,k=k,n=n,beat=bk[k],slot=bk[k],f=k0[k],t=float(B[bk[k]]),src=float(S[k]),zeus=(c=='f5' and k==4),last=k==n-1,drum=float(nst[bk[k]]),burst=bool((k and bk[k]-bk[k-1]==1) or (k<n-1 and bk[k+1]-bk[k]==1))))
        if k==n-1: break
        m=k0[k+1]-k0[k]; G=(S[k+1]-S[k])*F; I=bk[k+1]-bk[k]; q=np.arange(m)+.5
        if I==4 and G/F<=1.85:              # voice swells: one take, slow right after the kill, real time into the next one
            lo=.36; best=None
            for x in np.arange(12,m-14,.25):
                w=sm((q-3)/12)*sm((x+12-q)/22); e=abs((1-(1-lo)*w).sum()-G)
                if best is None or e<best[0]: best=(e,w)
            v=1-(1-lo)*best[1]; v*=G/v.sum(); add(c,k0[k],k0[k+1],fwd(S[k],v),v,'flow'); push.append((k0[k],k0[k+1],1)); L.append('HOLDTAKE'); continue
        if I==2 and G/F<=1.62:
            w=sm(q/10)*sm((m-q)/10); v=1+(G-m)/w.sum()*w; add(c,k0[k],k0[k+1],fwd(S[k],v),v,'flow'); L.append('take %.2f'%v.max()); continue
        fc=k0[k]+int(round(.42*m)) if I==1 else fr(bk[k]+I-1); q=np.arange(fc-k0[k])+.5
        if I==1: v=np.ones(len(q))
        elif I==4: v=1-.70*sm((q-4)/16); push.append((k0[k],fc,0))
        else: v=1-.42*sm((q-5)/12)
        add(c,k0[k],fc,fwd(S[k],v),v,'tail')
        v=np.ones(k0[k+1]-fc); add(c,fc,k0[k+1],back(S[k+1],v),v,'head'); cuts.append((fc,'hard',bk[k]+I-1)); L.append({1:'B',4:'HOLD'}.get(I,'cut'))
    if p==11: end=fr(END); m=end-k0[-1]; q=np.arange(m)+.5; T=1.005*F; lo=min((l for l in np.arange(.10,.6,.002)),key=lambda l:abs((1-(1-l)*sm((q-4)/22)).sum()-T)); print('final speed',lo,'len',m/60)
    else: nb=PL[p+1][1][0]; end=fr(nb-1)+(X if brk else 0); m=end-k0[-1]; q=np.arange(m)+.5; lo=.34 if brk else .52
    v=1-(1-lo)*sm((q-5)/14 if p<11 else (q-4)/22); st=fwd(S[-1],v); add(c,k0[-1],end,st,v,'exit'); assert st[-1]<PTS[c][-1],(c,st[-1],PTS[c][-1])
    if p<11: cuts.append((fr(nb-1),'fade' if brk else 'round',nb-1))
    print(c,'%.1fs'%(k0[0]/60),L,'exit src %.2f'%(st[-1]-S[-1]))
NV=segs[-1]['f1']; NF=NV+80; ex=[]
real={('d5',74.49),('c5',.98),('c5',6.28),('e5',61.32),('k6',17.39),('g5',10.84),('a5',4.2),('b5',4.72)}
for a,b in zip(segs,segs[1:]): assert b['f0']==a['f1'] or b['f0']==a['f1']-2*X,(a['clip'],a['f1'],b['f0'])
for s in segs:
    assert len(s['st'])==s['f1']-s['f0'] and s['st'][0]>=PTS[s['clip']][0]-.01
    for a in AM[s['clip']]:
        if s['st'][0]<=a<=s['st'][-1] and all(abs(a-x)>.13 for x in SH[s['clip']]): ex.append((int(s['f0']+np.argmin(abs(s['st']-a))),s['clip'],a,(s['clip'],a) in real))
old={(e[1],e[2]) for d in ('v2','v4') for e in json.load(open(f'../{d}/plan.json'))['ex']}
g=np.diff([k['f'] for k in K])/60
print('video',NV,'total',round(NF/60,1),'s kills',len(K),'cuts',len(cuts),'gap max %.2f min %.2f'%(g.max(),g.min()),'max speed %.2f'%max(max(s['v']) for s in segs)); print('extra',[e for e in ex if e[3]],'UNREVIEWED',[e for e in ex if (e[1],e[2]) not in old])
print('weak drums',[(k['clip'],k['k']+1,k['beat'],round(k['drum'],1)) for k in K if k['drum']<.75],'beat step',[(k['beat'],round(k['t']-SM[k['beat']],3)) for k in K if abs(k['t']-SM[k['beat']])>.03])
json.dump(dict(NV=NV,NF=NF,K=K,cuts=cuts,push=push,ex=ex,X=X,BAR=[],segs=[dict(clip=s['clip'],f0=s['f0'],f1=s['f1'],kind=s['kind'],st=[round(float(q),5) for q in s['st']],v=[round(float(q),4) for q in s['v']]) for s in segs]),open('plan.json','w'))
