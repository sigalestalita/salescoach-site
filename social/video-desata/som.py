"""Trilha do "Desata": só corda. Cordas dedilhadas (Karplus-Strong), rangido de fibra e batidas no papel."""
import numpy as np, sys
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000; T=28; N=SR*T; r=np.random.default_rng(4); seco=np.zeros((N+SR*4,2)); mol=np.zeros_like(seco)
F=lambda q:q/24
def filt(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x)
    return x
def poe(x,t,g=1.,pan=0.,rev=.25):
    i=int(t*SR); x=x[:len(seco)-i]; e=np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.414
    seco[i:i+len(x)]+=x[:,None]*e*g; mol[i:i+len(x)]+=x[:,None]*e*g*rev
def corda(f,d=2.,brilho=.5,abafa=0.,forca=1.):
    """Karplus-Strong com afinação fracionária, em blocos do tamanho do período."""
    P=SR/f-.5; n=int(P); fr=P-n; m=int(d*SR); y=np.zeros(m+n+2); ex=r.uniform(-1,1,n+2); ex=filt(ex,None,min(1200+9000*brilho*forca,20000),1); k=max(1,int(n*.17)); ex=ex-np.roll(ex,k); y[:n+2]=ex/np.max(np.abs(ex))
    dec=.5*(.9992 if not abafa else 1-abafa*.02)*(1 if f>90 else 1.0003); i=n+2
    while i<len(y):
        j=min(len(y),i+n-1); a=np.arange(i,j); x=y[a-n]*(1-fr)+y[a-n-1]*fr; z=y[a-n-1]*(1-fr)+y[a-n-2]*fr; y[i:j]=dec*(x+z); i=j
    y=y[n+2:]; y*=np.minimum(1,np.arange(len(y))/30); y[-2000:]*=np.linspace(1,0,2000); corpo=filt(y,90,230,1)*.5; return y+corpo
def baque(f0=95,f1=42,d=.5,clique=.25):
    t=np.arange(int(d*SR))/SR; f=f1+(f0-f1)*np.exp(-t*28); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*8.5); c=filt(r.normal(0,1,len(t)),300,3200)*np.exp(-t*95)*clique; return np.tanh(1.4*(x+c))
def rangido(d,a=26,b=75,forca=1.):
    """Prende e solta: pulsos irregulares passando pela ressonância da fibra."""
    m=int(d*SR); x=np.zeros(m); t=0.
    while t<d-.01:
        u=t/d; x[int(t*SR)]=r.uniform(.4,1)*(.35+.65*np.sin(np.pi*min(1,u*1.05))); t+=1/((a+(b-a)*u)*r.uniform(.72,1.3))
    k=np.arange(int(.03*SR))/SR; h=sum(g*np.sin(2*np.pi*f*k)*np.exp(-k*z) for f,g,z in((410,1,170),(930,.7,240),(1740,.5,320),(3100,.25,480))); return fftconvolve(x,h)[:m]*forca*.5
def desliza(d,lo=900,hi=5200):
    m=int(d*SR); u=np.linspace(0,1,m); x=filt(r.normal(0,1,m),lo,hi); g=np.sin(np.pi*u**.6)**1.5; trem=1+.35*np.sin(2*np.pi*np.cumsum(70*(1-u)+12)/SR); return x*g*trem*.16
def estalinho(): k=np.arange(int(.05*SR))/SR; return filt(r.normal(0,1,len(k)),500,6000)*np.exp(-k*130)*.6
no=lambda m:440*2**((m-69)/12)
D2,A2,D3=38,45,50
# 1. o nó (0 a 10 s): tensão, desafinado
poe(rangido(1.55,16,70),0,.8,-.1,.5); poe(corda(no(D2)*.985,3,.35),0,.75,0,.4); poe(corda(no(D2+1),3,.3),.02,.4,.3,.4)
def corte(q,m): poe(baque(),F(q),.9,0,.12); poe(corda(no(m)*.99,2.2,.6),F(q),.8,-.15,.35); poe(corda(no(m+13)*1.012,1.6,.5),F(q),.38,.3,.4)
corte(36,D2); poe(rangido(2.2,12,40),F(40),.42,.25,.4)
for q,m in((96,D2),(144,D2+1),(192,D2+3)): corte(q,m); poe(rangido(1.2,18,60+m),F(q+12),.38,r.uniform(-.5,.5),.35)
for k in range(0,34):
    q=72+k*6 if k<20 else 192+(k-20)*3.43
    if q<240: poe(corda(no(D3+(0,0,1,0)[k%4])*(1+.006*r.normal()),.35,.35,.9),F(q),.24+.012*k,(-.4,.4)[k%2],.15)
for q in range(193,238,4): poe(estalinho(),F(q)+r.uniform(0,.03),.13,r.uniform(-.6,.6),.2)
# 2. desata (10 a 14 s)
corte(240,D2+4); d=F(46); m=int((d-.13)*SR); u=np.linspace(0,1,m); g=np.cumsum(no(D2+4)*2**(u**1.7*20/12))/SR; tens=(np.sin(2*np.pi*g)+.5*np.sin(4*np.pi*g+1)+.33*np.sin(6*np.pi*g)+.2*np.sin(10*np.pi*g))*(.15+.85*u**1.6)*(1+.25*np.sin(2*np.pi*np.cumsum(6+20*u)/SR)); tens[-900:]*=np.linspace(1,0,900); poe(filt(tens,None,2600),F(240),.17,0,.35)
poe(rangido(d-.13,22,170),F(240),.75,0,.35)
for q in(249,257,264,269,274,278,281): poe(estalinho(),F(q),.4,r.uniform(-.5,.5),.3); poe(corda(no(D3+7+(q%5)),.4,.6,.7),F(q),.28,r.uniform(-.4,.4),.3)
for i,m in enumerate((26,38,45,50,54,57,62,64,69)): poe(corda(no(m),4.5,.75),F(286)+i*.007,.62 if i<3 else .42,(i-4)/7,.5)
poe(baque(130,38,.9,.6),F(286),1.15,0,.25)
# 3. a solução corre (12 a 20 s): afinado, no compasso
ac=((38,(50,57,62,66,69,74)),(35,(47,54,62,66,69,74)),(43,(50,55,59,62,69,74)),(45,(52,57,61,64,69,76)))
for b in range(12):
    q=336+b*12; a=ac[b//4+ (0 if b<4 else 0)] if b<12 else ac[3]; a=ac[(b//4)]; 
    poe(baque(100,44,.35,.18),F(q),.62,0,.08); poe(corda(no(a[0]),.9,.45,.12),F(q),.55,0,.15); 
    if b%2: poe(estalinho(),F(q),.32,.2,.3)
    for s in range(4): poe(corda(no(a[1][(b*4+s*(1 if b%2 else 2)+s//2)%6]),1.3,.62,.02),F(q+s*3),.25+.07*(s==0),(-.55,.5,-.2,.35)[s],.45)
for b in range(4): poe(corda(no(ac[0][1][(1,3,4,5)[b]]),1.4,.55),F(300+b*9),.24,(-.4,.3,-.1,.5)[b],.6)
for q in(336,384,432): poe(desliza(1.05),F(q),.85,-.5,.25); poe(corda(no(ac[(q-336)//48][0]+12),2,.7),F(q),.4,.2,.4)
for q in(358,398): poe(desliza(.4,1400,7000),F(q),.5,.3,.25)
# 4. solução = desatar (20 a 23 s): respira
for m in(45,57,61,64): poe(corda(no(m),3,.5),F(480),.34,(m-55)/14,.6)
poe(estalinho(),F(489),.45,.4,.4); poe(corda(no(76),2.5,.7),F(489),.34,.35,.7); poe(corda(no(64),2,.5),F(496),.3,-.2,.6)
for i,m in enumerate((43,50,59,62,67,71)): poe(corda(no(m),3.5,.6),F(510)+i*.02,.4,(i-2.5)/4,.6)
poe(baque(90,45,.4,.2),F(510),.5)
# 5. o fio vira NEXA (23 a 28 s): cada traço é uma nota
for i,m in enumerate((50,57,62,64,66,69,74,78)): poe(desliza(.55,1100,6000),F(552+i*3.2),.42,(-1)**i*.6,.2); poe(corda(no(m),3.5,.7),F(552+i*3.2+7),.42,(i-3.5)/5,.55)
for i,m in enumerate((26,38,45,50,57,62,66,69,74)): poe(corda(no(m),4,.7),F(600)+i*.009,.55 if i<3 else .36,(i-4)/6,.6)
poe(baque(120,38,.9,.45),F(600),1.05,0,.25)
# sala
t=np.arange(int(1.9*SR))/SR; h=r.normal(0,1,(len(t),2))*np.exp(-t*3.6)[:,None]; h=np.c_[filt(h[:,0],220,5200),filt(h[:,1],220,5200)]; h/=np.sqrt((h**2).sum(0)); y=seco+np.c_[fftconvolve(mol[:,0],h[:,0]),fftconvolve(mol[:,1],h[:,1])][:len(seco)]*.75
y=y[:N]; s=int(.13*SR); i=int(F(286)*SR); y[i-s:i-int(.012*SR)]*=np.linspace(1,.03,s-int(.012*SR))[:,None]**1.5   # silêncio antes do estalo
y=np.c_[filt(y[:,0],36),filt(y[:,1],36)]; y[-int(.7*SR):]*=np.linspace(1,0,int(.7*SR))[:,None]**1.3; y/=np.percentile(np.abs(y),99.9); y=np.tanh(y*1.05); y*=.89/np.max(np.abs(y)); wavfile.write(sys.argv[1],SR,(y*32767).astype('<i2'))
e=[float(np.sqrt((y[k*SR//2:(k+1)*SR//2]**2).mean())) for k in range(T*2)]; print(' '.join(f'{20*np.log10(x+1e-6):.0f}' for x in e))
