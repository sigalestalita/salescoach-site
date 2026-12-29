"""Cena no Cycles: corda de 3 pernas com fiapos, papel impresso e luz rasante."""
import bpy, numpy as np, math, os
def lin(h): 
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]+[1]
LIMA,TINTA,OSSO=lin('#dffb62'),lin('#10120e'),lin('#f3f4ee')
def limpa(): bpy.ops.wm.read_factory_settings(use_empty=True)
def suaviza(P,passo):
    P=np.asarray(P,float)
    for _ in range(3): P[1:-1]=.25*P[:-2]+.5*P[1:-1]+.25*P[2:]
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=max(8,int(round(s[-1]/passo))); t=np.linspace(0,s[-1],n)
    Q=np.empty((n,3)); k=np.clip(np.searchsorted(s,t,side='right')-1,0,len(P)-2); u=((t-s[k])/np.maximum(s[k+1]-s[k],1e-9))[:,None]
    A=P[np.maximum(k-1,0)];B=P[k];C=P[k+1];D=P[np.minimum(k+2,len(P)-1)]
    Q=.5*(2*B+(C-A)*u+(2*A-5*B+4*C-D)*u*u+(3*B-A-3*C+D)*u**3); return Q,t
def quadro(Q):
    T=np.gradient(Q,axis=0); T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9); N=np.empty_like(Q)
    v=np.array([0,0,1.]); 
    if abs(T[0]@v)>.9: v=np.array([0,1.,0])
    for i in range(len(Q)): v=v-T[i]*(T[i]@v); v/=max(np.linalg.norm(v),1e-9); N[i]=v
    return T,N,np.cross(T,N)
def corda_malha(P,R,s0=0,passo=None,lados=14,torcao=2.6,fiapos=150,semente=1):
    """s0: desloca o material ao longo do fio (a corda corre sem a trama escorregar)."""
    Q,t=suaviza(P,passo or R*.22); T,N,B=quadro(Q); m=t+s0; fase=m*torcao/R*.42
    vs=[];uv=[];fs=[];n=len(Q);a=np.linspace(0,2*np.pi,lados,endpoint=False); base=0
    for k in range(3):
        f=fase+k*2*np.pi/3; e=np.cos(f)[:,None]*N+np.sin(f)[:,None]*B; r1=R*.50; r2=R*.56; c=Q+e*r1
        e2=-np.sin(f)[:,None]*N+np.cos(f)[:,None]*B
        V=c[:,None]+r2*(np.cos(a)[None,:,None]*e[:,None]+np.sin(a)[None,:,None]*e2[:,None]); vs.append(V.reshape(-1,3))
        U=np.stack(np.broadcast_arrays(m[:,None]/R,a[None]/(2*np.pi)+k*.37),-1).reshape(-1,2); uv.append(U)
        i=np.arange(n-1)[:,None]*lados; j=np.arange(lados)[None]; j2=(j+1)%lados
        fs.append((np.stack([i+j,i+j2,i+lados+j2,i+lados+j],-1).reshape(-1,4))+base); base+=n*lados
    V=np.vstack(vs);F=np.vstack(fs);U=np.vstack(uv); me=bpy.data.meshes.new('corda')
    me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype('f').ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype('i').ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i')); me.polygons.foreach_set('loop_total',np.full(len(F),4,'i'))
    me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(calc_edges=True)
    at=me.attributes.new('fio','FLOAT2','POINT'); at.data.foreach_set('vector',U.astype('f').ravel())
    o=bpy.data.objects.new('corda',me); bpy.context.collection.objects.link(o)
    # fiapos presos ao material: mesma semente por trecho, então não piscam
    if fiapos:
        c0=int(np.floor(m[0]/R)); c1=int(np.ceil(m[-1]/R)); pts=[]
        dens=max(1,int(fiapos*1))
        for c in range(c0,c1):
            r=np.random.default_rng(abs(c)*7919+semente+(1 if c<0 else 0)); u=(c+r.random(dens))*R; an=r.uniform(0,6.283,dens); L=R*(.10+.42*r.random(dens)**2.6); k=r.normal(0,1,(dens,3)); g=r.uniform(-1,1,dens)
            ok=(u>m[0])&(u<m[-1]); pts.append(np.c_[u,an,L,k,g][ok])
        H=np.vstack(pts); i=np.clip(np.searchsorted(m,H[:,0]),1,n-1); an=H[:,1]; ph=(an-fase[i]); lob=R*(.50*np.maximum(np.cos(((ph+np.pi/3)%(2*np.pi/3))-np.pi/3),0)+.52)
        d=np.cos(an)[:,None]*N[i]+np.sin(an)[:,None]*B[i]; p0=Q[i]+d*lob[:,None]*.96; L=H[:,2:3]
        p1=p0+L*(.45*d+.75*H[:,6:7]*T[i]+.18*H[:,3:6]); p2=p1+L*(.30*d+.55*H[:,6:7]*T[i]+.38*H[:,3:6]); p2[:,2]=np.maximum(p2[:,2],.004);p1[:,2]=np.maximum(p1[:,2],.004)
        hc=bpy.data.hair_curves.new('fiapos'); hc.add_curves([3]*len(p0)); hc.attributes['position'].data.foreach_set('vector',np.stack([p0,p1,p2],1).astype('f').ravel())
        ra=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',np.tile(np.array([1,.8,.25],'f')*R*.0062,len(p0)))
        h=bpy.data.objects.new('fiapos',hc); bpy.context.collection.objects.link(h)
    else: h=None
    return o,h
def no(nt,tipo,**k):
    n=nt.nodes.new(tipo)
    for a,b in k.items():
        if a.startswith('i_'): n.inputs[int(a[2:]) if a[2:].isdigit() else a[2:].replace('_',' ')].default_value=b
        else: setattr(n,a,b)
    return n
def mat_corda(cor=LIMA,nome='lima'):
    m=bpy.data.materials.get(nome)
    if m: return m
    m=bpy.data.materials.new(nome); m.use_nodes=True; nt=m.node_tree; p=nt.nodes['Principled BSDF']; L=nt.links.new
    a=no(nt,'ShaderNodeAttribute',attribute_name='fio'); sp=no(nt,'ShaderNodeSeparateXYZ'); L(a.outputs['Vector'],sp.inputs[0])
    # fios finos dentro de cada perna, em diagonal
    m1=no(nt,'ShaderNodeMath',operation='MULTIPLY',i_1=1.0); L(sp.outputs[0],m1.inputs[0]); m2=no(nt,'ShaderNodeMath',operation='MULTIPLY',i_1=11.0); L(sp.outputs[1],m2.inputs[0])
    ad=no(nt,'ShaderNodeMath',operation='SUBTRACT'); L(m2.outputs[0],ad.inputs[0]); L(m1.outputs[0],ad.inputs[1])
    ns=no(nt,'ShaderNodeTexNoise',i_Scale=1.0,i_Detail=3.0); mp=no(nt,'ShaderNodeVectorMath',operation='MULTIPLY',i_1=(2.2,26,1)); L(a.outputs['Vector'],mp.inputs[0]); L(mp.outputs[0],ns.inputs['Vector'])
    a2=no(nt,'ShaderNodeMath',operation='MULTIPLY_ADD',i_1=.9); L(ns.outputs[0],a2.inputs[0]); L(ad.outputs[0],a2.inputs[2])
    si=no(nt,'ShaderNodeMath',operation='SINE'); x=no(nt,'ShaderNodeMath',operation='MULTIPLY',i_1=6.2832); L(a2.outputs[0],x.inputs[0]); L(x.outputs[0],si.inputs[0])
    h=no(nt,'ShaderNodeMapRange',i_1=-1.0,i_2=1.0); L(si.outputs[0],h.inputs[0])
    b=no(nt,'ShaderNodeBump',i_Strength=.75,i_Distance=.02); L(h.outputs[0],b.inputs['Height']); L(b.outputs[0],p.inputs['Normal'])
    mx=no(nt,'ShaderNodeMix',data_type='RGBA'); mx.inputs[6].default_value=[cor[0]*.74,cor[1]*.66,cor[2]*.42,1]; mx.inputs[7].default_value=cor; L(h.outputs[0],mx.inputs[0]); L(mx.outputs[2],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=.8; p.inputs['Specular IOR Level'].default_value=.25; p.inputs['Sheen Weight'].default_value=.08; p.inputs['Sheen Roughness'].default_value=.4; p.inputs['Subsurface Weight'].default_value=0
    return m
def papel(img,escuro,W=9.,H=16.,esc=6):
    """Mesa de papel com o texto impresso (imagem com alfa) no retângulo do quadro."""
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; o.scale=(W*esc,H*esc,1); m=bpy.data.materials.new('papel'); m.use_nodes=True; nt=m.node_tree; p=nt.nodes['Principled BSDF']; L=nt.links.new
    tc=no(nt,'ShaderNodeTexCoord'); g=no(nt,'ShaderNodeNewGeometry'); n1=no(nt,'ShaderNodeTexNoise',i_Scale=26.,i_Detail=8.,i_Roughness=.72); L(g.outputs['Position'],n1.inputs['Vector'])
    n2=no(nt,'ShaderNodeTexNoise',i_Scale=1.1,i_Detail=3.); L(g.outputs['Position'],n2.inputs['Vector'])
    b=no(nt,'ShaderNodeBump',i_Strength=.22 if not escuro else .35,i_Distance=.03); L(n1.outputs[0],b.inputs['Height']); L(b.outputs[0],p.inputs['Normal'])
    base=[.0105,.0118,.0092,1] if escuro else [.80,.805,.77,1]; alto=[c*1.5 for c in base[:3]]+[1] if escuro else [.86,.865,.835,1]
    mx=no(nt,'ShaderNodeMix',data_type='RGBA'); mx.inputs[6].default_value=base; mx.inputs[7].default_value=alto; L(n2.outputs[0],mx.inputs[0]); cor=mx.outputs[2]
    if img:
        ma=no(nt,'ShaderNodeMapping'); ma.inputs['Location'].default_value=(.5,.5,0); ma.inputs['Scale'].default_value=(1/W,1/H,1); L(g.outputs['Position'],ma.inputs[0])
        t=no(nt,'ShaderNodeTexImage',extension='CLIP',interpolation='Cubic'); t.image=bpy.data.images.load(img); L(ma.outputs[0],t.inputs[0])
        # tinta de impressão: borda levemente irregular do papel
        ink=no(nt,'ShaderNodeMix',data_type='RGBA'); L(t.outputs['Alpha'],ink.inputs[0]); L(cor,ink.inputs[6]); L(t.outputs['Color'],ink.inputs[7]); cor=ink.outputs[2]
    L(cor,p.inputs['Base Color']); p.inputs['Roughness'].default_value=.9; p.inputs['Specular IOR Level'].default_value=.12; o.data.materials.append(m); return o
def luz(escuro):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.95,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.16 if escuro else .43
    def area(loc,alvo,tam,e,cor):
        l=bpy.data.lights.new('a','AREA'); l.shape='DISK'; l.size=tam; l.energy=e; l.color=cor; o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc
        d=np.array(alvo)-np.array(loc); from mathutils import Vector; o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler(); return o
    area((-18.2,15.4,16.8),(0,0,0),4.4,14500 if escuro else 7300,(1,.965,.91)); 
    if escuro: area((9,-10,7),(0,0,0),5,900,(.86,.93,1))
def camera(pos,alvo,lente=70,foco=None,f=None,rolo=0):
    from mathutils import Vector
    c=bpy.data.cameras.new('c'); c.lens=lente; c.sensor_fit='VERTICAL'; c.sensor_height=36; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=pos
    q=(Vector(alvo)-Vector(pos)).to_track_quat('-Z','Y'); o.rotation_euler=q.to_euler(); 
    if rolo: o.rotation_euler.rotate_axis('Z',rolo)
    if f: c.dof.use_dof=True; c.dof.focus_distance=(Vector(foco or alvo)-Vector(pos)).length; c.dof.aperture_fstop=f; c.dof.aperture_blades=0
    bpy.context.scene.camera=o; return o
def render(arq,esc=100,amostras=32,larg=1080,alt=1920,caixa=None):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=amostras; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.05; s.render.use_persistent_data=False; s.cycles.denoising_prefilter='NONE'; s.cycles.denoising_quality=os.environ.get('DQ','FAST'); s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('TH','4')); s.cycles.debug_use_spatial_splits=False; s.render.image_settings.compression=5; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'
    s.cycles.max_bounces=3; s.cycles.diffuse_bounces=1; s.cycles.caustics_reflective=s.cycles.caustics_refractive=False; s.cycles_curves.shape='RIBBONS'
    s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=larg,alt,esc; s.view_settings.view_transform='Standard'; s.render.image_settings.file_format='PNG'; s.render.filepath=arq
    if caixa: s.render.use_border=s.render.use_crop_to_border=True; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=caixa
    bpy.ops.render.render(write_still=True)
