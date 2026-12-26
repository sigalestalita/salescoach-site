"""Filme "Desata" (28 s, 24 q/s). Uso: python filme.py sim | python filme.py render ESC AMOSTRAS PASSO [parte total]"""
import sys, os, numpy as np, time
from fios import *
D=os.environ.get('D','/tmp/claude-0/desata'); FIM=672
py=lambda px:(960-px)/120; px_=lambda x:(x-540)/120
def ease(u,p=3): u=np.clip(u,0,1); return 1-(1-u)**p
def io(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def sims():
    P=torcido(2,5,.62); simula('no',P,.2,96,[(0,*P[0],*P[-1]),(84,-19.5,0,.5,19.5,0,.5)],g=20)
    P=emaranhado(11,13,2.3,2.9); r=np.random.default_rng(5); P[:,2]=2+1.3*np.sin(np.linspace(0,31,len(P)))+np.linspace(0,.6,len(P)); P=P[:,[1,0,2]]
    simula('b1',P,.2,90,[(0,*P[0],*P[-1]),(20,*P[0],*P[-1]),(90,-21,-.9,.4,1.5,21,.4)],g=40,mu=.8)
    P=torcido(3,7,.62); simula('b2',P,.2,90,[(0,*P[0],*P[-1]),(10,*P[0],*P[-1]),(90,-21,1.2,.5,21,-1.2,.5)],g=20)
    t=np.linspace(0,1,900); a=t*2*np.pi*13; r=1.45+.8*np.sin(t*23); P=np.c_[r*np.cos(a)*1.25,r*np.sin(a),1.+t*46]; simula('b3',P,.2,110,[],g=55,mu=1.2)
    nuvem()
def nuvem(sd=32,n=18,arq='c'):
    P=emaranhado(sd,n,3.7,3.3,L=8); P[:,1]+=1.35*np.clip(np.minimum(np.arange(len(P)),len(P)-1-np.arange(len(P)))/40,0,1); f=(np.sum(np.linalg.norm(np.diff(P,axis=0),axis=1)))/2; y=-1.55
    return simula(arq,P,.2,170,[(0,*P[0],*P[-1]),(20,*P[0],*P[-1]),(40,-13,y,.2,13,y,.2),(130,-f*1.012,y,.2,f*1.012,y,.2),(170,-f*1.012,y,.2,f*1.012,y,.2)],g=60,mu=.2,sub=40,it=30)
def arred(C,r):
    """Polilinha com cantos arredondados, em passo fino."""
    C=[np.array(c,float) for c in C]; o=[C[0]]
    for i in range(1,len(C)-1):
        a,b=C[i-1]-C[i],C[i+1]-C[i]; la,lb=np.linalg.norm(a),np.linalg.norm(b); k=min(r,la*.49,lb*.49); p,q=C[i]+a/la*k,C[i]+b/lb*k
        for u in np.linspace(0,1,14): o.append((1-u)**2*p+2*u*(1-u)*C[i]+u*u*q)
    o.append(C[-1]); return reamostra(np.array([[*x[:2],x[2] if len(x)>2 else 0] for x in o]),.05)
def corre(P,b):
    """Trecho do caminho já percorrido pela ponta do fio (b = distância)."""
    n=int(b/.05); return P[:max(2,min(n,len(P)))]
def arco(cx,cy,rx,ry,a0,a1,n=60): t=np.radians(np.linspace(a0,a1,n)); return [(cx+rx*np.cos(x),cy+ry*np.sin(x)) for x in t]
Y=2.55
CAM=lambda k=1.,dx=0:dict(pos=(dx,-5.5*k,31.5*k),alvo=(0,-.02,0),lente=70)
def comp(P): return len(P)*.05
LOGO=[[(8,139),(8,12),(175,139),(175,12)],[(200,139),(200,12),(366,12)],[(200,139),(366,139)],[(200,75),(366,75)],[(390,12),(558,139)],[(558,12),(390,139)],[(580,139),(685,12),(792,139)],[(618,95),(755,95)]]
_c={}
def S(n):
    if n not in _c: _c[n]=np.load(f'{D}/sim/{n}.npy').astype(float)
    return _c[n]
def pega(X,q): q=np.clip(q,0,len(X)-1); i=int(q); u=q-i; return X[i]*(1-u)+X[min(i+1,len(X)-1)]*u
def snap():
    X=S('c'); d=[np.max(np.abs(x[np.abs(x[:,0])<5][:,1]+1.55)) for x in X]; return next(i for i in range(len(d)) if max(d[i:])<.36)
def desloca(P,dy,dx=0): P=P.copy(); P[:,1]+=dy; P[:,0]+=dx; return P
def plano(f):
    """-> escuro, texto, [(pontos, R, s0)], câmera"""
    if f<240: f=f//2*2   # a parte do nó anda aos trancos (12 q/s); a solução flui a 24
    if f<36:
        u=f/36; P=pega(S('no'),50+u*14); k=np.array([(lambda Q:[Q[np.argsort(-Q[:,2])[:40],0].mean(),Q[np.argsort(-Q[:,2])[:40],1].mean()])(S('no')[j]) for j in range(50,66)]); k=np.array([np.polyval(np.polyfit(range(16),k[:,i],1),u*14) for i in (0,1)]); ce=np.array([k[0],k[1]-.25,.4])
        return True,None,[(P,.2,0)],dict(pos=(ce[0]+2.2-u*.9,ce[1]-5.9+u*.7,4.2),alvo=tuple(ce),lente=62,foco=(ce[0],ce[1]-.2,.7),f=2.)
    if f<96:
        u=(f-36)/60; P=pega(S('no'),42+ease(u,2)*30); return True,'abre',[(desloca(P,2.1),.2,0)],CAM()
    if f<144: u=(f-96)/48; return True,'b1',[(desloca(pega(S('b1'),53+u*30),2.7),.2,0)],CAM()
    if f<192: u=(f-144)/48; return True,'b2',[(desloca(pega(S('b2'),26+u*44),Y),.2,0)],CAM()
    if f<240: u=(f-192)/48; return True,'b3',[(desloca(pega(S('b3'),12+u*62),Y),.2,0)],CAM()
    if f<336:
        k=snap(); q=k-92+92*((f-240)/46)**1.25 if f<286 else k+f-286; cl=f>=286; return (not cl),('c2' if f>=298 else 'c1b' if cl else 'c1'),[(pega(S('c'),q),.2,0)],CAM()
    if f<384:
        t=f-336; b=py(1010); T=Y+2.35; P=arred([(-7,b),(-2.1,b),(-1.05,b+1.15),(2.9,b+1.15),(2.9,T),(-2.9,T),(-2.9,b+1.15),(-2.25,b+1.15),(-1.95,b),(7,b)],.6); P[:,2]+=np.where(np.arange(len(P))>len(P)*.6,.36*np.exp(-((P[:,0]+1.75)/.55)**2)*(P[:,1]<b+.75),0); L=[(corre(P,comp(P)*ease(t/26,2.2)),.17,None)]
        V=arred([(-1.25,Y+.65),(-.35,Y-.25),(1.45,Y+1.55)],.12); 
        if t>=22: L.append((corre(V,comp(V)*ease((t-22)/7,2)),.17,None))
        return False,'d1',L,CAM()
    if f<432:
        t=f-384; e=ease(t/24,2.2); A=arred([(-7,Y),(-3.5,Y)]+arco(0,Y-1.3,3.35,3.35,157,23,40)+[(3.5,Y),(7,Y)],.3); B_=arred([(-7,Y-.36),(-3.45,Y-.36)]+arco(0,Y+.94,3.35,3.35,203,337,40)+[(3.45,Y-.36),(7,Y-.36)],.3)
        L=[(corre(A,comp(A)*e),.17,None),(corre(B_,comp(B_)*ease((t-3)/24,2.2)),.17,None)] if t>3 else [(corre(A,comp(A)*max(e,.02)),.17,None)]
        n=200; a=np.linspace(0,2*np.pi*2.6,n); r=1.06-.36*a/(2*np.pi); E=reamostra(np.c_[r*np.cos(a+1.9),Y-.18+r*np.sin(a+1.9),0*a],.05)
        if t>=14: L.append((corre(E,comp(E)*ease((t-14)/16,2)),.17,None))
        return False,'d2',L,CAM()
    if f<480:
        t=f-432; P=arred([(-7,py(985)),(-3.3,py(985)),(-1.5,py(700)),(-.1,py(840)),(1.5,py(520)),(2.4,py(610)),(5.2,py(180)),(8,py(-250))],.34); return False,'d3',[(corre(P,comp(P)*ease(t/28,2.2)),.17,None)],CAM()
    if f<552:
        t=f-480; x0,yy=TIL; a=np.linspace(0,1,60); q=ease(t/9,3) ; T=np.c_[x0+(a-.5)*1.12, yy+.15*np.sin(a*2*np.pi)*1.0+(a-.5)*.06, 0*a+(1-q)*5]; T[:,0]+=(1-q)*1.5
        return False,('e3' if t>=30 else 'e2' if t>=16 else 'e1'),[(T,.105,0)],CAM()
    t=f-552; esc=880/800/120; L=[]
    for i,C in enumerate(LOGO):
        W=[(px_(540-880/2)+x*esc, py(800)-y*esc+ (75*esc)) for x,y in C]; d=np.subtract(W[0],W[1]); d=d/np.linalg.norm(d); W=[tuple(np.array(W[0])+d*22)]+W; P=arred(W,.035); tot=comp(P); fim=ease((t-i*3.2)/20,3)
        if t<=i*3.2: continue
        g=comp(arred(W[1:],.035)); b=tot*fim+.0; a=max(0,b-g-40*(1-fim)); T=P[int(a/.05):max(int(a/.05)+3,int(round(b/.05)))].copy()
        if i==5: m=np.exp(-((T[:,0]-(px_(100)+474*esc))/.30)**2); T[:,2]+=m*.155
        L.append((T,.075,a))
    if not L: L=[]
    return True,('f2' if t>=48 else None),L,CAM()
TIL=(1.67,2.61)
def chave(f):
    """Quadros iguais compartilham a mesma imagem (o leve avanço da câmera entra na montagem)."""
    if f<240: return f//2*2
    if f<336: return f if f<295 else 295 if f<298 else 298
    for i in (336,384,432):
        if f<i+48: return min(f,i+30)
    if f<552: t=f-480; return f if t<9 else 489 if t<16 else 496 if t<30 else 510
    return f if f<595 else 595 if f<600 else 606
def avanco(f):
    """Ampliação 2D do plano, contínua dentro de cada corte."""
    for a,b,z0,z1 in ((36,96,1,1.045),(96,144,1,1.03),(144,192,1,1.03),(192,240,1,1.03),(240,286,1,1.035),(286,336,1.0,1.02),(336,384,1,1.025),(384,432,1,1.025),(432,480,1,1.025),(480,552,1,1.03),(552,672,1.04,1.0)):
        if a<=f<b: return z0+(z1-z0)*(f-a)/(b-a) if a<552 else 1+.04*(1-(f-a)/(b-a))**2
    return 1.
def desenha(f,esc,am,arq):
    import cena as c
    esq,tx,fios,cam=plano(f); c.limpa(); m=c.mat_corda(); caixa=[]
    for P,R,s0 in fios:
        P=np.array(P,float); P[:,2]=np.maximum(P[:,2],R) if s0==0 and P[:,2].max()>0.01 and R>=.2 else P[:,2]+R
        L=np.sum(np.linalg.norm(np.diff(P,axis=0),axis=1))
        if L<.2: continue
        v=np.abs(P[:,0])<7.5; v&=np.abs(P[:,1])<11
        if s0==0 and not v.all():
            i=np.where(v)[0]
            if len(i)<4: continue
            k=np.sum(np.linalg.norm(np.diff(P[:i[0]+1],axis=0),axis=1)); 
            if v[i[0]:i[-1]+1].all(): P=P[i[0]:i[-1]+1]; s0=k
        if s0 is None: s0=-L
        caixa+=[P+[0,0,R],P-[0,0,R],np.c_[P[:,0]+(P[:,2]+R)*1.12,P[:,1]-(P[:,2]+R)*.95,0*P[:,2]]]
        o,h=c.corda_malha(P,R,s0); o.data.materials.append(m); h.data.materials.append(m)
    c.papel(f'{D}/tx/{tx}.png' if tx else None,esq); c.luz(esq); c.camera(**cam)
    if f<36: return c.render(arq,esc,am)
    from PIL import Image
    fundo=f'{D}/fundo{esc}_{tx}_{int(esq)}.png'
    if not os.path.exists(fundo):
        cs=[o for o in c.bpy.data.objects if o.name.startswith(('corda','fiapos'))]
        for o in cs: o.hide_render=True
        c.render(fundo[:-4]+f'.{os.getpid()}.png',esc,40); os.replace(fundo[:-4]+f'.{os.getpid()}.png',fundo)
        for o in cs: o.hide_render=False
    if not caixa: Image.open(fundo).save(arq); return
    Q=np.vstack(caixa); W,H=int(1080*esc/100),int(1920*esc/100); cp=np.array(cam['pos']); z=np.array(cam['alvo'])-cp; z/=np.linalg.norm(z); x=np.cross(z,[0,1,0]); x/=np.linalg.norm(x); y=np.cross(x,z); d=Q-cp; k=cam['lente']/36*H/(d@z); u=W/2+(d@x)*k; v=H/2-(d@y)*k; mg=int(.42*H/16)
    x0,x1=max(0,int(u.min())-mg),min(W,int(u.max())+mg); y0,y1=max(0,int(v.min())-mg),min(H,int(v.max())+mg)
    if x1-x0<4 or y1-y0<4: Image.open(fundo).save(arq); return
    c.render(arq,esc,am,caixa=(x0/W,x1/W,1-y1/H,1-y0/H)); n=np.asarray(Image.open(arq).convert('RGB')).astype(float); base=np.asarray(Image.open(fundo).convert('RGB')).astype(float); h,w=n.shape[:2]; y0=min(y0,H-h); x0=min(x0,W-w); e=14
    rx=np.minimum((np.arange(w)+1)/e if x0>0 else 9,(w-np.arange(w))/e if x0+w<W else 9); ry=np.minimum((np.arange(h)+1)/e if y0>0 else 9,(h-np.arange(h))/e if y0+h<H else 9); al=(np.clip(rx,0,1)*np.ones(w))[None,:,None]*(np.clip(ry,0,1)*np.ones(h))[:,None,None]
    base[y0:y0+h,x0:x0+w]=base[y0:y0+h,x0:x0+w]*(1-al)+n*al; Image.fromarray((base+.5).astype('u1')).save(arq)
if __name__=='__main__':
    if sys.argv[1]=='sim': sims(); print('estalo',snap())
    else:
        esc,am,passo=map(int,sys.argv[2:5]); parte,tot=(map(int,sys.argv[5:7]) if len(sys.argv)>5 else (0,1)); pasta=f'{D}/q{esc}'; os.makedirs(pasta,exist_ok=True)
        ks=sorted({chave(f) for f in range(0,FIM,passo)})[parte::tot]
        for k in ks:
            a=f'{pasta}/{k:04d}.png'
            if not os.path.exists(a): desenha(k,esc,am,a); print('ok',k,flush=True)
