# Tira a torre de papel da foto (img/editorial/torre.png) e deixa o pedestal vazio (vazio.png): cena do último card.
import numpy as np, os
from PIL import Image, ImageDraw
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img/editorial/')
a=np.asarray(Image.open(d+'torre.png').convert('RGB')).astype('float32'); H,W,_=a.shape
def blur(x,r):
    n=int(3*r)+1; g=np.exp(-np.arange(-n,n+1)**2/(2*r*r)); g/=g.sum()
    for ax in (0,1):
        p=np.pad(x,[(n,n) if i==ax else (0,0) for i in range(3)],mode='edge'); y=0
        for i,w in enumerate(g): y=y+w*np.take(p,range(i,i+x.shape[ax]),ax)
        x=y
    return x
ox,oy=700,1340
def mask(pts,desl=True):  # polígono com borda suave (4x)
    q=[((x+ox)*4,(y+oy)*4) for x,y in pts] if desl else [(x*4,y*4) for x,y in pts]
    m=Image.new('L',(W*4,H*4),0); ImageDraw.Draw(m).polygon(q,fill=255)
    return (np.asarray(m.resize((W,H),Image.BOX)).astype('float32')/255)[...,None]
tampo=mask([(297,217),(740,247),(595,340),(35,297)])
caneta=mask([(134,241),(180,240),(240,245),(300,255),(395,270),(408,276),(409,288),(404,298),(384,299),(300,288),(235,281),(180,268),(150,256)])
# pedra a refazer: tudo que o papel tocava, sem mexer na faixa da frente nem na caneta
pedra=mask([(255,226),(297,212),(728,242),(690,276),(612,322),(500,318),(425,305),(400,303),(405,284),(390,276),(300,262),(255,255)])*(1-caneta)*tampo
# 1. fundo: interpola cada linha entre os dois lados, com o granulado real, e entra em degradê nas laterais
x0,x1,f=900,1470,60; ate=oy+252
b=a[:ate].copy(); bb=blur(b,5)
E=bb[:,x0-30:x0].mean(1)[:,None]; D=bb[:,x1:x1+30].mean(1)[:,None]
t=np.linspace(0,1,x1-x0,dtype='float32')[None,:,None]
gr=(b-blur(b,4))[:,200:200+x1-x0]
fundo=E*(1-t)+D*t+gr
al=np.clip(np.minimum(np.arange(x1-x0),np.arange(x1-x0)[::-1])/f,0,1); al=(al*al*(3-2*al))[None,:,None]
vert=np.clip((np.arange(ate)-250)/60,0,1)[:,None,None]
b[:,x0:x1]=fundo*al*vert+b[:,x0:x1]*(1-al*vert)
out=a.copy(); fora=(1-tampo[:ate])*(1-caneta[:ate]); out[:ate]=b*fora+a[:ate]*(1-fora)
# 2. tampo: cor contínua a partir da pedra visível + veio leve
ya,yb,xa,xb=oy+210,oy+342,ox+30,ox+745
h=pedra[ya:yb,xa:xb,0]>0; ok=(tampo[ya:yb,xa:xb,0]>.99)&~h&(caneta[ya:yb,xa:xb,0]==0)
r=a[ya:yb,xa:xb].copy(); r[~ok]=r[ok].mean(0); livre=(tampo[ya:yb,xa:xb,0]>0)&~ok
k=ok|livre; ke=k.astype('float32')[...,None]
def viz(z): return sum(np.roll(z,s,x) for x in (0,1) for s in (1,-1))
peso=np.maximum(viz(ke),1)
for _ in range(2500):
    n=viz(r*ke)/peso; r[livre]=n[livre]
r=blur(r,3); rng=np.random.default_rng(7); hh,ww=h.shape
larg=np.asarray(Image.fromarray(rng.normal(size=(hh//7+1,ww//60+1)).astype('float32')).resize((ww,hh),Image.BICUBIC))[...,None]
fino=blur(np.repeat(rng.normal(size=(hh,ww,1)).astype('float32'),3,2),.9)
r=r+larg*2.4+fino*4
p=blur(pedra[ya:yb,xa:xb],1.2)*(1-caneta[ya:yb,xa:xb])*np.minimum(1,tampo[ya:yb,xa:xb]*1.0)
out[ya:yb,xa:xb]=r*p+out[ya:yb,xa:xb]*(1-p)
res=Image.fromarray(out.clip(0,255).astype('uint8')); res.save(d+'vazio.png')
res.resize((1080,1440),Image.LANCZOS).save(d+'vazio.jpg',quality=95)
