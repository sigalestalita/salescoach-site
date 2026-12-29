"""Trilha thriller: monta a música (120 BPM, golpe em 16,0 s) sobre o filme e soma os sons da corda. python trilha.py a|b musica.wav saida.wav"""
import sys,os; qual,mus,sai=sys.argv[1:4]; aqui=os.path.dirname(os.path.abspath(__file__)); fonte=open(aqui+'/som.py').read().split('# 1. o nó')[0]; exec(fonte)
sr,M=wavfile.read(mus); assert sr==SR; M=M/32768.; musica=np.zeros((N+SR*4,2))
def trecho(m0,m1,f0,g=1.,ent=.006,sai=.02,hi=None,g0=None):
    x=M[int(m0*SR):int(m1*SR)].copy(); 
    if hi: x=np.c_[filt(x[:,0],None,hi),filt(x[:,1],None,hi)]
    a,b=max(1,int(ent*SR)),max(1,int(sai*SR)); x[:a]*=np.linspace(0,1,a)[:,None]; x[-b:]*=np.linspace(1,0,b)[:,None]**1.5; i=int(f0*SR); e=(g0/g)**(1-np.linspace(0,1,len(x))[:,None]) if g0 else 1; x=(x*e)[:len(musica)-i]; musica[i:i+len(x)]+=x*g
A=qual=='a'
trecho(4,15.86 if A else 15.5,0,1.15 if A else 1.45,.02,.03,g0=.42 if A else .75)                      # tensão
trecho(16,24.22,12,1.75 if A else .85,.001,.22)                                     # desatou: golpe e pulso
trecho(0,3.05,20,.62,.004,.12) if A else trecho(9,12.05,20,1.3,.03,.12,900)      # respiro
trecho(14,15.93 if A else 15.5,23,1.15 if A else 1.5,.12,.03,g0=.35)                     # os fios correm
trecho(36 if A else 32,39.2,25,2. if A else 1.05,.001,1.)
trecho(9,12,25,.9 if A else .8,.05,2.6,260)                          # logo
# corda e impactos
def tiro(q,g=1.): poe(baque(120,34,1.1,.5),q/24,g,0,.35)
poe(rangido(1.45,14,66),0,.5,-.1,.5); tiro(36,.8); poe(rangido(2.1,11,38),1.7,.28,.25,.5)
for q in(96,144,192): tiro(q,.75); poe(rangido(1.3,16,52),(q+10)/24,.26,(-.4,.4,0)[(q-96)//48],.45)
tiro(240,.8); poe(rangido(1.8,20,190),10,.6,0,.4)
for q in(249,257,264,270,275,279,282): poe(estalinho(),q/24,.3,r.uniform(-.5,.5),.4)
poe(estalinho()*1.4,12,.8,0,.5); poe(baque(150,32,1.6,.8),12,1.15,0,.4)
for q in(336,384,432): poe(desliza(1.0),q/24,.7,-.5,.3)
for q in(358,398): poe(desliza(.4,1400,7000),q/24,.4,.3,.3)
poe(estalinho(),489/24,.5,.4,.6); tiro(510,.6)
for i in range(8): poe(desliza(.55,1100,6500),(552+i*3.2)/24,.42,(-1)**i*.6,.25)
poe(baque(130,30,2.,.6),25,1.1,0,.4)
t=np.arange(int(2.6*SR))/SR; h=r.normal(0,1,(len(t),2))*np.exp(-t*2.6)[:,None]; h=np.c_[filt(h[:,0],140,3600),filt(h[:,1],140,3600)]; h/=np.sqrt((h**2).sum(0)); fx=seco+np.c_[fftconvolve(mol[:,0],h[:,0]),fftconvolve(mol[:,1],h[:,1])][:len(seco)]*.8
i=12*SR; k=int(.14*SR); fx[i-k:i]*=np.linspace(1,0,k)[:,None]**2
y=(musica*1.15+fx*.42)[:N]; y=np.c_[filt(y[:,0],28),filt(y[:,1],28)]; y[-int(.9*SR):]*=np.linspace(1,0,int(.9*SR))[:,None]**1.4; y=y/np.percentile(np.abs(y),99.9)*1.12; wavfile.write(sai,SR,(np.tanh(y)*.89*32767).astype('<i2'))
