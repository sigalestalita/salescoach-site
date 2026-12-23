import numpy as np, subprocess as sp
from scipy.ndimage import gaussian_filter as gf, label
def ler(f): return np.frombuffer(sp.run(["ffmpeg","-v","error","-i",f,"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout,np.uint8).reshape(1920,1080,3).astype(float)
def corda(f,y0,y1,saida,claro):
    a=ler(f)[y0:y1]; s=a[...,1]-a[...,2]                 # a corda lima tem muito mais verde que azul
    m=np.clip((s-(22 if not claro else 34))/(34),0,1)
    lb,n=label(m>.3); 
    if n: 
        t=np.bincount(lb.ravel()); t[0]=0; ok=np.isin(lb,np.where(t>3000)[0]); m*=gf(ok*1.,2)>.02
    m=gf(m,.5)
    c=a.copy()
    if claro: c*=np.array([.94,.94,.94])
    else:     c=np.clip(c*1.06,0,255)
    h,w=m.shape
    from scipy.ndimage import zoom, binary_erosion as be
    M=zoom(m,2,order=1); C=np.dstack([zoom(c[...,i],2,order=3) for i in range(3)])
    q=2.6 if claro else 1.3; M=np.clip((gf(M,q)-(.52 if claro else .42))/(.26 if claro else .4),0,1)
    # cor da borda vem de dentro da corda (tira a franja clara do video)
    k=be(M>.95,iterations=5 if claro else 2)*1.; pes=gf(k,4)+1e-4; D=np.dstack([gf(C[...,i]*k,4)/pes for i in range(3)])
    C=np.where((k>0)[...,None],C,np.where((pes>.004)[...,None],D,C)); 
    b=np.dstack([C,M*255]).round().clip(0,255).astype(np.uint8); h,w=M.shape
    ys=np.where(m[:, -3:].max(1)>.5)[0]; yl=np.where(m[:, :3].max(1)>.5)[0]; print(saida,"borda direita",ys.min(),ys.max(),"esquerda",yl.min(),yl.max())
    sp.run(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgba","-s",f"{w}x{h}","-i","-",saida],input=b.tobytes())
import sys; T=sys.argv[1]
corda(T+"/n_2.3.png",470,960,"img/corda-no.png",False); corda(T+"/n_12.2.png",1060,1165,"img/corda-reta.png",True)
