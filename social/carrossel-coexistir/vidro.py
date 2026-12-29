# Fundo e vidro da capa: refração calculada (altura da borda -> normal -> desvio), sem filtro pronto.
# python vidro.py -> midia/01-vidro.jpg
import numpy as np
from scipy.ndimage import map_coordinates as mc, gaussian_filter as gf
from PIL import Image
S=2; W,H=1080*S,1440*S
y,x=np.mgrid[0:H,0:W].astype(np.float32); X=x/S; Y=y/S
lin=lambda c:(np.array(c)/255.)**2.2
TINTA,LIMA=lin([16,18,14]),lin([212,249,105])
ss=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
# luz: lâminas curvas em cinza neutro, fio nítido de um lado e queda longa do outro
luz=np.zeros((H,W),np.float32)
for cx,cy,r,q,f in[(1330,1330,900,300,.40),(1400,1400,640,230,.60)]:
    d=r-np.hypot(X-cx,(Y-cy)*1.04)
    faixa=ss(-1.2,1.2,d)*np.exp(-np.clip(d,0,None)/q*2.1)
    ang=.45+.55*np.sin(np.arctan2(Y-cy,X-cx)*2+cx*.01)**2
    luz=luz*(1-ss(-1.2,1.2,d)*.55)+faixa*f*ang
luz*=ss(430,760,Y)*(1-ss(1180,1420,Y)*.8)
img=TINTA+luz[...,None]*lin([243,244,238])
def sdf(x0,y0,w,h,r,X=X,Y=Y):
    qx=np.abs(X-x0-w/2)-w/2+r; qy=np.abs(Y-y0-h/2)-h/2+r
    return np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r
def vidro(tudo,box,*a):
    x0,y0,w,h=box; g=80
    r=np.s_[max(0,(y0-g)*S):(y0+h+g)*S,max(0,(x0-g)*S):(x0+w+g)*S]
    tudo=tudo.copy(); tudo[r]=_vidro(tudo[r],box,X[r],Y[r],*a); return tudo
def _vidro(img,box,X,Y,r,borda,forca,fosco,escuro,brilho,sombra):
    y,x=np.mgrid[0:X.shape[0],0:X.shape[1]].astype(np.float32)
    x0,y0,w,h=box; d=sdf(x0,y0,w,h,r,X,Y); m=ss(.6,-.6,d)
    # sombra
    s=gf(ss(.6,-.6,sdf(x0,y0+sombra[0],w,h,r,X,Y)),sombra[1]*S); img=img*(1-(s*(1-m)*sombra[2])[...,None])
    gy,gx=np.gradient(d,1/S); t=np.clip(1+d/borda,0,1)          # 0 no miolo, 1 na beira
    inc=t**2.6; miolo=np.stack([gf(img[...,k],fosco*S) for k in range(3)],-1)
    fonte=miolo*(1-inc[...,None])+np.stack([gf(img[...,k],.8*S) for k in range(3)],-1)*inc[...,None]
    out=np.zeros_like(img)
    for k,disp in enumerate((.93,1.,1.08)):                         # leve dispersão
        a=inc*forca*disp*S; out[...,k]=mc(fonte[...,k],[y-gy*a,x-gx*a],order=1,mode='nearest')
    out=out*(1-escuro*(1-inc*.7))[...,None]+.012
    n=-(gx*.55+gy*.83)                                           # luz de cima à esquerda
    fio=np.exp(-((d+1.5)/1.15)**2)
    spec=fio*(np.clip(n,0,1)**1.6*.95+np.clip(-n,0,1)**2.4*.55+.07)+inc**2*np.clip(n,0,1)**2*.10
    out+= (spec*brilho)[...,None]
    out+= (ss(y0+h*.55,y0,Y)*.016*brilho)[...,None]
    return img*(1-m[...,None])+out*m[...,None]
LINHAS=[(64,676+i*118,952,102) for i in range(5)]
for b in LINHAS: img=vidro(img,b,51,24,46,15,.42,.8,(14,18,.55))
for x0,y0,w,h in LINHAS:
    tx,ty,tw,th=x0+w-20-126,y0+20,126,62
    d=sdf(tx,ty,tw,th,31); m=ss(.6,-.6,d)[...,None]
    img=img*(1-m)+LIMA*m
    # botão: lente grossa que passa da beira do trilho
    kb=(tx+tw-88,ty-7,96,76)
    img=vidro(img,kb,38,20,30,1,-.03,1.1,(5,6,.42))
    c=ss(-4,-6.5,sdf(*kb,38))[...,None]*(.97-.10*np.clip((Y-kb[1])/76,0,1))[...,None]; img=img*(1-c)+lin([250,251,246])*c
rng=np.random.default_rng(4)
o=np.clip(img,0,None); o=np.where(o>.8,.8+.2*np.tanh((o-.8)/.2),o)**(1/2.2)*255
o=o.reshape(1440,S,1080,S,3).mean((1,3))+rng.normal(0,1.1,(1440,1080,1))
Image.fromarray(np.clip(o,0,255).astype('uint8')).save('midia/01-vidro.jpg',quality=96,subsampling=0)
