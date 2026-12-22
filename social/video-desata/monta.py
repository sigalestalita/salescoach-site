"""Quadros + avanço de câmera + grão + trilha. python monta.py ESC saida.mp4"""
import sys,subprocess,numpy as np; from PIL import Image,ImageFilter; import filme as F; from scipy.ndimage import gaussian_filter
esc,sai=sys.argv[1:3]; r=np.random.default_rng(9)
g=[]
for _ in range(10):
    x=gaussian_filter(r.normal(0,1,(1920,1080)),.7); g.append((x/x.std()*2.1).astype('f')[...,None])
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-i',f'{F.D}/som.wav','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf','20','-maxrate','14M','-bufsize','20M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-t','28',sai],stdin=subprocess.PIPE)
c=(None,None)
for f in range(F.FIM):
    k=F.chave(f)
    if c[0]!=k: c=(k,Image.open(f'{F.D}/q{esc}/{k:04d}.png').convert('RGB'))
    im=c[1]; W,H=im.size; z=F.avanco(f); dx=dy=0
    if 286<=f<296: u=f-286; a=np.exp(-u*.5); dx,dy=3*a*np.sin(u*2.9),9*a*np.cos(u*2.6); z+=.03*a     # tranco do estalo
    if 36<=f<42: z+=.02*np.exp(-(f-36)*.8)
    w,h=W/z,H/z; x,y=(W-w)/2+dx,(H*.44-h*.44)+dy; x=min(max(x,0),W-w); y=min(max(y,0),H-h)
    q=im.resize((1080,1920),Image.LANCZOS,box=(x,y,x+w,y+h)).filter(ImageFilter.UnsharpMask(1.1,45,0))
    p.stdin.write(np.clip(np.asarray(q,'f')+g[f//2%10]+.5,0,255).astype('u1').tobytes())
p.stdin.close(); sys.exit(p.wait())
