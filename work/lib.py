import bpy, bmesh, math, random, os, glob
from mathutils import Vector as V, Matrix, Euler, Quaternion
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RB=ROOT+'/rocketbox'
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.samples=48; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=2; c.transparent_max_bounces=8
    c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.sample_clamp_direct=0
    s.render.resolution_x=720; s.render.resolution_y=1280; s.render.use_persistent_data=True; s.render.fps=30; s.cycles.seed=7
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception: pass
    s.view_settings.exposure=.45
    return s
_M={}
def mat(name,col=(.8,.8,.8),rough=.5,metal=0,emit=None,es=0,coat=0,alpha=None):
    if name in _M:
        try: _M[name].name; return _M[name]
        except ReferenceError: pass
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if coat: b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.08
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=es
    if alpha is not None: b.inputs['Alpha'].default_value=alpha
    _M[name]=m; return m
def hexc(h):
    h=h.lstrip('#'); f=lambda c:(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)
    return tuple(f(int(h[i:i+2],16)/255) for i in (0,2,4))
def link(o,parent=None,coll=None):
    (coll or bpy.context.scene.collection).objects.link(o)
    if parent: o.parent=parent
    return o
def meshobj(name,vs,fs,m=None,parent=None,smooth=False,coll=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs],[],fs); me.validate(); me.update()
    o=bpy.data.objects.new(name,me)
    for x in (m if isinstance(m,(list,tuple)) else [m]):
        if x: me.materials.append(x)
    if smooth: me.shade_smooth()
    return link(o,parent,coll)
def bevel(o,w,seg=3):
    b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=.6; o.data.shade_smooth()
    return o
def plate(name,poly,y0,y1,m,parent=None,bev=.006):
    "poly: (x,z)列を y0..y1 に押し出す"
    n=len(poly); vs=[(x,y0,z) for x,z in poly]+[(x,y1,z) for x,z in poly]
    fs=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    o=meshobj(name,vs,fs,m,parent); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    if bev: bevel(o,bev)
    return o
def tube(name,pts,r,m,parent=None,smooth=True,radii=None,cyc=False,res=6,coll=None):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=res; cu.use_fill_caps=True
    sp=cu.splines.new('NURBS' if smooth and len(pts)>2 else 'POLY'); sp.points.add(len(pts)-1)
    for i,p in enumerate(pts):
        sp.points[i].co=(*p,1); sp.points[i].radius=radii[i] if radii else 1
    if sp.type=='NURBS': sp.use_endpoint_u=not cyc; sp.order_u=3; sp.resolution_u=8
    sp.use_cyclic_u=cyc
    if m: cu.materials.append(m)
    return link(bpy.data.objects.new(name,cu),parent,coll)
def box(name,c,s,m,parent=None,bev=0,rot=None,coll=None):
    x,y,z=[k/2 for k in s]
    o=meshobj(name,[(a*x,b*y,d*z) for d in(-1,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,parent,coll=coll)
    o.location=c
    if rot: o.rotation_euler=rot
    if bev: bevel(o,bev)
    return o
def cyl(name,a,b,r,m,parent=None,seg=24,r2=None,coll=None):
    a,b=V(a),V(b); d=b-a; q=d.to_track_quat('Z','Y'); r2=r if r2 is None else r2; L=d.length
    vs=[];fs=[]
    for k,(z,R) in enumerate(((0,r),(L,r2))):
        vs+=[tuple(a+q@V((R*math.cos(2*math.pi*i/seg),R*math.sin(2*math.pi*i/seg),z))) for i in range(seg)]
    fs=[(i,(i+1)%seg,(i+1)%seg+seg,i+seg) for i in range(seg)]+[tuple(range(seg-1,-1,-1)),tuple(range(seg,2*seg))]
    o=meshobj(name,vs,fs,m,parent,coll=coll); o.data.shade_smooth(); 
    e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=.7
    return o
def lathe(name,prof,m,parent=None,axis='Y',seg=48,center=(0,0,0),closed=True):
    "prof: (r,h) を軸まわりに回す"
    n=len(prof); vs=[];fs=[]
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,h in prof:
            p=(r*math.cos(a),h,r*math.sin(a)) if axis=='Y' else (r*math.cos(a),r*math.sin(a),h)
            vs.append(tuple(V(p)+V(center)))
    for i in range(seg):
        for j in range(n if closed else n-1):
            fs.append((i*n+j,((i+1)%seg)*n+j,((i+1)%seg)*n+(j+1)%n,i*n+(j+1)%n))
    o=meshobj(name,vs,fs,m,parent,smooth=True); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    return o
def empty(name,loc=(0,0,0),parent=None):
    o=bpy.data.objects.new(name,None); o.location=loc; return link(o,parent)
CAMS=[]; FOLLOW=[]; CARS=[]
def area(loc,target,size,power,col=(1,1,1),sy=None,vis=False):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.color=col; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=link(bpy.data.objects.new('a',l)); o.location=loc; o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=vis; o.visible_glossy=vis
    if CAMS: FOLLOW.append(o)
    return o
def point(loc,power,col=(1,.8,.6),r=.1):
    l=bpy.data.lights.new('p','POINT'); l.energy=power; l.color=col; l.shadow_soft_size=r; o=link(bpy.data.objects.new('p',l)); o.location=loc; return o
def camera(loc,target,lens=28,roll=0,dof=None,f=2.8):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.clip_end=60000; c.clip_start=.05
    o=link(bpy.data.objects.new('c',c)); o.location=loc; q=(V(target)-V(loc)).to_track_quat('-Z','Y'); o.rotation_euler=(q@Quaternion((0,0,1),roll)).to_euler()
    CAMS.append(dict(o=o,loc=V(loc),target=V(target),lens=lens))
    if dof: c.dof.use_dof=True; c.dof.focus_distance=dof; c.dof.aperture_fstop=f
    bpy.context.scene.camera=o; return o
def render(path,samples=None,pct=100):
    s=bpy.context.scene
    if samples: s.cycles.samples=samples
    s.render.resolution_percentage=pct; s.render.filepath=path; bpy.ops.render.render(write_still=True)
