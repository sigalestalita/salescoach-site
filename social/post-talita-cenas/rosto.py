import numpy as np, subprocess as sp, sys
from scipy.ndimage import map_coordinates as mc, gaussian_filter as gf
def le(f,w,h): return np.frombuffer(sp.run(["ffmpeg","-v","error","-i",f,"-vf","format=gray","-f","rawvideo","-"],capture_output=True).stdout,np.uint8).reshape(h,w).astype(float)
def grava(f,a):
    h,w=a.shape; sp.run(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","gray","-s",f"{w}x{h}","-i","-",f],input=np.clip(a,0,255).round().astype(np.uint8).tobytes())
sig=float(sys.argv[1]) if len(sys.argv)>1 else 22
R=le("orig.png",2048,2048); G=le("c4.png",1817,2272)
r=np.array([(350,590),(633,535),(475,738),(562,712),(437,888),(665,848),(555,855)],float)+[800,300]
g=np.array([(312,508),(541,462),(388,638),(463,620),(367,765),(552,725),(455,740)],float)/2+[960,470]
# semelhança (só escala, giro e posição): as proporções do rosto real não mudam
zr=r[:,0]+1j*r[:,1]; zg=g[:,0]+1j*g[:,1]
mg,mr=zg.mean(),zr.mean(); A=((zr-mr)*np.conj(zg-mg)).sum()/(abs(zg-mg)**2).sum()   # gen -> real
print("escala",1/abs(A),"giro",np.degrees(np.angle(A)),"erro px",abs((zg-mg)*A+mr-zr)/abs(A))
x0,y0,x1,y1=960,440,1420,1040
Y,X=np.mgrid[y0:y1,x0:x1]; Z=((X+1j*Y)-mg)*A+mr
Rf=gf(R,abs(A)*.42)
W=mc(Rf,[Z.imag,Z.real],order=3,mode='nearest'); Gc=G[y0:y1,x0:x1]
# contorno do que vem da foto real (grade real), sem a mão e sem a sombra da testa
P=np.array([(170,560),(225,490),(330,455),(430,465),(500,415),(610,378),(700,390),(760,440),(822,448),(822,510),(805,600),(822,680),(832,780),(815,845),(740,872),(690,905),(630,960),(560,1010),(480,1015),(400,985),(330,930),(275,860),(240,780),(205,690),(180,610)],float)+[800,300]
xx,yy=Z.real,Z.imag; ins=np.zeros(xx.shape,bool)
for (ax,ay),(bx,by) in zip(P,np.roll(P,-1,0)):
    ins^=((ay>yy)!=(by>yy))&(xx<(bx-ax)*(yy-ay)/(by-ay+1e-9)+ax)
m=np.clip((gf(ins.astype(float),7)-.5)*2,0,1)
lw,lg=np.log(W+6),np.log(Gc+6)
from scipy.ndimage import binary_erosion as be, binary_dilation as bd
faixa=bd(ins,iterations=6)&~be(ins,iterations=14)
Wb,Gb=gf(W,2),gf(Gc,2)
pele=(faixa&(Wb>70)&(Gb>70)).astype(float)
d=np.clip(np.log(Gb+6)-np.log(Wb+6),-.55,.12)
dif=gf(d*pele,sig)/(gf(pele,sig)+1e-4)
print("ajuste de tom",dif[ins].min(),dif[ins].max())
k=ins.astype(float)
base=gf(lw*k,16)/(gf(k,16)+1e-6)           # luz larga da foto real
sard=gf(lw,.6)-gf(lw,4)                      # detalhe fino: sardas, poros
# segura o brilho da bochecha que nao existe na luz desta cena
alto=np.clip(base+dif-np.log(176),0,None)
o=np.exp(lw+dif-.75*alto+.45*np.clip(sard,-.25,.1))-6
o+=np.random.default_rng(2).normal(0,1.6,o.shape)
S=G.copy(); S[y0:y1,x0:x1]=Gc*(1-m)+o*m
grava("c5.png",S); grava("w.png",W)
