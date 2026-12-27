from lib import *
import json
TX=ROOT+'/assets/tx/'; LEDK=.32; FONT='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
class G:
    "ノードを式のように書くための小道具"
    def __init__(s,name):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']
    def n(s,ty,**k):
        x=s.t.nodes.new(ty)
        for a,v in k.items(): setattr(x,a,v)
        return x
    def put(s,sock,v):
        if hasattr(v,'node'): s.t.links.new(v,sock)
        else: sock.default_value=v
    def m2(s,op,a,b=0,c=0):
        x=s.n('ShaderNodeMath',operation=op); s.put(x.inputs[0],a); s.put(x.inputs[1],b); s.put(x.inputs[2],c); return x.outputs[0]
    def mix(s,f,a,b):
        x=s.n('ShaderNodeMix',data_type='RGBA'); s.put(x.inputs[0],f)
        for i,v in((6,a),(7,b)): s.put(x.inputs[i],v if hasattr(v,'node') else (*v,1)[:4])
        return x.outputs[2]
    def wn(s,*v):
        c=s.n('ShaderNodeCombineXYZ'); [s.put(c.inputs[i],q) for i,q in enumerate(v)]; w=s.n('ShaderNodeTexWhiteNoise',noise_dimensions='3D'); s.t.links.new(c.outputs[0],w.inputs[0]); return w.outputs[0]
    def set(s,k,v): s.put(s.b.inputs[k],v)
def world(top=(.012,.032,.125),hor=(.17,.13,.24),strength=1.,low=(.10,.085,.16)):
    s=bpy.context.scene; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; t=w.node_tree; bg=t.nodes['Background']
    tc=t.nodes.new('ShaderNodeTexCoord'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); r=t.nodes.new('ShaderNodeValToRGB'); t.links.new(tc.outputs['Generated'],sp.inputs[0]); t.links.new(sp.outputs[2],r.inputs[0]); t.links.new(r.outputs[0],bg.inputs[0])
    e=r.color_ramp.elements; e[0].position=0; e[0].color=(*hor,1); e[1].position=.75; e[1].color=(*top,1)
    x=e.new(.12); x.color=tuple(hor[i]*.62+top[i]*.5 for i in range(3))+(1,); x=e.new(.35); x.color=tuple(hor[i]*.12+top[i]*1.0 for i in range(3))+(1,)
    bg.inputs[1].default_value=strength
def haze(d=2500,col=(.13,.105,.2),pw=1.):
    "遠景のかすみ：コンポジットではなく材質側で使う距離と色"
    G.hz=(d,col)
    G.hp=pw
G.hz=None; G.hp=1.
def finish(g):
    if G.hz:
        d,c=G.hz; cd=g.n('ShaderNodeCameraData'); f=g.m2('SUBTRACT',1,g.m2('EXPONENT',g.m2('MULTIPLY',g.m2('POWER',g.m2('DIVIDE',cd.outputs[2],d),G.hp),-1)))
        em=g.n('ShaderNodeEmission'); em.inputs[0].default_value=(*c,1); mx=g.n('ShaderNodeMixShader'); lp=g.n('ShaderNodeLightPath'); g.put(mx.inputs[0],g.m2('MULTIPLY',f,lp.outputs[0]))
        out=[n for n in g.t.nodes if n.type=='OUTPUT_MATERIAL'][0]; g.t.links.new(g.b.outputs[0],mx.inputs[1]); g.t.links.new(em.outputs[0],mx.inputs[2]); g.t.links.new(mx.outputs[0],out.inputs[0])
    g.m.cycles.emission_sampling='NONE'; return g.m
def facade(name='fac',pal=None,lit=.42,cell=(2.6,3.6),shop=1.,power=1.6,warm=(1,.74,.42),cool=(.75,.86,1),coolf=.35,glassy=.35,win=(.12,.26,.88)):
    g=G(name); uv=g.n('ShaderNodeUVMap',uv_map='UV'); sp=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(uv.outputs[0],sp.inputs[0]); at=g.n('ShaderNodeAttribute',attribute_name='bid'); bid=at.outputs['Fac']
    u,v=sp.outputs[0],sp.outputs[1]; r1=g.wn(bid,1.3,7.); r2=g.wn(bid,5.1,2.); r3=g.wn(bid,9.7,4.)
    cw=g.m2('MULTIPLY',g.m2('ADD',.75,g.m2('MULTIPLY',r1,.9)),cell[0]); a=g.m2('DIVIDE',u,cw); b=g.m2('DIVIDE',v,cell[1])
    cu,cv=g.m2('FLOOR',a),g.m2('FLOOR',b); fu,fv=g.m2('FRACT',a),g.m2('FRACT',b)
    ed=g.m2('MULTIPLY',g.m2('GREATER_THAN',r2,glassy),win[0]) # 一部はガラス張りの連続窓
    ed=g.m2('ADD',ed,.03)
    wu=g.m2('MULTIPLY',g.m2('GREATER_THAN',fu,ed),g.m2('LESS_THAN',fu,g.m2('SUBTRACT',1,ed))); wv=g.m2('MULTIPLY',g.m2('GREATER_THAN',fv,win[1]),g.m2('LESS_THAN',fv,win[2]))
    mul=g.m2('LESS_THAN',g.m2('ABSOLUTE',g.m2('SUBTRACT',fu,.5)),.018); W=g.m2('MULTIPLY',g.m2('MULTIPLY',wu,wv),g.m2('SUBTRACT',1,mul))
    n1=g.wn(cu,cv,bid); fl=g.wn(g.m2('FLOOR',g.m2('DIVIDE',cu,5)),cv,g.m2('ADD',bid,3.3)); on=g.m2('LESS_THAN',g.m2('ADD',g.m2('MULTIPLY',n1,.45),g.m2('MULTIPLY',fl,.55)),g.m2('ADD',lit*.55,g.m2('MULTIPLY',r3,lit*.7)))
    n2=g.wn(cu,cv,g.m2('ADD',bid,8.8)); col=g.mix(g.m2('LESS_THAN',g.m2('ADD',g.m2('MULTIPLY',n2,.3),g.m2('MULTIPLY',r1,.7)),coolf),warm,cool)
    fx=g.wn(g.m2('FLOOR',g.m2('MULTIPLY',u,2.2)),g.m2('FLOOR',g.m2('MULTIPLY',v,1.7)),bid); top=g.m2('GREATER_THAN',fv,g.m2('SUBTRACT',win[2],.16)); cur=g.m2('LESS_THAN',fu,g.m2('MULTIPLY',g.wn(cu,cv,g.m2('ADD',bid,1.9)),.55))
    grad=g.m2('ADD',g.m2('MULTIPLY',top,.75),g.m2('ADD',.18,g.m2('MULTIPLY',g.m2('SUBTRACT',1,top),g.m2('ADD',g.m2('MULTIPLY',fx,.38),g.m2('MULTIPLY',cur,.3))))); no=g.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.3; g.t.links.new(uv.outputs[0],no.inputs['Vector']); inten=g.m2('MULTIPLY',g.m2('MULTIPLY',grad,g.m2('ADD',.45,g.m2('MULTIPLY',n2,.9))),1.15)
    sh=g.m2('LESS_THAN',v,cell[1]+.4); gf=g.m2('LESS_THAN',v,cell[1]+.2)
    E=g.m2('MULTIPLY',g.m2('MULTIPLY',g.m2('MULTIPLY',W,on),inten),power); fus=g.m2('FRACT',g.m2('DIVIDE',u,1.6)); sw=g.m2('MULTIPLY',g.m2('MULTIPLY',g.m2('GREATER_THAN',fus,.05),g.m2('GREATER_THAN',v,.35)),g.m2('LESS_THAN',v,3.05))
    su=g.m2('FLOOR',g.m2('DIVIDE',u,4.8)); sb=g.wn(su,2.,bid); it=g.wn(g.m2('FLOOR',g.m2('MULTIPLY',u,3.1)),g.m2('FLOOR',g.m2('MULTIPLY',v,2.6)),bid); lowr=g.m2('LESS_THAN',v,1.9); sE=g.m2('MULTIPLY',g.m2('MULTIPLY',sw,g.m2('ADD',g.m2('MULTIPLY',g.m2('GREATER_THAN',v,2.7),.9),g.m2('ADD',.12,g.m2('MULTIPLY',g.m2('ADD',.25,g.m2('MULTIPLY',sb,.75)),g.m2('SUBTRACT',.85,g.m2('MULTIPLY',lowr,g.m2('MULTIPLY',it,.75))))))),shop*.75); 
    e=g.m2('ADD',g.m2('MULTIPLY',E,g.m2('SUBTRACT',1,gf)),g.m2('MULTIPLY',sE,gf))
    ramp=g.n('ShaderNodeValToRGB'); ramp.color_ramp.interpolation='CONSTANT'; pal=pal or [(.33,.31,.29),(.16,.09,.065),(.42,.40,.37),(.12,.13,.15),(.25,.2,.15),(.5,.48,.45),(.2,.21,.23),(.3,.17,.12)]
    el=ramp.color_ramp.elements; el[0].color=(*pal[0],1); el[1].position=1/len(pal); el[1].color=(*pal[1],1)
    for i in range(2,len(pal)): el.new(i/len(pal)).color=(*pal[i],1)
    g.put(ramp.inputs[0],r2); slab=g.m2('LESS_THAN',fv,.05); base=g.mix(g.m2('MULTIPLY',slab,.35),ramp.outputs[0],(.02,.02,.02))
    glass=g.m2('MAXIMUM',g.m2('MULTIPLY',W,g.m2('SUBTRACT',1,gf)),g.m2('MULTIPLY',sw,gf))
    g.set('Base Color',g.mix(glass,base,(.02,.03,.045))); g.set('Roughness',g.m2('SUBTRACT',.7,g.m2('MULTIPLY',glass,.6))); g.set('Emission Color',g.mix(gf,col,g.mix(sb,(1,.62,.3),(1,.92,.8)))); g.set('Emission Strength',e)
    bp=g.n('ShaderNodeBump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.15; g.put(bp.inputs['Height'],g.m2('SUBTRACT',1,glass)); g.t.links.new(bp.outputs[0],g.b.inputs['Normal'])
    return finish(g)
def ptex(name,tex,scale,wet=.0,tint=(1,1,1),rough=None,bump=.6,puddle=.28,sc=1.,dark=.55):
    "写真質感。wet>0 で水たまりと濡れ"
    g=G(name); tc=g.n('ShaderNodeTexCoord'); mp=g.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/scale,)*3; g.t.links.new(tc.outputs['Object'],mp.inputs[0])
    def im(f,nc=False):
        x=g.n('ShaderNodeTexImage'); x.image=bpy.data.images.load(TX+f,check_existing=True); x.projection='FLAT'
        if nc: x.image.colorspace_settings.name='Non-Color'
        g.t.links.new(mp.outputs[0],x.inputs[0]); return x.outputs[0]
    c=im(tex+'_diff.jpg'); n=im(tex+'_nor_gl.jpg',1); r=im(tex+'_rough.jpg',1)
    big=g.n('ShaderNodeTexNoise'); big.inputs['Scale'].default_value=.18*sc; big.inputs['Detail'].default_value=5; big.inputs['Roughness'].default_value=.55; g.t.links.new(tc.outputs['Object'],big.inputs['Vector'])
    mr=g.n('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; g.put(mr.inputs[0],big.outputs[0]); mr.inputs[1].default_value=.62-puddle*.5; mr.inputs[2].default_value=.70-puddle*.35; pd=g.m2('MULTIPLY',mr.outputs[0],1 if wet else 0)
    tn=g.n('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); tn.inputs[0].default_value=1; g.t.links.new(c,tn.inputs[6]); tn.inputs[7].default_value=(*tint,1)
    base=tn.outputs[2]
    if wet: base=g.mix(g.m2('ADD',.25,g.m2('MULTIPLY',pd,.6)),base,tuple(.035*t for t in tint))
    g.set('Base Color',base)
    R=g.m2('ADD',g.m2('MULTIPLY',r,.55 if not wet else .42),.12 if not wet else .06); 
    if wet: R=g.m2('ADD',g.m2('MULTIPLY',R,g.m2('SUBTRACT',1,pd)),g.m2('MULTIPLY',pd,.045))
    g.set('Roughness',R if rough is None else rough)
    nm=g.n('ShaderNodeNormalMap'); g.t.links.new(n,nm.inputs['Color']); g.put(nm.inputs['Strength'],g.m2('MULTIPLY',bump,g.m2('SUBTRACT',1,g.m2('MULTIPLY',pd,.93)))); g.t.links.new(nm.outputs[0],g.b.inputs['Normal'])
    g.set('Specular IOR Level',.6 if wet else .4)
    return finish(g)
def hmat(name,col,rough=.8):
    "かすみ付きの単色（遠景用）"
    g=G(name); no=g.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.12; no.inputs['Detail'].default_value=6; tc=g.n('ShaderNodeTexCoord'); g.t.links.new(tc.outputs['Object'],no.inputs['Vector']); g.set('Base Color',g.mix(no.outputs[0],tuple(c*.55 for c in col),tuple(c*1.45 for c in col))); g.set('Roughness',rough); return finish(g)
# ---------- OSM ----------
class OSM:
    def __init__(s,f,lat,lon,rot=0):
        s.d=json.load(open(f'{ROOT}/osm/{f}.json'))['elements']; s.la,s.lo=lat,lon; s.k=111320*math.cos(math.radians(lat)); a=math.radians(rot); s.c,s.s=math.cos(a),math.sin(a)
    def xy(s,la,lo):
        x,y=(lo-s.lo)*s.k,(la-s.la)*110950; return (x*s.c-y*s.s,x*s.s+y*s.c)
    def geom(s,e): return [s.xy(p['lat'],p['lon']) for p in e.get('geometry',[]) if p]
    def polys(s,key,val=None):
        for e in s.d:
            t=e.get('tags',{})
            if key not in t or (val and t[key]!=val): continue
            if e['type']=='way': g=s.geom(e); 
            if e['type']=='way':
                if len(g)>3 and (V(g[0])-V(g[-1])).length<.01: yield t,g[:-1],e['id']
            elif e['type']=='relation':
                segs=[[s.xy(p['lat'],p['lon']) for p in m['geometry'] if p] for m in e.get('members',[]) if m.get('role')=='outer' and m.get('geometry')]
                while segs:
                    r=segs.pop(0); ok=True
                    while ok and (V(r[0])-V(r[-1])).length>.05:
                        ok=False
                        for i,q in enumerate(segs):
                            if (V(q[0])-V(r[-1])).length<.05: r+=q[1:]; segs.pop(i); ok=True; break
                            if (V(q[-1])-V(r[-1])).length<.05: r+=q[::-1][1:]; segs.pop(i); ok=True; break
                    if len(r)>3: yield t,r[:-1],e['id']
    def roads(s,kinds=None):
        for e in s.d:
            t=e.get('tags',{})
            if e['type']=='way' and 'highway' in t and (not kinds or t['highway'] in kinds): yield t,s.geom(e)
def area2(p): return sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))/2
def height(t,p,i,default=None):
    def f(x):
        try: return float(str(x).replace('m','').split(';')[0])
        except Exception: return None
    h=f(t.get('height')); 
    if h: return h
    l=f(t.get('building:levels')); 
    if l: return l*3.6+1.5
    random.seed(i); a=abs(area2(p)); 
    if default: return default(a)
    return random.choice([7,10,13,16,20]) if a<200 else random.choice([14,20,28,34]) if a<1500 else random.choice([22,30,42])
def buildings(polys,mats,roofm,name='bld',skip=None,hfun=None,parapet=True):
    "polys: (tags,poly,id)。1メッシュにまとめ、壁のUVはメートル"
    vs=[];fs=[];uv=[];bid=[];mi=[]
    for t,p,i in polys:
        if skip and skip(t,p,i): continue
        if area2(p)<0: p=p[::-1]
        h=(hfun or height)(t,p,i); mh=0
        try: mh=float(str(t.get('min_height',0)).replace('m',''))
        except Exception: pass
        b=len(vs); n=len(p); vs+=[(x,y,mh) for x,y in p]+[(x,y,h) for x,y in p]; r=(i*7919%99991)/9999.; u=0; k=i%len(mats)
        for j in range(n):
            q=(j+1)%n; L=math.hypot(p[q][0]-p[j][0],p[q][1]-p[j][1]); fs.append((b+j,b+q,b+n+q,b+n+j)); uv+=[(u,mh),(u+L,mh),(u+L,h),(u,h)]; u+=L; bid.append(r); mi.append(k)
        fs.append(tuple(range(b+n,b+2*n))); uv+=[(0,0)]*n; bid.append(r); mi.append(len(mats))
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); l=me.uv_layers.new(name='UV'); l.data.foreach_set('uv',[c for q in uv for c in q]); a=me.attributes.new('bid','FLOAT','FACE'); a.data.foreach_set('value',bid)
    for m in list(mats)+[roofm]: me.materials.append(m)
    me.polygons.foreach_set('material_index',mi); me.update(); return link(bpy.data.objects.new(name,me))
def rooftop(polys,m,hfun=None,seed=1,maxd=250,skip=None,c=(0,0)):
    random.seed(seed); vs=[];fs=[]
    for t,p,i in polys:
        if skip and skip(t,p,i): continue
        cx=sum(q[0] for q in p)/len(p); cy=sum(q[1] for q in p)/len(p)
        if math.hypot(cx-c[0],cy-c[1])>maxd: continue
        h=(hfun or height)(t,p,i); random.seed(i); s=min(6,math.sqrt(abs(area2(p)))*.3)
        for k in range(3):
            x,y=cx+random.uniform(-s,s),cy+random.uniform(-s,s); a,b,z=random.uniform(.25,.6)*s,random.uniform(.25,.6)*s,random.uniform(1,3.5); n=len(vs)
            vs+=[(x+q*a,y+w*b,h+e*z) for e in(0,1) for q,w in((-1,-1),(1,-1),(1,1),(-1,1))]; fs+=[(n+4,n+5,n+6,n+7)]+[(n+j,n+(j+1)%4,n+4+(j+1)%4,n+4+j) for j in range(4)]
    return meshobj('rooftop',vs,fs,m)
def poly_flat(name,p,z,m,h=0):
    if area2(p)<0: p=p[::-1]
    n=len(p)
    if not h: return meshobj(name,[(x,y,z) for x,y in p],[tuple(range(n))],m)
    return meshobj(name,[(x,y,z) for x,y in p]+[(x,y,z+h) for x,y in p],[tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m)
def ribbon(name,pts,w,z,m,off=0):
    vs=[];fs=[]; n=len(pts)
    for i in range(n):
        a=V(pts[max(0,i-1)]);b=V(pts[min(n-1,i+1)]); d=(b-a); d=d.normalized() if d.length>1e-6 else V((1,0)); nn=V((-d.y,d.x)); p=V(pts[i]); vs+=[(*(p+nn*(off-w/2)),z),(*(p+nn*(off+w/2)),z)]
    fs=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]; return vs,fs
def ribbons(name,L,z,m):
    vs=[];fs=[]
    for k,(p,w,o) in enumerate(L):
        a,b=ribbon('',p,w,z+(k%7)*.0008,None,o); n=len(vs); vs+=a; fs+=[tuple(i+n for i in f) for f in b]
    o=meshobj(name,vs,fs,m); bm=bmesh.new(); bm.from_mesh(o.data)
    for f in bm.faces:
        f.normal_update()
        if f.normal.z<0: f.normal_flip()
    bm.to_mesh(o.data); bm.free(); return o
RW={'motorway':16,'trunk':16,'primary':16,'secondary':12,'tertiary':9,'unclassified':6,'residential':5,'service':4,'living_street':5,'pedestrian':6}
def rects(name,L,z,m):
    "L: (cx,cy,w,h,rot)"
    vs=[];fs=[]
    for cx,cy,w,h,r in L:
        n=len(vs); c,s=math.cos(r),math.sin(r); vs+=[(cx+x*c-y*s,cy+x*s+y*c,z) for x,y in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))]; fs.append((n,n+1,n+2,n+3))
    return meshobj(name,vs,fs,m)
# ---------- 小物 ----------
def tree(loc,h=9,seed=0,m=None,leds=None,ledm=None,spread=.55,depth=5,trunk=.16,ledn=900,leds_r=.02,size=1,trunkled=0):
    R=random.Random(seed); S=[]; 
    def grow(p,d,L,r,k):
        q=p; seg=[(p.copy(),r)]
        for i in range(4):
            d=(d+V((R.uniform(-.1,.1),R.uniform(-.1,.1),R.uniform(-.02,.08)))).normalized(); q=q+d*L/4; seg.append((q.copy(),r*(1-.32*(i+1)/4)))
        S.append((seg,k))
        if k<depth:
            for j in range(R.choice([2,3]) if k else 5):
                a=R.uniform(0,6.283); t=(V((math.cos(a),math.sin(a),0)) if k==0 else V((R.gauss(0,1),R.gauss(0,1),R.gauss(.2,.6)))).normalized(); st=seg[R.choice([2,3,4])] if (k or j) else seg[-1]
                if k==0: st=seg[R.choice([3,4,4])]
                nd=(d*(1-spread*.75)+t*spread+V((0,0,.18))).normalized(); grow(st[0],nd,L*R.uniform(.55,.8),st[1]*.62,k+1)
    grow(V((0,0,0)),V((0,0,1)),h*.4,trunk,0); vs=[];fs=[]
    for seg,k in S:
        ns=8 if k<2 else 5 if k<4 else 3; b=len(vs)
        for i,(p,r) in enumerate(seg):
            d=(seg[min(i+1,4)][0]-seg[max(i-1,0)][0]).normalized(); q=d.to_track_quat('Z','Y'); vs+=[tuple(p+q@V((r*math.cos(2*math.pi*j/ns),r*math.sin(2*math.pi*j/ns),0))) for j in range(ns)]
        for i in range(4): fs+=[(b+i*ns+j,b+i*ns+(j+1)%ns,b+(i+1)*ns+(j+1)%ns,b+(i+1)*ns+j) for j in range(ns)]
    o=meshobj('tree',vs,fs,m or mat('bark',(.09,.07,.055),.85),smooth=True); o.location=loc; o.scale=(size,)*3; out=[o]
    if leds:
        v2=[];f2=[]; A=[(s,k) for s,k in S if k>=(1 if not trunkled else 0)]
        mi=[]
        for i in range(ledn):
            s,k=R.choice(A); j=R.randrange(4); p=s[j][0].lerp(s[j+1][0],R.random()); r=s[j][1]; p=p+V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*(r+(.02 if k<2 else .12*R.random())); n=len(v2); z=leds_r*R.uniform(.7,1.3)
            v2+=[tuple(p+V(q)*z) for q in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; f2+=[(n+4,n,n+2),(n+4,n+2,n+1),(n+4,n+1,n+3),(n+4,n+3,n),(n+5,n+2,n),(n+5,n+1,n+2),(n+5,n+3,n+1),(n+5,n,n+3)]; mi+=[R.randrange(len(leds))]*8
        l=meshobj('leds',v2,f2,list(leds)); l.data.polygons.foreach_set('material_index',mi); l.location=loc; l.scale=(size,)*3; out.append(l)
    return out
def led(name,col,e=14):
    e=e*LEDK
    m=mat(name,(0,0,0),1,emit=col,es=e); m.cycles.emission_sampling='NONE'; return m
def lamp(loc,h=6.5,arm=1.2,rot=0,power=220,col=(1,.86,.68),light=True,globe=.17,style='arm'):
    r=empty('lamp',loc); r.rotation_euler.z=rot; m=mat('pole',(.05,.055,.06),.4,.6); cyl('p',(0,0,0),(0,0,h-.6),.07,m,r,r2=.045)
    e=led('lampglow',(1,.9,.75),22)
    if style=='arm':
        tube('a',[(0,0,h-.7),(.05,0,h-.15),(arm*.5,0,h),(arm,0,h)],.035,m,r); p=(arm,0,h-.12)
    else: p=(0,0,h-.4)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=globe,segments=20,ring_count=12); o=bpy.context.object; o.data.materials.append(e); o.data.shade_smooth(); o.parent=r; o.location=p; o.visible_shadow=False
    if light: q=point((0,0,0),power,col,.18); q.parent=r; q.location=p; q.data.use_shadow=True; q.visible_glossy=False
    return r
TK=2.45
def text(s,size,loc,m,rot=(math.pi/2,0,0),depth=.02,align='CENTER',vertical=False,parent=None,font=FONT):
    "size=1文字の実寸（m）。CJKフォントは内部で縮むので補正する"
    if vertical:
        n=len(s); Rr=Euler(rot).to_matrix()
        return [text(c,size,tuple(V(loc)+Rr@V((0,((n-1)/2-i)*size*1.06,0))),m,rot,depth,align,False,parent,font) for i,c in enumerate(s)]
    c=bpy.data.curves.new('t','FONT'); c.font=bpy.data.fonts.load(font,check_existing=True); c.body=s; c.size=size*TK; c.extrude=depth; c.align_x=align; c.align_y='CENTER'
    c.materials.append(m); o=link(bpy.data.objects.new('t',c),parent); o.rotation_euler=rot; bpy.context.view_layer.update()
    ys=[v[1] for v in o.bound_box]; mid=(min(ys)+max(ys))/2; o.location=V(loc)-Euler(rot).to_matrix()@V((0,mid,0)); return o
def sign(loc,w,h,txt,bg,fg=(1,1,1),e=2.2,rot=0,vertical=True,d=.35,size=None,fe=None,face=1):
    "内照式の看板。rot は面の向き（z回り）。架空の店名だけ使う"
    r=empty('sign',loc); r.rotation_euler.z=rot; k=f'sg{bg}{e}'; box('f',(0,0,0),(w+.08,d,h+.08),mat('sgf',(.05,.05,.055),.5),r)
    m=mat(k,bg,.4,emit=bg,es=e); fm=mat(f'sf{fg}{fe or e}',fg,.4,emit=fg,es=fe or e*1.4)
    for q in(m,fm): q.cycles.emission_sampling='NONE'
    for s in((-1,1) if face==2 else (-1,)):
        box('p',(0,s*(d/2+.01),0),(w,.03,h),m,r); n=len(txt); z=size or (min(w*.78,h/(n*1.0+.35)) if vertical else min(h*.72,w/(n*1.02+.2)))
        text(txt,z,(0,s*(d/2+.04),0),fm,(math.pi/2,0,0 if s<0 else math.pi),.004,vertical=vertical,parent=r)
    return r
# ---------- 車 ----------
def car(*a,**k):
    r=_car(*a,**k); CARS.append(r); return r
def _car(loc,rot=0,col=(.02,.02,.022),kind='sedan',lights=True,sign_=False):
    r=empty('car',loc); r.rotation_euler.z=rot; pm=mat(f'paint{col}',col,.22,.2,coat=1); gl=mat('carglass',(.01,.012,.016),.05,coat=1); bk=mat('carblk',(.012,.012,.013),.6)
    if kind=='taxi': L=[(-2.2,.42),(-2.22,.95),(-2.12,1.02),(-1.0,1.04),(1.1,1.0),(1.95,.86),(2.18,.62),(2.2,.36),(1.95,.26),(-2.0,.26)]; C=[(-2.1,1.0),(-1.92,1.62),(-1.6,1.73),(.1,1.75),(.45,1.68),(1.25,1.0)]
    elif kind=='van': L=[(-2.3,.4),(-2.33,1.05),(2.0,1.05),(2.25,.8),(2.28,.36),(2.0,.26),(-2.0,.26)]; C=[(-2.32,1.0),(-2.25,1.85),(-2.0,1.95),(1.0,1.93),(1.35,1.8),(2.05,1.03)]
    else: L=[(-2.3,.42),(-2.32,.9),(-2.2,.99),(-1.3,1.0),(1.0,.95),(2.05,.8),(2.3,.6),(2.32,.36),(2.0,.24),(-2.0,.24)]; C=[(-1.75,.96),(-1.1,1.36),(-.7,1.44),(.2,1.45),(.5,1.38),(1.15,.93)]
    w=.86
    def loft(P,ys,m,nm,bev):
        n=len(P); vs=[];fs=[]
        for y,sx,sz in ys: 
            cz=min(q[1] for q in P); cx=0
            vs+=[(q[0]*sx,y,cz+(q[1]-cz)*sz) for q in P]
        for k in range(len(ys)-1): fs+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
        fs+=[tuple(range(n)),tuple(range(len(vs)-1,len(vs)-n-1,-1))]; o=meshobj(nm,vs,fs,m,r); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); bevel(o,bev,4); return o
    loft(L,[(-w,.965,.93),(-w+.1,1,1),(w-.1,1,1),(w,.965,.93)],pm,'body',.05)
    cz=C[0][1]
    # キャビン（ガラス）と屋根・ピラー
    def cab(k,wb,wt,m,nm,bev):
        n=len(C); zt=max(q[1] for q in C); f=lambda z:wb+(wt-wb)*(z-cz)/(zt-cz); vs=[(q[0]*k,-f(q[1]),q[1]) for q in C]+[(q[0]*k,f(q[1]),q[1]) for q in C]
        o=meshobj(nm,vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],m,r); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); bevel(o,bev,4); return o
    cab(1,.79,.62,gl,'cab',.05); zt=max(q[1] for q in C); roof=[q for q in C if q[1]>zt-.1]; x0,x1=min(q[0] for q in roof),max(q[0] for q in roof); box('roof',((x0+x1)/2,0,zt-.005),(x1-x0+.25,1.26,.05),pm,r,.02)
    for s in(-1,1):
        for x in ([C[1][0]*.98,-.25,.55] if kind!='sedan' else [-.95,-.15,.62]):
            pass
        ff=lambda z:.795+(.625-.795)*(z-cz)/(zt-cz)
        tube('pl',[(C[0][0],s*ff(cz),cz),(C[1][0],s*ff(C[1][1]),C[1][1]),(C[2][0],s*ff(C[2][1]),C[2][1]),(C[-3][0],s*ff(C[-3][1]),C[-3][1]),(C[-2][0],s*ff(C[-2][1]),C[-2][1]),(C[-1][0],s*ff(cz),cz)],.03,pm,r,False); mx=(C[2][0]+C[-3][0])/2+.15; tube('bp',[(mx-.05,s*ff(cz),cz),(mx-.1,s*ff(zt),zt)],.035,bk,r,False)
        box('mir',(C[-1][0]-.15,s*.95,cz+.08),(.12,.2,.13),pm,r,.04)
        for x in(-1.38,1.38):
            cyl('arch',(x,s*(w-.1),.34),(x,s*(w+.004),.34),.38,bk,r,32); cyl('ty',(x,s*(w-.2),.315),(x,s*(w+.012),.315),.315,mat('bk_rubber',(.014,.014,.015),.75),r,32); cyl('rm',(x,s*(w+.01),.315),(x,s*(w+.02),.315),.21,mat('rimm',(.35,.36,.38),.3,1),r,20)
        hl=led('carh',(1,.95,.86),26 if lights else 1); tl=led('cart',(1,.03,.015),12 if lights else 1)
        fx=max(q[0] for q in L); bx=min(q[0] for q in L); box('h',(fx-.12,s*.63,.68),(.2,.34,.13),hl,r,.04,(0,.25,0)); box('t',(bx+.03,s*.68,.82),(.1,.26,.16),tl,r,.03)
    fx=max(q[0] for q in L); bx=min(q[0] for q in L)
    box('gr',(fx-.02,0,.5),(.06,.9,.18),bk,r,.02); 
    for x,s in((fx+.02,1),(bx-.02,-1)): box('np',(x,0,.42 if s>0 else .62),(.02,.33,.165),mat('plate',(.75,.78,.72),.5,emit=(.8,.85,.7),es=.25),r)
    if kind=='taxi' or sign_: box('ts',(-.6,0,zt+.1),(.16,.42,.15),led('taxis',(1,.75,.3),5),r,.03)
    if lights:
        for s in(-1,1):
            l=bpy.data.lights.new('hl','SPOT'); l.energy=260; l.color=(1,.93,.82); l.spot_size=1.1; l.spot_blend=.8; l.shadow_soft_size=.05; o=link(bpy.data.objects.new('hl',l),r); o.location=(fx+.06,s*.63,.68); o.rotation_euler=(0,-math.pi/2+.16,0); o.rotation_euler=(V((1,0,-.13))).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=False
        q=point((bx-.3,0,.8),6,(1,.05,.02),.2); q.parent=r; q.visible_glossy=False
    return r
def bus(*a,**k):
    r=_bus(*a,**k); CARS.append(r); return r
def _bus(loc,rot=0,col=(.78,.8,.78),stripe=(.02,.25,.12),dest='大阪駅前'):
    r=empty('bus',loc); r.rotation_euler.z=rot; pm=mat(f'busp{col}',col,.3,coat=.7); sm=mat(f'buss{stripe}',stripe,.3,coat=.6); gl=mat('busglass',(.02,.025,.03),.05,emit=(1,.86,.62),es=.30); gl.cycles.emission_sampling='NONE'; bk=mat('carblk',(.012,.012,.013),.6)
    box('b',(0,0,1.72),(10.4,2.42,2.72),pm,r,.14); box('sk',(0,0,.62),(10.42,2.44,.5),sm,r,.05); box('rf',(-1,0,3.14),(4,1.6,.2),pm,r,.06)
    random.seed(4)
    for s in(-1,1):
        box('bw',(0,s*1.2,2.12),(9.7,.05,1.12),bk,r,.02)
        for i in range(8):
            if s<0 and i in(7,3): box('dr',(-4.3+i*1.22,s*1.215,1.65),(1.05,.05,2.05),gl,r,.02); continue
            box('gw',(-4.3+i*1.22,s*1.222,2.12),(1.12,.03,1.0),gl,r,.02)
        for x in(-3.1,3.2): cyl('ar',(x,s*1.0,.5),(x,s*1.226,.5),.56,bk,r,32); cyl('ty',(x,s*1.0,.47),(x,s*1.235,.47),.47,mat('bk_rubber',(.014,.014,.015),.75),r,32); cyl('rm',(x,s*1.22,.47),(x,s*1.245,.47),.28,mat('rimm',(.35,.36,.38),.3,1),r,24)
        box('h',(5.2,s*.88,.82),(.08,.4,.22),led('carh',(1,.95,.86),26),r,.04); box('t',(-5.2,s*1.0,1.1),(.06,.2,.5),led('cart',(1,.03,.015),12),r,.03)
        l=bpy.data.lights.new('hl','SPOT'); l.energy=500; l.spot_size=1.2; l.spot_blend=.8; l.color=(1,.93,.82); o=link(bpy.data.objects.new('hl',l),r); o.location=(5.3,s*.88,.82); o.rotation_euler=V((1,0,-.15)).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=False
    box('fw',(5.2,0,1.95),(.06,2.2,1.35),gl,r,.05); box('ds',(5.24,0,2.86),(.05,1.7,.3),bk,r); text(dest,.24,(5.28,0,2.86),led('dest',(1,.55,.12),7),(math.pi/2,0,math.pi/2),.002,parent=r)
    box('ds2',(1.2,-1.235,2.86),(1.8,.03,.26),bk,r); text(dest,.2,(1.2,-1.26,2.86),led('dest',(1,.55,.12),7),(math.pi/2,0,0),.002,parent=r); box('rw',(-5.2,0,2.2),(.05,1.8,.8),gl,r,.04)
    return r
PEOPLE=[]
def people(specs,anim_m='m_walk_neutral',anim_f='f_walk_neutral'):
    import human; out=[]
    for name,loc,rot,fr in specs:
        h=human.Human(name); an=anim_f if 'Female' in name else anim_m
        if fr<0: an='f_idle_neutral_01' if 'Female' in name else 'm_idle_neutral_01'
        h.root.location=loc; h.root.rotation_euler.z=rot; h.up(); h.pose_from(an,abs(fr)); out.append(h); PEOPLE.append(dict(h=h,loc=V(loc),rot=rot,fr=abs(fr),an=an,walk=fr>=0))
    return out
SAT=1.22
def glow(path,out,thr=.74,st=.5,vig=.12):
    "光のにじみと軽い周辺減光"
    import cv2,numpy as np
    im=cv2.imread(path); f=im.astype(np.float32)/255; h,w=f.shape[:2]; l=f.max(-1,keepdims=True); br=f*np.clip((l-thr)/(1-thr),0,1); s=cv2.resize(br,(w//4,h//4),interpolation=cv2.INTER_AREA); g=sum(cv2.GaussianBlur(s,(0,0),k)*a for k,a in((2,.5),(7,.35),(22,.3))); g=cv2.resize(g,(w,h)); f=1-(1-f)*(1-np.clip(g*st,0,1)); y,x=np.mgrid[0:h,0:w]; r=((x/w-.5)**2+(y/h-.5)**2); f*=(1-vig*r*2)[...,None]; f=np.clip(f,0,1); f=f.mean(-1,keepdims=True)*(1-SAT)+f*SAT; f=np.clip(f,0,1); cv2.imwrite(out,(f*255).astype('uint8'),[cv2.IMWRITE_JPEG_QUALITY,95])
