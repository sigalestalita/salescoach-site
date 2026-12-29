# Um cano só, em 3D, atravessando os 5 cards. Uso: python cano.py [escala%] [amostras] [cards 1,2..]  (precisa do pacote bpy)
import bpy, sys, os, math, random
from mathutils import Vector, noise
AQ=os.path.dirname(os.path.abspath(__file__)); esc=int(sys.argv[1]) if len(sys.argv)>1 else 100
am=int(sys.argv[2]) if len(sys.argv)>2 else 160; quais=[int(x) for x in (sys.argv[3] if len(sys.argv)>3 else '1,2,3,4,5').split(',')]
bpy.ops.wm.read_factory_settings(use_empty=True); C=bpy.context; S=C.scene
W,H=10.8,14.4; R=1.12; ZT,ZL,XV,B=10.95,2.95,8.25,1.7
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
# ---------- caminho
cantos=[(-3,ZT)]; alto=True
for i in range(5):
    x=XV+W*i; cantos+=[(x,ZT if alto else ZL),(x,ZL if alto else ZT)]; alto=not alto
cantos[-1]=(cantos[-1][0],-3)
P=[];
def reta(a,b):
    n=max(2,int((b-a).length/.04)); return [a.lerp(b,k/n) for k in range(n)]
V=[Vector((x,0,z)) for x,z in cantos]; ini=V[0]; curva=[]
for k in range(1,len(V)-1):
    d1=(V[k]-V[k-1]).normalized(); d2=(V[k+1]-V[k]).normalized(); a=V[k]-d1*B; b=V[k]+d2*B; c=a+d2*B
    P+=reta(ini,a); s0=len(P); n=72
    P+=[c-d2*B*math.cos(t*math.pi/2/n)+d1*B*math.sin(t*math.pi/2/n) for t in range(n)]
    curva.append((s0,len(P))); ini=b
P+=reta(ini,V[-1])+[V[-1]]
L=[0]
for a,b in zip(P,P[1:]): L.append(L[-1]+(b-a).length)
def em(s):
    s=min(max(s,0),L[-1]-1e-4); lo,hi=0,len(L)-1
    while hi-lo>1:
        m=(lo+hi)//2
        if L[m]<=s: lo=m
        else: hi=m
    f=(s-L[lo])/(L[hi]-L[lo]); p=P[lo].lerp(P[hi],f)
    a=P[max(lo-1,0)]; b=P[min(hi+1,len(P)-1)]; T=(b-a).normalized(); return p,T
def tubo(nome,s0,s1,raio,mat,nt=96,ds=.05,sfun=None,uv=None,suave=True,arco=(-math.pi,math.pi)):
    ns=max(2,int((s1-s0)/ds)); vs=[];fs=[];uvs=[]; fechado=arco[1]-arco[0]>6.28 and uv is None; cols=nt if fechado else nt+1
    for i in range(ns+1):
        for j in range(cols):
            th=arco[0]+(arco[1]-arco[0])*j/nt; t=i/ns; s=sfun(t,th) if sfun else s0+(s1-s0)*t
            p,T=em(s); N=Vector((-T.z,0,T.x)); r=raio(s,th,t)
            vs.append(p+N*math.sin(th)*r+Vector((0,-1,0))*math.cos(th)*r)
            if uv: uvs.append(uv(t,th))
    for i in range(ns):
        for j in range(nt):
            a=i*cols+j; b=i*cols+(j+1)%cols; fs.append((a,b,b+cols,a+cols))
    m=bpy.data.meshes.new(nome); m.from_pydata(vs,[],fs); m.materials.append(mat)
    if uv:
        l=m.uv_layers.new()
        for q in m.polygons:
            for li in q.loop_indices: l.data[li].uv=uvs[m.loops[li].vertex_index]
    for q in m.polygons: q.use_smooth=suave
    m.update(); o=bpy.data.objects.new(nome,m); C.collection.objects.link(o); return o
# ---------- materiais
def novo(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; return m,t,t.nodes['Principled BSDF']
def liga(t,a,b): t.links.new(a,b)
def ruido(t,esc,det=6,rug=.6):
    n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=esc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rug
    g=t.nodes.new('ShaderNodeNewGeometry'); liga(t,g.outputs['Position'],n.inputs['Vector']); return n.outputs['Fac']
def rampa(t,ent,pts):
    r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(pts): e.new(.5)
    for q,(p,c) in zip(e,pts): q.position=p; q.color=c if len(c)==4 else tuple(c)+(1,)
    liga(t,ent,r.inputs[0]); return r.outputs[0]
def relevo(t,b,ent,f,d=.05):
    u=t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=f; u.inputs['Distance'].default_value=d; liga(t,ent,u.inputs['Height'])
    if b.inputs['Normal'].links: liga(t,b.inputs['Normal'].links[0].from_socket,u.inputs['Normal'])
    liga(t,u.outputs[0],b.inputs['Normal'])
def ferro(nome,ferrugem):
    m,t,b=novo(nome); g=ruido(t,1.1,8,.68); fin=ruido(t,9,5,.62)
    k=rampa(t,g,[(ferrugem,(0,0,0)),(ferrugem+.16,(1,1,1))]); cor=t.nodes.new('ShaderNodeMix'); cor.data_type='RGBA'
    liga(t,k,cor.inputs[0]); liga(t,rampa(t,fin,[(.3,(.085,.087,.081)),(.7,(.165,.168,.157))]),cor.inputs[6]); liga(t,rampa(t,fin,[(.3,(.045,.019,.01)),(.7,(.2,.08,.034))]),cor.inputs[7])
    liga(t,cor.outputs[2],b.inputs['Base Color']); liga(t,rampa(t,k,[(0,(.85,)*3),(1,(.1,)*3)]),b.inputs['Metallic'])
    liga(t,rampa(t,fin,[(.25,(.27,)*3),(.75,(.4,)*3)]),b.inputs['Roughness']); relevo(t,b,fin,.42,.04); relevo(t,b,ruido(t,34,3,.5),.28,.012); return m
FE=ferro('ferro',.6); FV=ferro('conexao velha',.53)
LI,t,b=novo('lima NEXA'); b.inputs['Base Color'].default_value=lin('#d3f074'); b.inputs['Roughness'].default_value=.3; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.06
relevo(t,b,ruido(t,3,2,.4),.05,.05)
FITA,t,b=novo('fita'); b.inputs['Base Color'].default_value=(.012,.013,.012,1); b.inputs['Roughness'].default_value=.33; relevo(t,b,ruido(t,7,4,.6),.35,.04)
AG,t,b=novo('agua'); b.inputs['Base Color'].default_value=(.93,.97,.96,1); b.inputs['Roughness'].default_value=0; b.inputs['IOR'].default_value=1.45; b.inputs['Transmission Weight'].default_value=1
PA={}
for n in ('pedido','planilha','recado'):
    m,t,b=novo('papel '+n); im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.join(AQ,'tex',n+'.png')); im.extension='REPEAT'
    mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1
    liga(t,im.outputs[0],mx.inputs[6]); liga(t,rampa(t,ruido(t,.9,6,.6),[(.34,(.4,.36,.285)),(.6,(.8,.78,.72))]),mx.inputs[7]); liga(t,mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.78; b.inputs['Specular IOR Level'].default_value=.3; relevo(t,b,ruido(t,2.2,8,.66),1,.17); PA[n]=m
# ---------- peças
tubo('cano',0,L[-1],lambda s,th,t:R,FE)
def sop(a,b,mat,rmax=1.36,d=1):  # luva com borda arredondada
    def r(s,th,t):
        u=(t if d>0 else 1-t); q=[(0,R-.02),(.03,1.24),(.09,rmax),(.62,rmax),(.74,rmax-.04),(.9,1.24),(1,1.2)]
        for (x0,y0),(x1,y1) in zip(q,q[1:]):
            if u<=x1: k=(u-x0)/(x1-x0); k=k*k*(3-2*k); return y0+(y1-y0)*k
        return q[-1][1]
    tubo('luva',a,b,r,mat,ds=.012)
def joelho(k,mat):
    a,b=(L[curva[k][0]],L[curva[k][1]]); tubo('joelho',a-.12,b+.12,lambda s,th,t:1.215,mat); sop(a-.95,a-.05,mat); sop(b+.05,b+.95,mat,d=-1); return a,b
def tira(sc,h,tex,i,desce,tom=0,tilt=.25,u0=.5,v0=.1,esca=1.3,seed=0):
    lar=2400/800*2.47*esca; alt=lar/2
    fio=lambda th,q: .05*noise.noise(Vector((th*3.1+q,seed*7.3,i)))+.018*noise.noise(Vector((th*17+q,seed,i*3)))
    def sf(t,th): return sc+(t-.5)*h+tilt*math.sin(th+seed)+fio(th,0 if t<.5 else 9)*(abs(t-.5)*2)**4
    def ra(s,th,t):
        n=noise.noise(Vector((s*1.5,math.sin(th)*2,math.cos(th)*2+i*5)))*.05+abs(noise.noise(Vector((s*4+th*2,th*1.1,i*9))))*.06
        return base(s)+.05+i*.016+(.05 if i==4 else 0)+n+.02*(abs(t-.5)*2)**8
    def uv(t,th):
        d=1 if desce else -1; return (u0+d*th*1.2/lar, 1-v0-(t if desce else 1-t)*h/alt)
    o=tubo('papel',sc-h/2,sc+h/2,ra,PA[tex],nt=220,ds=.022,sfun=sf,uv=uv); m=o.modifiers.new('g','SOLIDIFY'); m.thickness=.012
def fita(sc,i,tilt=.2,h=.42,seed=0):
    tubo('fita',sc-h/2,sc+h/2,lambda s,th,t:base(s)+.215+i*.01+.018*noise.noise(Vector((s*3,math.sin(th)*3,math.cos(th)*3+i))),FITA,nt=160,ds=.02,sfun=lambda t,th:sc+(t-.5)*h+tilt*math.sin(th+seed)+.012*noise.noise(Vector((th*9,t*4,i))))
LUVAS=[]
def base(s):
    r=R
    for a,b in LUVAS:
        for x0,x1,q in ((a-.95,a-.05,1.36),(a-.1,b+.1,1.215),(b+.05,b+.95,1.36)):
            k=min(max((s-x0+.12)/.3,0),1)*min(max((x1+.12-s)/.3,0),1); r=max(r,R+(q-R)*k)
    return r
def lathe(pts,centro,mat,n=48):
    vs=[];fs=[]
    for z,r in pts:
        for j in range(n): vs.append((centro[0]+r*math.cos(j*2*math.pi/n),centro[1]+r*math.sin(j*2*math.pi/n),centro[2]+z))
    for i in range(len(pts)-1):
        for j in range(n): a=i*n+j; b=i*n+(j+1)%n; fs.append((a,a+n,b+n,b))
    m=bpy.data.meshes.new('gota'); m.from_pydata(vs,[],fs); m.materials.append(mat)
    for q in m.polygons: q.use_smooth=True
    m.update(); C.collection.objects.link(bpy.data.objects.new('gota',m))
def gota(x,z,r):
    pts=[]
    for k in range(41):
        a=math.pi*k/40; pts.append((-math.cos(a)*r*(1.12 if a<math.pi/2 else 1.5), max(math.sin(a)*r*(1 if a<math.pi/2 else (1-.32*((a-math.pi/2)/(math.pi/2)))),.0006)))
    lathe(pts,(x,-.5,z),AG)
def fio_dagua(x,z,comp):
    pts=[]
    for k in range(90):
        q=k/89; r=.036+.2*math.exp(-q*comp/.16)
        d=(1-q)*comp; bul=.19
        if d<bul*2.4: u=d/(bul*2.4); r=max(r if u>.6 else 0,bul*math.sin(math.pi*min(1,u**.75))**.9*1.0+.0006)
        pts.append((-q*comp,max(r,.0006)))
    lathe(pts[::-1],(x,-.5,z+.12),AG)
def vaza(x,comp,ds):
    z=ZT-1.3; fio_dagua(x,z,comp)
    for d,r in ds: gota(x,z-comp-d,r)
def remendo(k,tex,desce,seed):
    a,b=L[curva[k][0]],L[curva[k][1]]; LUVAS.append((a,b)); joelho(k,FV); random.seed(seed); tx=tex if isinstance(tex,list) else [tex]*6; m=(a+b)/2
    if desce: ps=[(a-.75,1.5),(a+.35,1.7),(m+.2,1.8),(b-.1,1.8),(b+1.55,2.6)]
    else: ps=[(b+.72,1.3),(b-.35,1.7),(m-.2,1.8),(a+.1,1.8),(a-1.55,2.6)]
    for i,(sc,h) in enumerate(ps):
        fim=i==len(ps)-1; tira(sc,h,tx[i],i,desce,tilt=.05 if fim else random.uniform(-.3,.3),u0=(1/6+ (1/3)*(seed%3)) if fim else random.random(),v0=-.055 if fim else random.uniform(0,.45),seed=seed+i,esca=1.06 if fim else 1.25)
    if desce: fita(b+2.75,6,.06,seed=seed); fita(a-1.35,6,.1,seed=seed+2)
    else: fita(a-2.75,6,.06,seed=seed); fita(b+1.22,6,.05,.36,seed=seed+2)
remendo(0,['pedido','recado','planilha','recado','pedido'],True,1)
joelho(1,FV); LUVAS.append((L[curva[1][0]],L[curva[1][1]])); fita((L[curva[1][0]]+L[curva[1][1]])/2-.3,1,.35,.5,1); fita((L[curva[1][0]]+L[curva[1][1]])/2+.12,2,-.3,.5,2)
joelho(2,LI); remendo(3,'pedido',False,3)
remendo(4,'planilha',True,0); joelho(5,LI)
joelho(6,LI); remendo(7,'recado',False,6)
joelho(8,LI)
vaza(XV-B-.02,2.1,[(1.5,.19),(3.9,.16)])
vaza(XV+W+B+.02,1.5,[(1.9,.18),(4.3,.17)])
vaza(XV+2*W-B-.02,1.9,[(1.7,.19),(4.0,.16)])
vaza(XV+3*W+B+.02,1.7,[(2.1,.18),(4.6,.17)])
# registro lima do último card
def registro(x,z):
    sR=L[-1]-(z+3); sop(sR-1.05,sR-.1,LI,1.34); sop(sR+.1,sR+1.05,LI,1.34,d=-1); tubo('corpo',sR-.4,sR+.4,lambda s,th,t:1.3+.08*math.sin(math.pi*t),LI)
    def cil(r,p,y,rx=math.pi/2):
        bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=p,location=(x,y,z),rotation=(rx,0,0),vertices=64); o=C.object; o.data.materials.append(LI); mm=o.modifiers.new('b','BEVEL'); mm.width=.05; mm.segments=4; bpy.ops.object.shade_smooth(); return o
    cil(.62,.7,-1.45); cil(.24,1.2,-2.1); cil(.4,.4,-2.75)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.62,minor_radius=.19,major_segments=128,minor_segments=32,location=(x,-2.75,z),rotation=(math.pi/2,0,0)); C.object.data.materials.append(LI); bpy.ops.object.shade_smooth()
    for k in range(5):
        a=math.pi/2+k*2*math.pi/5; bpy.ops.mesh.primitive_cylinder_add(radius=.125,depth=1.4,location=(x+math.cos(a)*.9,-2.75,z+math.sin(a)*.9),rotation=(0,math.pi/2-a,0),vertices=40); C.object.data.materials.append(LI); bpy.ops.object.shade_smooth()
registro(XV+4*W,5.0)
# ---------- parede e luz (iguais em todos os cards, para o cano emendar)
bpy.ops.mesh.primitive_plane_add(size=1,location=(27,4.2,7),rotation=(math.pi/2,0,0)); o=C.object; o.scale=(120,60,1)
m,t,b=novo('parede'); b.inputs['Base Color'].default_value=lin('#292c23'); b.inputs['Roughness'].default_value=.9; b.inputs['Specular IOR Level'].default_value=.1; relevo(t,b,ruido(t,14,4,.6),.05,.02); o.data.materials.append(m)
def luz(p,alvo,tx,ty,e,cor=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.shape='RECTANGLE'; l.size=tx; l.size_y=ty; l.energy=e; l.color=cor; q=bpy.data.objects.new('l',l); q.location=p; q.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler(); C.collection.objects.link(q)
luz((27,-13,25),(27,0,8),130,4,15500,(1,.965,.9))
luz((27,1.5,20),(27,0,9),130,1.2,7000,(1,1,.95))
luz((27,-1.5,17.5),(27,4.2,7.5),130,1.5,1500,(1,1,.92))
luz((27,-3,-9),(27,0,4),130,3,1500,(.93,1,.9))
for i in range(-1,7): luz((XV+W*i-6.2,-9,8),(XV+W*i,0,7),1.3,13,900,(1,.97,.92))
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.6,.5,1); w.node_tree.nodes['Background'].inputs[1].default_value=.09
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=H; co=bpy.data.objects.new('c',cam); co.rotation_euler=(math.pi/2,0,0); C.collection.objects.link(co); S.camera=co
S.render.engine='CYCLES'; S.cycles.samples=am; S.cycles.use_denoising=True; S.cycles.denoiser='OPENIMAGEDENOISE'; S.cycles.max_bounces=10; S.cycles.transmission_bounces=8; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.015; S.cycles.caustics_refractive=False; S.cycles.caustics_reflective=False
S.render.resolution_x=1080; S.render.resolution_y=1440; S.render.resolution_percentage=esc; S.render.image_settings.file_format='PNG'
S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.exposure=0
for i in quais:
    co.location=(W*(i-.5),-30,H/2); S.render.filepath=os.path.join(AQ,'img',('p' if esc<100 else 'cano')+str(i)+'.png'); bpy.ops.render.render(write_still=True)
