"広島の部品：川の入った本物の地形・原爆ドーム・低床の路面電車・大鳥居"
from su import *
import su as _su,nw as _nw,lib,sys,numpy as np
_s=open(ROOT+'/work/terra.py').read().replace('na_dem','hi_dem').replace('na_wide_road','hi_wide_road')
_a=_s.index("AN=["); _b=_s.index("\n",_a)
_s=_s[:_a]+'''AN=[(34.393,132.462,700,1.9,44),(34.394,132.455,450,1.5,40),(34.397,132.475,650,1.6,44),(34.396,132.446,650,1.3,30),(34.410,132.449,700,1.1,20),(34.405,132.467,500,1.1,26),(34.387,132.477,700,1.2,22),(34.374,132.467,700,1.2,20),(34.384,132.455,600,1.4,28),(34.358,132.465,800,1.,16),(34.370,132.437,700,.9,12),(34.381,132.442,600,1.1,20),(34.378,132.430,700,1.,14),(34.394,132.424,700,1.,16),(34.375,132.412,900,.9,14),(34.367,132.385,1000,.7,14),(34.37,132.36,1000,.8,12),(34.387,132.502,900,1.,16),(34.402,132.495,600,.8,12),(34.414,132.468,600,.9,12),(34.43,132.455,900,.9,12),(34.455,132.465,1100,.8,12),(34.368,132.488,700,.9,12),(34.372,132.535,900,.8,12),(34.371,132.452,700,1.,14)]'''+_s[_b:]
exec(_s)
def coast(T,cam=(0,0),near=0,rmax=8000,zoff=0,pt=1.,st=26,seed=2): # 川岸と海岸の灯り
    R=random.Random(seed); L=[]
    for n,w,g in json.load(open(ROOT+'/osm/hi_river.json')):
        if n in('八幡川','瀬野川'): continue
        q=[T.xy(*p) for p in g]
        for a,b in zip(q,q[1:]):
            l=math.dist(a,b); 
            if l<1: continue
            nx,ny=-(b[1]-a[1])/l,(b[0]-a[0])/l
            for _ in range(int(l/st*2+R.random())):
                t=R.random(); u=R.choice([-1,1])*(w/2+12); x,y=a[0]+(b[0]-a[0])*t+nx*u,a[1]+(b[1]-a[1])*t+ny*u; D=math.hypot(x-cam[0],y-cam[1])
                if near<D<rmax: L.append((x,y,max(0,T.alt(x,y))+zoff+7,R.choice([0,0,4,4]),pt*(.7+D/2900)))
    return L
globals()['coast']=coast
_P='WD WL WP TL TLR BK GD SG_ VR HI GLOWW GLOWS ST BM_'.split()
def palN():
    _su.palN(); m=sys.modules['__main__']; [globals().__setitem__(k,getattr(m,k)) for k in _P if hasattr(m,k)]
def sky_s(k=1.): world(top=(.012*k,.036*k,.140*k),hor=(.50*k,.175*k,.085*k),low=(.09,.055,.07)) # 夏の夕暮れ
HZS=(.20,.082,.062)
def ruinmat():
    g=G('kabeD'); tc=g.n('ShaderNodeTexCoord'); n=g.n('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.55; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.66; g.t.links.new(tc.outputs['Object'],n.inputs['Vector']); sx=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(tc.outputs['Object'],sx.inputs[0]); cx=g.n('ShaderNodeCombineXYZ'); g.put(cx.inputs[0],g.m2('ADD',sx.outputs[0],sx.outputs[1])); g.put(cx.inputs[1],sx.outputs[2])
    b=g.n('ShaderNodeTexBrick'); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=.26; b.inputs['Row Height'].default_value=.085; b.inputs['Mortar Size'].default_value=.010; b.inputs['Color1'].default_value=(.24,.10,.060,1); b.inputs['Color2'].default_value=(.17,.065,.042,1); b.inputs['Mortar'].default_value=(.24,.21,.18,1); g.t.links.new(cx.outputs[0],b.inputs['Vector']); n2=g.n('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=2.6; n2.inputs['Detail'].default_value=8; g.t.links.new(tc.outputs['Object'],n2.inputs['Vector']); pl=g.mix(n2.outputs[0],(.20,.185,.155),(.52,.48,.40)); ms=g.m2('GREATER_THAN',n.outputs[0],.60); g.set('Base Color',g.mix(ms,pl,b.outputs[0])); g.set('Roughness',.92); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.06; g.put(bp.inputs['Height'],g.m2('SUBTRACT',n2.outputs[0],ms)); g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); return finish(g)
def ruin(B,a,b,top,wins,m,t=.7,s=.45,seed=0,bands=(4.3,8.4,12.4),cm=None):
    "崩れた壁。top(u)=高さ、wins=(中心u,幅,下,上,アーチか)"
    R=random.Random(seed); a,b=V((*a,0)),V((*b,0)); L=(b-a).length; d=(b-a)/L; an=math.atan2(d.y,d.x); n=max(1,round(L/s)); w=L/n
    for i in range(n):
        u=(i+.5)*w; h=top(u)+R.uniform(-.35,.35); iv=[(0,h)]
        for c,ww,z0,z1,ar in wins:
            if abs(u-c)<ww/2:
                z=z1-(ww/2-math.sqrt(max(0,(ww/2)**2-(u-c)**2)) if ar else 0); q=[]
                for p0,p1 in iv: 
                    if p0<z0: q.append((p0,min(p1,z0)))
                    if p1>z: q.append((max(p0,z),p1))
                iv=q
        p=a+d*u
        for z0,z1 in iv:
            if z1-z0>.12: B.box((p.x,p.y,(z0+z1)/2),(w*1.01,t,z1-z0),m,an)
        for z in bands:
            if h>z+.4 and all(not(z0-.1<z<z1 and abs(u-c)<ww/2) for c,ww,z0,z1,ar in wins): B.box((p.x-d.y*-.0,p.y,z),(w*1.01,t+.30,.30),cm or m,an)
    for c,ww,z0,z1,ar in wins: # 窓台
        p=a+d*c
        if top(c)>z1: B.box((p.x,p.y,z0-.08),(ww+.3,t+.22,.18),cm or m,an)
def dome(T=None,lights=True,detail=True,k=1.5):
    "原爆ドーム（正面が -Y。幅およそ44m・高さ25m）"
    T=T or Matrix(); m=ruinmat(); cm=mat('kabeD2',(.50,.46,.39),.85); ir=mat('tekkotu',(.22,.16,.13),.6,.5); B=MB(T); R=random.Random(5)
    def row(c0,c1,n,z0,z1,w,ar=False): return [(c0+(c1-c0)*(i+.5)/n,w,z0,z1,ar) for i in range(n)]
    W3=lambda L,n,w=1.25:row(0,L,n,1.0,3.5,w)+row(0,L,n,5.2,7.7,w)+row(0,L,n,9.2,11.5,w,True)
    # 中央の階段室：半円に張り出す壁
    C=[(6.6*math.cos(math.radians(a)),-1.2+5.4*math.sin(math.radians(a))) for a in(180,206,232,256,284,308,334,360)]
    for i,(p,q) in enumerate(zip(C,C[1:])):
        L=math.dist(p,q); wn=[(L/2,1.3,1.0 if i!=3 else .2,3.7,i==3),(L/2,1.3,5.2,7.8,False),(L/2,1.3,9.3,11.8,True)]; ruin(B,p,q,lambda u,i=i:13.6+.5*math.sin(i*2.),wn,m,.7,.45,i,cm=cm)
    # 塔：だ円の筒と鉄骨のドーム
    K=[(5.6*math.cos(i*math.pi/8),5.6+5.2*math.sin(i*math.pi/8)) for i in range(17)]
    for i,(p,q) in enumerate(zip(K,K[1:])): L=math.dist(p,q); ruin(B,p,q,lambda u:17.3,[(L/2,1.15,1,4,False),(L/2,1.15,5.2,8,False),(L/2,1.15,9.2,12,False),(L/2,1.05,13.4,16,True)] if i%2==0 or i<9 else [(L/2,1.1,13.4,16,True)],m,.6,.4,i+20,(4.3,8.4,12.6,16.7),cm)
    for z,r in((17.3,1.02),(18.1,1.0)): P=[(5.75*r*math.cos(j*.1963),5.6+5.35*r*math.sin(j*.1963),z) for j in range(33)]; B.pipe(P,.17,ir,6)
    dz=lambda f:(5.7*math.cos(f),18.1+6.6*math.sin(f))
    for j in range(16):
        a=j*math.pi/8; P=[(dz(f)[0]*math.cos(a),5.6+dz(f)[0]*.93*math.sin(a),dz(f)[1]) for f in[k*math.pi/20 for k in range(11)]]; B.pipe(P,.085,ir,6); B.pole((5.7*math.cos(a),5.6+5.3*math.sin(a),17.3),(5.7*math.cos(a),5.6+5.3*math.sin(a),18.1),.08,ir,None,6)
    for f in(.25,.5,.75,1.0,1.24): r,z=dz(f); B.pipe([(r*math.cos(j*.1963),5.6+r*.93*math.sin(j*.1963),z) for j in range(33)],.06,ir,5)
    # 左右の翼：高さがぎざぎざに崩れる
    jag=lambda h0,h1,L,k:(lambda u:h0+(h1-h0)*u/L+.55*math.sin(u*1.9+k)+.9*(math.sin(u*.83+k*2)>.35))
    for s_ in(-1,1):
        h=(12.6,10.6) if s_>0 else (12.9,12.2); A_=[(s_*6.6,-1.2),(s_*13.5,.1),(s_*20.5,2.6)]
        for i,(p,q) in enumerate(zip(A_,A_[1:])): L=math.dist(p,q); ruin(B,p,q,jag(h[i],h[i]-(.6 if s_<0 else 2.4*i),L,i+s_),W3(L,3),m,.7,.45,i*3+s_,cm=cm)
        L=10.; ruin(B,A_[-1],(s_*18.6,12.4),jag(9.5 if s_>0 else 12.3,4.5 if s_>0 else 8.,L,3.),W3(L,4,1.15),m,.7,.45,9+s_,cm=cm)
        ruin(B,(s_*18.6,12.4),(s_*6.2,10.8),jag(4.2,8.5,12.5,1.5),W3(12.5,5),m,.65,.45,12+s_,cm=cm); ruin(B,(s_*12.6,1.),(s_*12.0,11.),jag(8,5,10,2.),row(0,10,3,.2,3.2,1.3)+row(0,10,3,5.2,7.6,1.2),m,.5,.45,15+s_,cm=cm)
        for z in(4.3,8.4): [B.beam((s_*(7+i*2.1),1.2,z),(s_*(7+i*2.0),4.4+1.5*R.random(),z-.1),.22,.3,ir) for i in range(6) if R.random()<.5]
    for _ in range(420 if detail else 120): # がれき
        x,y=R.uniform(-21,21),R.uniform(-5,14); q=R.uniform(.15,.6)
        if abs(x)<22: B.box((x,y,q*.3),(q*1.5,q,q*.8),R.choice([m,m,cm]),R.uniform(0,3),R.uniform(-.3,.3),R.uniform(-.3,.3))
    B.done('dome')
    if lights:
        W=(1,.80,.52)
        for x,y,tx,tz,p in((-17,-11,-15,8,1500),(-8,-11,-7,9,1500),(8,-11,7,9,1500),(17,-11,15,8,1500),(-3.5,-13,-1,15,2600),(3.5,-13,1,15,2600)): spot(T@V((x,y,.4)),T@V((tx,2,tz)),p*1.6*k,W,1.35)
        for x,z,p in((0,6,1500),(0,13,1700),(-13,3,650),(13,3,650)): q=point(T@V((x,6,z)),p*k,(1,.70,.40),.8); q.visible_glossy=False
        for u in(-1,1): spot(T@V((u*7.5,-7,11)),T@V((0,5.6,21.5)),3600*k,(1,.86,.62),.8)
def lrv(loc,rz=0,dest='広島港',num='1',body=(.80,.82,.82),acc=(.02,.34,.20),tail=False,riders=(),n=5):
    "5つにつながった低床の路面電車。長さ30m。前は +X"
    root=empty('lrv',loc); root.rotation_euler.z=rz; B=MB(); bd=mat('lb',body,.25,.15,coat=.7); ac=mat(f'la{acc}',acc,.28,coat=.6,emit=acc,es=.05); bk=mat('lbk',(.012,.014,.016),.12,coat=.6); rf=mat('lrf',(.50,.51,.52),.5); gl2=mat('tenjo_t',(.80,.78,.70),.6); L=30.; W=1.22; SL_=6.0
    def sec(x0,x1,nose0=0,nose1=0):
        c=(x0+x1)/2; l=x1-x0
        for y in(-1,1):
            B.box((c,y*(W-.04),.72),(l,.08,.95),bd); B.box((c,y*(W+.002),.48),(l,.06,.22),ac); B.box((c,y*(W-.04),2.92),(l,.08,.42),bd); B.box((c,y*(W+.0),2.66),(l,.05,.16),bk)
            k=max(2,int(l/1.45))
            for i in range(k+1): B.box((x0+.06+(l-.12)*i/k,y*(W-.03),1.95),(.09,.07,1.45),bk)
            B.box((c,y*.62,2.50),(l-.4,.022,.022),mat('tpipe',(.7,.7,.7),.25,.9)); [B.box((x0+.4+i*.4,y*.62,2.36),(.09,.016,.07),ac) for i in range(int(l/.4)-1)]
            B.box((c,y*(W-.28),1.02),(l-1.4,.42,.14),mat('seki_l',(.03,.20,.16),.8)); B.box((c,y*(W-.11),1.35),(l-1.4,.08,.5),mat('seki_l',(.03,.20,.16),.8))
        B.box((c,0,.45),(l,2*W-.1,.06),mat('yuka_t',(.12,.11,.10),.6)); B.box((c,0,3.10),(l,2*W-.05,.10),gl2); B.box((c,0,3.34),(l-.3,1.9,.42),rf); [B.box((c,y,3.03),(l-.5,.12,.03),led('tlampL',(1,.93,.80),8)) for y in(-.45,.45)]
    for k in range(n): x0=-L/2+k*SL_; sec(x0+(.95 if k==0 else .22),x0+SL_-(.95 if k==n-1 else .22)); 
    for k in range(1,n): B.box((-L/2+k*SL_,0,1.75),(.5,2.1,2.5),bk)
    for u in(-1,1): # 丸みのある先頭
        P=[]; H_=[(.25,1.02),(.55,1.05),(1.15,1.0),(1.9,.72),(2.6,.35),(3.1,.02)]; m_=8
        for z,q in H_:
            r=[]
            for i in range(m_+1): t=-1+2*i/m_; r.append((u*(L/2-.95+q*(1-abs(t)**3.2*.55)),t*W,z))
            P.append(r)
        for j in range(len(P)-1): B.add(P[j]+P[j+1],[((i,i+1,m_+1+i+1,m_+1+i) if u>0 else (m_+1+i,m_+1+i+1,i+1,i)) for i in range(m_)],ac if j==0 else bd if j==1 else bk)
        x=u*(L/2-.95); B.box((x+u*.66,0,2.72),(.10,1.35,.28),bk); hl=led('lhd',(1,.96,.86),26) if (u>0)!=tail else led('ltl',(1,.03,.01),13); [B.box((x+u*.93,y,.98),(.12,.36,.13),hl) for y in(-.80,.80)]
    B.box((0,0,3.75),(2.0,1.2,.3),rf); B.beam((0,0,3.9),(-1.0,0,4.6),.05,.05,bk); B.beam((-1,0,4.6),(.1,0,5.3),.05,.05,bk); B.box((.1,0,5.32),(.10,1.3,.05),bk); B.done('lrv',parent=root)
    for u in(-1,1): text(f'{num}  {dest}',.20,(u*(L/2-.95+.735),0,2.72),led('ldst',(1,.62,.16),7),(math.pi/2,0,u*math.pi/2),.004,parent=root)
    for x in(-12,-6,0,6,12): q=point((x,0,2.8),52,(1,.88,.70),.3); q.parent=root; q.visible_glossy=False
    for nm,x,y,rz_,fr_ in riders: h=human.Human(nm); h.root.location=(x,y,.50); h.root.rotation_euler.z=rz_; h.up(); h.pose_from('m_idle_neutral_01' if nm.startswith(('Male','Business_Male')) else 'f_idle_neutral_01',fr_); h.root.parent=root
    if not tail: h=spot((0,0,0),(1,0,0),900,(1,.92,.76),1.0); h.parent=root; h.location=(L/2+.3,0,1.0); h.rotation_euler=(V((1,0,-.12))).to_track_quat('-Z','Y').to_euler()
    return root
