"吹田の部品：本物の地形・夜桜・大観覧車・モノレール・団地・屋台"
from nw import *
import lib,sys,numpy as np
_s=open(ROOT+'/work/terra.py').read().replace('na_dem','su_dem').replace('na_wide_road','su_wide_road').replace("flat=z[i]<14","flat=z[i]<14 or r_.random()<.5")
_a=_s.index("AN=["); _b=_s.index("\n",_a)
_s=_s[:_a]+'''AN=[(34.758,135.497,600,1.6,30),(34.733,135.500,700,1.5,34),(34.738,135.517,700,1,14),(34.72,135.482,900,1.2,20),(34.763,135.524,700,1.2,20),(34.761,135.516,600,1,14),(34.771,135.506,600,.9,12),(34.779,135.505,600,.8,10),(34.763,135.502,500,1,16),(34.782,135.509,700,.9,16),(34.802,135.508,700,.9,16),(34.807,135.495,500,1.4,34),(34.805,135.518,700,1,18),(34.798,135.529,600,.8,12),(34.775,135.541,700,1,16),(34.779,135.56,900,.9,12),(34.816,135.567,1100,1.2,18),(34.80,135.555,800,.9,14),(34.786,135.47,1200,1.1,12),(34.793,135.497,700,.9,18),(34.83,135.49,1200,.8,10),(34.752,135.534,700,1,14),(34.835,135.59,1200,.7,12),(34.737,135.56,1100,1.1,18),(34.705,135.50,1100,1.6,44)]'''+_s[_b:]
exec(_s); coast=lambda *a,**k:[]
globals()['coast']=coast
import nw as _nw
def palN():
    _nw.palN(); m=sys.modules['__main__']; [globals().__setitem__(k,getattr(m,k)) for k in 'WD WL WP TL TLR BK GD SG_ VR HI GLOWW GLOWS ST BM_'.split() if hasattr(m,k)]
def sky_h(k=1.): world(top=(.010*k,.026*k,.110*k),hor=(.26*k,.115*k,.185*k))
HZH=(.115,.062,.100)
# ---------- 桜 ----------
def blmat(n,c,g=.05):
    m=mat(n,c,.75,emit=c,es=g); b=m.node_tree.nodes['Principled BSDF']; 
    try: b.inputs['Subsurface Weight'].default_value=.0
    except Exception: pass
    return m
def flower(p,a,b,s,vs,fs):
    k=len(vs)
    for i in range(5):
        for q,r in((-.30,.92),(0,.78),(.30,.92),(.6283,.30)): t=i*1.2566+q; vs.append(tuple(p+a*(s*r*math.cos(t))+b*(s*r*math.sin(t))))
    fs.append(tuple(range(k,k+20)))
def sakura(loc=(0,0,0),h=7,seed=0,n=9000,s=.055,spread=.80,m=None,puff=.075):
    "満開の桜。小枝にそって花を雲のようにつける"
    R=random.Random(seed); o=tree(loc,h,seed+40,m=woodmat('sakurak',(.030,.022,.018),(.10,.075,.060),.9,(6,6,2)),spread=spread,depth=6,trunk=.13+h*.018); me=o[0].data; hi=[v.co.copy() for v in me.vertices if v.co.z>h*.33]; vs=[];fs=[];mi=[]
    ms=m or [blmat('hana1',(.92,.70,.76)),blmat('hana2',(.95,.80,.83)),blmat('hana3',(.86,.55,.65))]
    for i in range(n):
        q=R.choice(hi)+V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,.9)))*h*puff*.55; nz=V((R.gauss(0,1),R.gauss(0,1),R.gauss(-.1,1))).normalized(); a=nz.orthogonal().normalized(); b=nz.cross(a); k=len(fs); flower(q,a,b,s*R.uniform(.75,1.35),vs,fs); mi.append(R.choice([0,0,1,1,2]))
    l=meshobj('hana',vs,fs,None); [l.data.materials.append(x) for x in ms]; l.data.polygons.foreach_set('material_index',mi); l.location=loc; return [o[0],l]
_SK={}
def sakuras(L,n=9000,s=.055,kinds=4,h0=7.):
    "桜を並べる。L=(x,y,z,高さ)。同じ木を使い回す"
    for i,(x,y,z,h) in enumerate(L):
        k=(i*7+3)%kinds,n
        if k not in _SK: _SK[k]=collect(sakura((0,0,0),h0,k[0]*5+1,n,s),f'sk{k[0]}{n}')
        inst(_SK[k],(x,y,z),i*2.1,h/h0)
def petals_ground(x0,x1,y0,y1,z,n,seed=0,s=.022,ok=None):
    R=random.Random(seed); vs=[];fs=[]
    for _ in range(n):
        x,y=R.uniform(x0,x1),R.uniform(y0,y1)
        if ok and not ok(x,y): continue
        a=R.uniform(0,6.28); k=len(vs); r=s*R.uniform(.7,1.4); c,q=math.cos(a),math.sin(a); vs+=[(x+(u*c-v*q)*r,y+(u*q+v*c)*r,z+R.uniform(.002,.010)) for u,v in((-1,0),(-.3,-.55),(.6,-.5),(1,-.1),(.8,0),(1,.1),(.6,.5),(-.3,.55))]; fs.append(tuple(range(k,k+8)))
    meshobj('hanabira',vs,fs,blmat('hanag',(.85,.62,.68),.04))
# ---------- 大観覧車（高さ123m） ----------
def wheel(loc,rz=0,D=113.,col=((.55,.03,1),(1,.05,.55),(.10,.12,1),(1,.55,.85)),e=5.5,n=72):
    root=empty('wheel',loc); root.rotation_euler.z=rz; rot=empty('wrot',(0,0,66),root); r=D/2; st=mat('wst',(.70,.71,.74),.4,.3)
    g=G('wled'); tc=g.n('ShaderNodeTexCoord'); sp=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(tc.outputs['Object'],sp.inputs[0]); X,Z=sp.outputs[0],sp.outputs[2]; rr=g.m2('SQRT',g.m2('ADD',g.m2('MULTIPLY',X,X),g.m2('MULTIPLY',Z,Z))); an=g.m2('ARCTAN2',Z,X); tv=g.n('ShaderNodeValue'); tv.name='wt'; tv.outputs[0].default_value=0.
    ph=g.m2('FRACT',g.m2('ADD',g.m2('SUBTRACT',g.m2('DIVIDE',rr,62.),tv.outputs[0]),g.m2('MULTIPLY',g.m2('SINE',g.m2('MULTIPLY',an,6.)),.10))); rp=g.n('ShaderNodeValToRGB'); el=rp.color_ramp.elements; el[0].color=(*col[0],1); el[1].position=1; el[1].color=(*col[0],1)
    for i,c in enumerate(col[1:]): el.new((i+1)/len(col)).color=(*c,1)
    g.put(rp.inputs[0],ph); g.t.links.new(rp.outputs[0],g.b.inputs['Emission Color']); dot=g.m2('GREATER_THAN',g.m2('FRACT',g.m2('DIVIDE',rr,1.25)),.42); g.set('Emission Strength',g.m2('MULTIPLY',g.m2('ADD',.18,dot),e)); g.set('Base Color',(.02,.02,.02,1)); L=finish(g); L.cycles.emission_sampling='NONE'
    B=MB(); 
    for k in range(n):
        a=2*math.pi*k/n; c,s_=math.cos(a),math.sin(a)
        for y in(-1,1): B.beam((3*c,y*5.2,3*s_),(r*c,y*2.2,r*s_),.19,.19,L)
        a2=2*math.pi*(k+1)/n; c2,s2=math.cos(a2),math.sin(a2)
        for y in(-2.2,2.2):
            for q in(1,.93): B.beam((r*q*c,y,r*q*s_),(r*q*c2,y,r*q*s2),.34,.34,L)
            B.beam((r*c,y,r*s_),(r*.93*c2,y,r*.93*s2),.16,.16,st)
        B.beam((r*c,-2.2,r*s_),(r*c,2.2,r*s_),.2,.2,st)
    B.pole((0,-7,0),(0,7,0),3.0,st,None,20); B.pole((0,-7.3,0),(0,-7.0,0),2.7,L,None,20); w=B.done('wheelm',parent=rot)
    G_=MB(); gl=led('gond',(1,.72,.44),2.2); gw=mat('gonw',(.75,.76,.80),.35); GO=[]
    for k in range(n):
        a=2*math.pi*k/n; o=empty('gon',((r+2.4)*math.cos(a),0,(r+2.4)*math.sin(a)),rot); GO.append(o); b=MB(); b.box((0,0,0),(2.5,2.5,2.3),gl if k%3 else led('gond2',(.8,.75,1),2.)); b.box((0,0,1.25),(2.7,2.7,.35),gw); b.box((0,0,-1.25),(2.7,2.7,.35),gw); [b.box((x,y,0),(.16,.16,2.4),gw) for x in(-1.27,1.27) for y in(-1.27,1.27)]; b.done('gonm',parent=o)
    B=MB()
    for y in(-1,1):
        for x in(-1,1): B.beam((x*24,y*20,0),(x*1.2,y*7,66),2.0,2.0,st)
        B.beam((-13,y*14,30),(13,y*14,30),1.1,1.1,st)
    B.box((0,0,3.4),(62,30,6.8),mat('wbase',(.42,.40,.40),.6)); B.box((0,-15.2,3.4),(60,.3,4.4),led('wbl',(1,.70,.42),1.6)); B.box((0,-15.4,6.6),(62,.4,.5),led('wbl2',(.7,.12,1),4)); B.done('wbase',parent=root)
    return dict(root=root,rot=rot,gon=GO,t=tv)
# ---------- 大阪モノレール ----------
def rail_beam(x0,x1,y,z,pier=24,two=4.0,tex=None):
    "2本の軌道桁と橋脚。x 方向"
    c=tex or hmat('ketac',(.34,.33,.32),.75); B=MB()
    for u in(-1,1): B.box(((x0+x1)/2,y+u*two/2,z-.75),(x1-x0,.85,1.5),c); B.box(((x0+x1)/2,y+u*(two/2+.6),z-1.2),(x1-x0,.10,.10),BK)
    for i in range(int((x1-x0)/pier)+1): x=x0+i*pier; B.box((x,y,z-2.2),(1.9,two+2.6,1.4),c); B.box((x,y,(z-2.8)/2),(1.9,1.9,z-2.8),c)
    B.done('keta')
def monorail(loc,rz=0,cars=4,head=True):
    root=empty('mono',loc); root.rotation_euler.z=rz; B=MB(); bd=mat('mb',(.72,.74,.77),.28,.35,coat=.5); bl=mat('mbl',(.02,.16,.48),.3,coat=.5); gl=led('mgl',(1,.86,.66),2.4); bk=mat('mbk',(.02,.02,.025),.3); L=14.6; W=1.45
    for k in range(cars):
        c=(k-(cars-1)/2)*(L+.5); f=1 if k==cars-1 else -1 if k==0 else 0
        B.box((c,0,.55),(L,2.5,1.0),bk); B.box((c,0,1.55),(L,2*W,1.1),bd); B.box((c,0,1.62),(L+.01,2*W+.02,.34),bl); B.box((c,0,2.62),(L-.3,2*W-.10,1.05),gl); B.box((c,0,3.4),(L,2*W,.55),bd); B.box((c,0,3.75),(L-.8,2.2,.25),bd)
        for i in range(10): 
            x=c-L/2+.12+i*(L-.24)/9; [B.box((x,y*(W-.03),2.62),(.42 if i%3 else .22,.10,1.06),bd) for y in(-1,1)]
        if f: 
            x=c+f*L/2; B.box((x+f*.02,0,2.55),(.08,2.3,1.2),bk); B.box((x+f*.07,0,3.18),(.06,1.2,.3),led('mdst',(1,.55,.15),5)); [B.box((x+f*.08,y,1.35),(.08,.42,.2),led('mhd',(1,.96,.86),24) if f>0 else led('mtl',(1,.03,.01),12)) for y in(-.95,.95)]
        if k: B.box((c-L/2-.25,0,2.2),(.6,2.3,2.6),bk)
    B.done('mono',parent=root); return root
# ---------- 屋台 ----------
def yatai(x,y,rz,t,c,seed=0):
    B=MB(place(x,y,0,rz)); R=random.Random(seed); m=mat(f'yt{c}',c,.7,emit=c,es=.55); w=mat('ytw',(.85,.82,.76),.7,emit=(1,.8,.6),es=.35); W=3.0
    for u in(-1,1): [B.box((u*W/2,v,1.25),(.05,.05,2.5),mat('ytp',(.5,.5,.5),.4,.8)) for v in(-.1,1.7)]
    B.box((0,.3,.45),(W,.8,.9),w); [B.box((-W/2+.25+i*.5,-.11,.45),(.25,.02,.9),m) for i in range(6)]; B.add([(-W/2-.15,-.75,2.25),(W/2+.15,-.75,2.25),(W/2+.15,1.8,2.95),(-W/2-.15,1.8,2.95)],[(0,1,2,3),(3,2,1,0)],m); B.box((0,-.75,2.02),(W+.3,.03,.55),m); B.box((0,1.75,1.4),(W,.04,2.6),mat('ytb',(.45,.20,.12),.8,emit=(1,.5,.25),es=.25))
    [B.box((R.uniform(-1.3,1.3),R.uniform(.1,.6),.98),(R.uniform(.12,.3),.2,R.uniform(.1,.28)),R.choice([GLOWW,m,w])) for _ in range(9)]; B.done('yatai'); M=place(x,y,0,rz); p=M@V((0,-.775,2.02)); text(t,.40,p,led('ytt',(1,.95,.86),4.5),(math.pi/2,0,rz),.006,font=SERIF)
    a=M@V((0,-.1,2.0)); q=point(a,85,(1,.74,.44),.1); q.visible_glossy=False; p=M@V((0,-.35,1.92)); bulbs('ytl',[(*(M@V((u,-.4,1.72))),4) for u in(-1.1,-.4,.4,1.1)],bmats(2.),.055)
    return M@V((0,.95,0))
