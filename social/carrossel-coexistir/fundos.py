"""Os dois mundos do carrossel, com a corda do filme "Desata": emaranhado no escuro e corda solta no claro."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../video-desata'))
import filme as F, cena as c, numpy as np
from fios import *
aqui=os.path.dirname(os.path.abspath(__file__)); esc=int(sys.argv[2]); am=int(sys.argv[3]); R=.24
def cena(fios,escuro,arq):
    c.limpa(); m=c.mat_corda()
    for P in fios: o,h=c.corda_malha(P,R); o.data.materials.append(m); h.data.materials.append(m)
    c.papel(None,escuro); c.luz(escuro); c.camera((0,-5.5,31.5),(0,-.02,0),70); c.render(arq,esc,am,1080,1440)
if sys.argv[1]=='no':
    a=f'{F.D}/sim/pilha.npy'
    if not os.path.exists(a):
        r=np.random.default_rng(8); C=[]; ang=0.
        for i in range(120):
            ang+=r.uniform(1.3,2.9)*(1 if r.random()<.72 else -1); k=r.uniform(.25,1); C.append([6.3*k*np.cos(ang)+r.normal(0,.6),8.3*k*np.sin(ang)+r.normal(0,.6)])
        P=suave(np.c_[C,np.zeros(len(C))]); P[:,2]=.4+np.linspace(0,1,len(P))*34; X=simula('pilha',P,R,64,[],g=70,mu=1.4,sub=16,it=16)
    X=np.load(a); cena([X[-1].astype(float)],True,aqui+'/midia/no.png')
else:
    y=np.linspace(-10,10,400); fs=[]
    for i in range(3): x=2.75+i*.95+1.0*np.sin(y*.33+3.5); fs.append(np.c_[x,y,np.full(400,R)])
    cena(fs,False,aqui+'/midia/solto.png')
