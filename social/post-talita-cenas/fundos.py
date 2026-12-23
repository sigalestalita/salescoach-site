# python3 fundos.py  ->  troca só a luz da parede de img/rotina.jpg (rosto, cabelo e mão ficam os da foto)
import numpy as np, subprocess as sp, os
from scipy.ndimage import gaussian_filter as gf, zoom
W,H=2160,2700; O=os.path.join(os.path.dirname(os.path.abspath(__file__)),"img","")
def le(f,vf="format=gray"): return np.frombuffer(sp.run(["ffmpeg","-v","error","-i",f,"-vf",vf,"-f","rawvideo","-pix_fmt","gray","-"],capture_output=True,check=True).stdout,np.uint8).reshape(H,W).astype(np.float32)
def g(a,s):  # desfoque rapido em escala menor
    k=max(1,int(s//6))
    if k==1: return gf(a,s)
    b=a[:H//k*k,:W//k*k].reshape(H//k,k,W//k,k).mean((1,3)); b=gf(b,s/k,mode='nearest'); return zoom(b,(H/b.shape[0],W/b.shape[1]),order=1)[:H,:W]
def grava(f,a,p): sp.run(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt",p,"-s",f"{W}x{H}","-i","-"]+(["-q:v","2"] if f.endswith("jpg") else [])+[O+f],input=np.clip(a,0,255).round().astype(np.uint8).tobytes(),check=True)
I=le(O+"rotina.jpg"); M=le(O+"mascara.png")/255
fora=(g((M>.04)*1.,10)<.02)*1.
def par(f):
    V=None
    for k0 in (300,150,75,38,19,9):
        k=g(f,k0); w=g(I*f,k0)/(k+1e-4); c=np.clip((k-.08)/.3,0,1); V=w if V is None else V*(1-c)+w*c
    return V
V=par(fora); I2=gf(I,1.5)
for _ in range(3): V=par(((M<.03)&(I2>V-2.5)&(I2<V+30))*1.)
M=np.where(g((M>.5)*1.,12)>.985,1,M)
# alfa: modelo + fios pela luz (fio escuro sobre a parede), so perto da pessoa
perto=np.clip(g((M>.5)*1.,45)*3,0,1); fio=np.clip((V*.93-gf(I,.6))/(V*.93-40),0,1)*perto
Y,X=np.mgrid[0:H,0:W].astype(np.float32); cima=np.clip((1800-Y)/140,0,1)
w=np.clip((M-.86)/.13,0,1); A=cima*(fio*(1-w)+M*w)+(1-cima)*M; 
x,y=X/W,Y/H; r=np.random.default_rng(7)
def ruido(s): return (lambda n:(n-n.mean())/n.std())(g(r.normal(size=(H,W)).astype(np.float32),s))
sb=g(M,70); sombra=np.zeros_like(sb); sombra[60:,:-150]=sb[:-60,150:]
def folhas():
    s=np.zeros((H,W),np.float32)
    for cx,cy,rot,L in [(1.10,-.06,150,1750),(-.12,.50,-22,1050)]:
        for i in range(-5,6):
            t=np.radians(rot+i*12); dx,dy=X-cx*W,Y-cy*H; u=dx*np.cos(t)+dy*np.sin(t); v=-dx*np.sin(t)+dy*np.cos(t); l=L*(1-.02*i*i/3)
            w=np.clip(u/l,0,1); s=np.maximum(s,((u>0)&(u<l)&(np.abs(v)<46*np.sin(np.pi*w**.7)+2))*1.)
    return s
def janela():
    # porta de vidro alta, projetada de lado: duas folhas estreitas e varias travessas, saindo do quadro
    k=np.tan(np.radians(-24)); u=X-W*.80+(Y-H*.3)*.30; v=Y-(X-W*.8)*k
    q=np.zeros((H,W),np.float32)
    for c0,l in ((-560,235),(-40,235),(480,235)): q+=np.abs(u-c0)<l
    q*=(np.abs((v-120)%470-235)>13); return q*np.clip((1750-v)/500,0,1)
halo=lambda cx,cy,rx,ry:np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2))
conc=.55*ruido(90)+.35*ruido(24)+.25*ruido(7)
junta=np.zeros((H,W),np.float32)
for jy in (930,):junta+=np.exp(-((Y-jy)/3.5)**2)
for jx in (330,1830):junta+=np.exp(-((X-jx)/3.5)**2)
for fx in (430,1730):
    for fy in (820,1040): junta+=1.0*np.clip((17-np.hypot(X-fx,Y-fy))/4,0,1)
F={"janela":66+84*g(janela(),17)*np.clip(.35+x*.9,0,1)+16*halo(.6,.3,.7,.5)-26*sombra,
"estudio":52+118*halo(.5,.30,.52,.42)-10*sombra,
"folhas":138-30*x*0-56*g(folhas(),24)+14*halo(.5,.2,.6,.5)-36*np.clip(y-.45,0,1)*1.6-34*sombra,
"concreto":(122+34*halo(.75,.12,.7,.6)-50*np.clip(y-.4,0,1)-24*sombra)*(1+.055*conc)-38*np.clip(junta,0,1),
"grafite":44+22*halo(.5,.3,.45,.4)+50*np.clip(1.15-np.hypot((x-1.02)/1.0,(y-.12)/.95),0,1)*1.15}
gr=gf(r.normal(size=(H,W)),.7)*3.4
for n,P in F.items():
    P=P.astype(np.float32); N=np.where(A<.5,np.minimum(I,V+4),I)+(1-A)*(P+gr-V)
    # luz nova encosta um pouco na pessoa, para o corpo pertencer a parede
    N=N*(1-A)+N*A*(1+np.clip((g(P,260)-g(V,260))/900,-.09,.06))
    N=np.clip(N,0,255); grava(f"fundo-{n}.jpg",N,"gray"); 
    z=(A>.004)&(Y<1300); C=np.where(A<.98,np.clip((N-(1-A)*P)/np.maximum(A,.05),8,np.maximum(N,8)),N); grava(f"cabelo-{n}.png",np.dstack([C*z for _ in 'rgb']+[A*255*(Y<1300)]),"rgba")
    q=g(P,10); s=q[:1000]; t=np.clip(.86+.16*(q-s.min())/(np.ptp(s)+1),0.8,1.04); grava(f"luz-{n}.jpg",np.dstack([243*t,244*t,238*t]),"rgb24")
