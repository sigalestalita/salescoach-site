"""Curvas de partida e simulações dos nós. python fios.py -> $D/sim/*.npy (quadros, pontos, 3)"""
import numpy as np, subprocess, os, sys
D=os.environ.get('D','/tmp/claude-0/desata'); os.makedirs(D+'/sim',exist_ok=True)
def reamostra(P,h):
    P=np.asarray(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    t=np.linspace(0,s[-1],int(s[-1]/h)+1); return np.c_[[np.interp(t,s,P[:,i]) for i in range(3)]].T
def suave(C,n=40):
    from numpy import roll
    C=np.asarray(C,float); P=np.vstack([2*C[0]-C[1],C,2*C[-1]-C[-2]]); out=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for u in np.linspace(0,1,n,endpoint=False): out.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    out.append(C[-1]); return np.array(out)
def simula(nome,P,R,quadros,alvos,sub=24,it=24,g=60,mu=.5,rig=.35,h=None):
    P=reamostra(P,h or R*.9); a=f'{D}/sim/{nome}.txt'
    with open(a,'w') as f:
        f.write(f'{len(P)} {R} {quadros} {sub} {it} {g} {mu} {rig}\n'); np.savetxt(f,P); f.write(f'{len(alvos)}\n')
        for x in alvos: f.write(' '.join(map(str,x))+'\n')
    subprocess.run(['/tmp/claude-0/corda',a,a[:-3]+'bin'],check=True)
    X=np.fromfile(a[:-3]+'bin',np.float32).reshape(quadros,len(P),3); np.save(f'{D}/sim/{nome}.npy',X); print(nome,X.shape,'fim x',X[-1,:,0].min(),X[-1,:,0].max(),'zmax',X[-1,:,2].max()); return X
def emaranhado(seed,n,rx,ry,L=9,passo=.055):
    """Descida em camadas: cada volta cai sobre a anterior, então é um falso nó e desata ao puxar."""
    r=np.random.default_rng(seed); a=r.uniform(0,6.28); C=[[-L,0]]; 
    for i in range(n):
        a+=r.uniform(1.7,2.7)*(1 if r.random()<.8 else -1); m=r.uniform(.45,1); C.append([rx*m*np.cos(a),ry*m*np.sin(a)])
    C.append([L,0]); C=np.array(C); P=suave(np.c_[C,np.zeros(len(C))]); P[:,2]=.3+np.linspace(0,1,len(P))*n*passo*4; return P
def torcido(p,q,escala,L=9):
    t=np.linspace(.12,2*np.pi-.12,500)*1.0; r=2+np.cos(q*t); K=np.c_[r*np.cos(p*t),r*np.sin(p*t),1.6*np.sin(q*t)]*escala
    K[:,2]+=3; return suave(np.vstack([[[-L,0,3.0]],[[-L*.6,0,3.0]],K[::12],[[L*.6,.0,3.0]],[[L,0,3.0]]]),12)
