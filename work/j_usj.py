from common import *
s=reset(); world(top=(.012,.022,.095),hor=(.15,.095,.21)); haze(3600,(.10,.07,.15))
la,lo=34.6656,135.4323
M=OSM('usj',la,lo,0); N=OSM('tempozan',la,lo,0); seen=set(); P=[]
for q in list(M.polys('building'))+list(N.polys('building')):
    if q[2] not in seen: seen.add(q[2]); P.append(q)
R=random.Random(2)
cen=lambda p:(sum(q[0] for q in p)/len(p),sum(q[1] for q in p)/len(p))
def inpark(p): x,y=cen(p); return -320<x<390 and -330<y<430
BAN=('ホグワーツ','ドンキー','Kitty') # 権利物の建物は使わない
sk0=lambda t,p,i:any(b in str(t.get('name','')) for b in BAN) or t.get('building')=='roof'
hf=lambda t,p,i:min(height(t,p,i,lambda a:random.choice([5,7,9,12])),24) if inpark(p) else height(t,p,i,lambda a:random.choice([6,8,11,16]))
city=[facade('f1',cell=(2.2,3.3),lit=.5,power=1.7,pal=[(.42,.40,.37),(.5,.48,.45),(.3,.3,.31),(.36,.33,.3)]),facade('f2',cell=(3.0,3.4),lit=.5,power=1.7,glassy=.4,pal=[(.42,.41,.4),(.3,.3,.3),(.52,.5,.47)])]
park=[facade('p1',cell=(2.6,4),lit=.55,shop=3.0,power=1.8,pal=[(.55,.36,.22),(.5,.42,.3),(.35,.2,.15),(.6,.5,.38)],warm=(1,.62,.28),coolf=0),facade('p2',cell=(3,4.4),lit=.4,shop=3.2,power=1.6,pal=[(.25,.33,.42),(.45,.24,.2),(.5,.46,.36)],warm=(1,.7,.4),coolf=.1)]
RF=hmat('roof3',(.30,.28,.28)); RP=hmat('roofp',(.30,.23,.19))
hot=facade('hot',cell=(3.4,3.2),lit=.75,power=1.7,win=(.16,.22,.86),glassy=-1,pal=[(.62,.56,.48),(.55,.5,.44),(.6,.6,.58)],warm=(1,.72,.4),coolf=.05)
ho=lambda t,p,i:(not inpark(p) or 'ホテル' in str(t.get('name'))) and (height(t,p,i)>40)
def facades(polys,mats,roofm,hf_,skip):
    vs=[];fs=[];uv=[];mi=[]
    for t,p,i in polys:
        if skip(t,p,i): continue
        if area2(p)<0: p=p[::-1]
        h=max(9.,hf_(t,p,i)*1.12); k=i%len(mats); asp=(2433/501,2346/690)[k%2]; tw=h*asp; b=len(vs); n=len(p); vs+=[(x,y,0) for x,y in p]+[(x,y,h) for x,y in p]; u=(i%7)/7
        for q in range(n):
            r=(q+1)%n; L=math.dist(p[q],p[r])/tw; fs.append((b+q,b+r,b+n+r,b+n+q)); uv+=[(u,0),(u+L,0),(u+L,1),(u,1)]; u+=L; mi.append(k)
        fs.append(tuple(range(b+n,b+2*n))); uv+=[(0,0)]*n; mi.append(len(mats)); BH.append((p,h,i))
    me=bpy.data.meshes.new('fac'); me.from_pydata(vs,[],fs); l=me.uv_layers.new(name='UV'); l.data.foreach_set('uv',[c for q in uv for c in q]); [me.materials.append(m) for m in list(mats)+[roofm]]; me.polygons.foreach_set('material_index',mi); me.update(); link(bpy.data.objects.new('fac',me))
BH=[]; facades(P,[imgmat('deco',1.7,rep=True,sat=1.3),imgmat('brick',2.0,rep=True,sat=1.25)],hmat('roofd',(.085,.075,.08)),hf,lambda t,p,i:sk0(t,p,i) or not inpark(p) or ho(t,p,i))
# 屋根の輪郭に電球を並べる
def bulbs(name,L,mats,r):
    vs=[];fs=[];mi=[]
    for x,y,z,m in L:
        n=len(vs); vs+=[(x+a*r,y+b*r,z+c*r) for a,b,c in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; fs+=[(n+4,n,n+2),(n+4,n+2,n+1),(n+4,n+1,n+3),(n+4,n+3,n),(n+5,n+2,n),(n+5,n+1,n+2),(n+5,n+3,n+1),(n+5,n,n+3)]; mi+=[m]*8
    o=meshobj(name,vs,fs,mats); o.data.polygons.foreach_set('material_index',mi); return o
BM=[led('b0',(1,.33,.05),10),led('b1',(1,.04,.20),8),led('b2',(.03,.20,1),11),led('b3',(.03,.70,.38),6),led('b4',(1,.62,.28),10),led('b5',(.34,.04,1),10)]
LL=[]
for p,h,i in BH:
    m=[0,4,0,1,2,5,0,3][i%8]
    for a,b in zip(p,p[1:]+p[:1]):
        d=math.dist(a,b); k=int(d/1.15)
        for q in range(k): t=q/max(1,k); LL.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,h+.25,m))
print('roof bulbs',len(LL)); bulbs('rb',LL,BM,.27)
buildings(P,city,RF,skip=lambda t,p,i:sk0(t,p,i) or inpark(p) or ho(t,p,i),hfun=hf); buildings(P,[hot],RF,skip=lambda t,p,i:sk0(t,p,i) or not ho(t,p,i),hfun=height)
rooftop(P,mat('rt',(.26,.26,.27),.7),hf,skip=lambda t,p,i:sk0(t,p,i) or ho(t,p,i),maxd=600,c=(100,0)); rooftop(P,mat('rt',(.26,.26,.27),.7),height,skip=lambda t,p,i:not ho(t,p,i),maxd=1200)
# 屋上の縁を光らせる
for t,p,i in P:
    if ho(t,p,i) and not sk0(t,p,i): h=height(t,p,i); tube('rl',[(x,y,h+.3) for x,y in p],.45,led('hl1',(1,.75,.42),7) if i%2 else led('hl2',(.45,.7,1),7),None,False,cyc=True,res=1)
# 海・川・陸
g=G('sea'); tc=g.n('ShaderNodeTexCoord'); n1=g.n('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=.12; n1.inputs['Detail'].default_value=5; g.t.links.new(tc.outputs['Object'],n1.inputs['Vector']); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.9; bp.inputs['Strength'].default_value=.4; g.t.links.new(n1.outputs[0],bp.inputs['Height']); g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); g.set('Base Color',(.006,.014,.024,1)); g.set('Roughness',.09); sea=finish(g)
poly_flat('gnd',[(-9000,-9000),(9000,-9000),(9000,9000),(-9000,9000)],-3,sea)
land=hmat('land',(.10,.095,.10)); poly_flat('usjl',[(-900,-640),(-560,-690),(-330,-760),(-150,-600),(-60,-560),(160,-470),(420,-330),(640,-90),(760,160),(1500,420),(2600,900),(2600,3500),(-900,3500)],0,land)
poly_flat('tpz',[(-420,-1000),(-260,-880),(60,-790),(360,-820),(760,-560),(1050,-250),(2600,100),(2600,-3000),(300,-3000),(-300,-1700)],0,land)
poly_flat('nk',[(-6000,-4600),(-900,-3600),(-700,-6000),(-6000,-7000)],0,land)
pv=G('pv'); tc=pv.n('ShaderNodeTexCoord'); vv=[]
for sc,sd in((.052,0),(.10,40)):
    mp=pv.n('ShaderNodeMapping'); mp.inputs['Location'].default_value=(sd,sd*.7,0); pv.t.links.new(tc.outputs['Object'],mp.inputs[0]); v=pv.n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc; pv.t.links.new(mp.outputs[0],v.inputs['Vector']); r=pv.n('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; E=r.color_ramp.elements; E[0].color=(1,.45,.12,1); E[1].position=.38; E[1].color=(1,.62,.28,1)
    for q,c in((.60,(1,.12,.35)),(.70,(.10,.35,1)),(.82,(.45,.12,1)),(.91,(.08,.75,.6))): E.new(q).color=(*c,1)
    sp=pv.n('ShaderNodeSeparateColor'); pv.t.links.new(v.outputs['Color'],sp.inputs[0]); pv.t.links.new(sp.outputs[0],r.inputs[0]); vv.append((pv.m2('POWER',pv.m2('SUBTRACT',1,pv.m2('MINIMUM',1,pv.m2('MULTIPLY',v.outputs['Distance'],1.25))),2.4),r.outputs[0]))
ad=pv.n('ShaderNodeMix',data_type='RGBA'); f=pv.m2('DIVIDE',vv[1][0],pv.m2('ADD',pv.m2('ADD',vv[0][0],vv[1][0]),.001)); pv.t.links.new(f,ad.inputs[0]); pv.t.links.new(vv[0][1],ad.inputs[6]); pv.t.links.new(vv[1][1],ad.inputs[7])
bk=pv.n('ShaderNodeTexBrick'); bk.inputs['Scale'].default_value=.35; pv.t.links.new(tc.outputs['Object'],bk.inputs['Vector'])
pv.set('Base Color',(.10,.08,.075,1)); pv.set('Roughness',.22); pv.set('Emission Color',ad.outputs[2]); pv.set('Emission Strength',pv.m2('MULTIPLY',pv.m2('ADD',vv[0][0],vv[1][0]),.85)); poly_flat('pkf',[(-300,-290),(-120,-300),(150,-260),(330,-190),(395,40),(400,260),(250,360),(60,430),(-180,420),(-290,250)],.04,finish(pv))
rl=G('road'); no=rl.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.05; tc=rl.n('ShaderNodeTexCoord'); rl.t.links.new(tc.outputs['Object'],no.inputs['Vector']); rl.set('Base Color',(.05,.05,.055,1)); rl.set('Roughness',.3); rl.set('Emission Color',(1,.62,.3,1)); rl.set('Emission Strength',rl.m2('MULTIPLY',rl.m2('POWER',no.outputs[0],3),1.9)); rm=finish(rl); L=[]
for O in(M,N):
    for t,gm in O.roads(RW.keys()): 
        if not t.get('tunnel'): L.append((gm,RW[t['highway']],0))
ribbons('roads',L,.07,rm)
lag=G('lag'); lag.set('Base Color',(.005,.05,.07,1)); lag.set('Roughness',.05); lag.set('Emission Color',(.02,.42,.75,1)); lag.set('Emission Strength',.16); n1=lag.n('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=.35; tc=lag.n('ShaderNodeTexCoord'); lag.t.links.new(tc.outputs['Object'],n1.inputs['Vector']); bp=lag.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.4; bp.inputs['Strength'].default_value=.4; lag.t.links.new(n1.outputs[0],bp.inputs['Height']); lag.t.links.new(bp.outputs[0],lag.b.inputs['Normal']); lm=finish(lag)
for t,p,i in M.polys('natural','water'):
    x,y=cen(p)
    if inpark(p) and t.get('name')!='黒い湖': poly_flat('lg',p,.16,lm); tube('lge',[(a,b,.6) for a,b in p],.32,led('lgl',(1,.62,.26),6),None,False,cyc=True,res=1)
lgs=[p for t,p,i in M.polys('natural','water') if inpark(p) and t.get('name')!='黒い湖']; big=max(lgs,key=lambda p:abs(area2(p)) if math.hypot(cen(p)[0]+46,cen(p)[1]+78)<60 else 0); LC=cen(big); print('lagoon',LC,abs(area2(big)))
def zz(g): ge=g.n('ShaderNodeNewGeometry'); sp=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(ge.outputs['Position'],sp.inputs[0]); return sp.outputs[2]
def jetmat(n,c,e,fade=0):
    g=G(n); lw=g.n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; tr=g.n('ShaderNodeBsdfTransparent'); em=g.n('ShaderNodeEmission'); em.inputs[0].default_value=(*c,1); em.inputs[1].default_value=e; mx=g.n('ShaderNodeMixShader'); g.put(mx.inputs[0],g.m2('MULTIPLY',g.m2('SUBTRACT',1,lw.outputs['Facing']),(g.m2('POWER',g.m2('MAXIMUM',0,g.m2('SUBTRACT',1,g.m2('DIVIDE',zz(g),fade))),1.8) if fade else .42))); g.t.links.new(tr.outputs[0],mx.inputs[1]); g.t.links.new(em.outputs[0],mx.inputs[2]); o=[x for x in g.t.nodes if x.type=='OUTPUT_MATERIAL'][0]; g.t.links.new(mx.outputs[0],o.inputs[0]); g.m.cycles.emission_sampling='NONE'; return g.m
JM=[jetmat('j0',(.06,.32,1),2.2),jetmat('j1',(.38,.06,1),2.2),jetmat('j2',(1,.07,.30),2.0),jetmat('j3',(.35,.7,1),2.2)]
for ring,(rx,ry,n_,hh) in enumerate(((27,19,26,15),(14,10,14,25),(4,3,5,36))):
    for i in range(n_):
        a=2*math.pi*i/n_; x,y=LC[0]+rx*math.cos(a),LC[1]+ry*math.sin(a); h=hh*(.85+.15*math.sin(i*2.1)); o_=(.18*math.cos(a)*h*(ring<2),.18*math.sin(a)*h*(ring<2)); cyl('jt',(x,y,.2),(x+o_[0],y+o_[1],h),.28,JM[(i+ring)%4],None,8,r2=1.5); 
for i in range(14):
    a=2*math.pi*i/14; q=area((LC[0]+20*math.cos(a),LC[1]+14*math.sin(a),16),(LC[0]+30*math.cos(a),LC[1]+21*math.sin(a),0),7,1500,[(.15,.45,1),(.6,.15,1),(1,.2,.5)][i%3])
bmx=jetmat('beam',(.30,.5,1),.75,175); bmy=jetmat('beam2',(1,.28,.6),.6,175)
for i in range(8): # サーチライト
    a=2*math.pi*i/8+.2; x,y=LC[0]+38*math.cos(a),LC[1]+28*math.sin(a); cyl('bm',(x,y,1),(x+70*math.cos(a*1.7),y+60*math.sin(a*2.3+1),230),.4,bmx if i%2 else bmy,None,32,r2=5)
# 花火
FW=[led('fw0',(1,.30,.04),13),led('fw1',(1,.04,.20),12),led('fw2',(.06,.25,1),13),led('fw3',(1,.80,.55),14)]
Rf=random.Random(9)
for cx,cy,cz,rr,m in((-95,-150,170,46,0),(-10,-235,205,54,2),(70,-175,150,36,1)):
    for i in range(190):
        z=1-2*(i+.5)/190; a=i*2.39996; q=math.sqrt(1-z*z); d=V((q*math.cos(a),q*math.sin(a),z)); pts_=[tuple(V((cx,cy,cz))+d*rr*t+V((0,0,-rr*.22*t*t))) for t in(.42,.6,.78,.93,1.0)]; tube('fk',pts_,.2,FW[m if i%4 else 3],None,True,radii=[.15,.4,.7,1,1.5],res=1)
# コースター：平面はOSM、高さは作成
rail=mat('rail2',(.55,.12,.10),.4,.2); rb=mat('rail3',(.2,.3,.5),.4,.2); sup=mat('sup',(.5,.5,.52),.5,.3); rc=[led('rc1',(1,.04,.16),11),led('rc2',(.03,.22,1),11),led('rc3',(.40,.03,1),11)]
def dens(p,st=3.):
    o=[]
    for a,b in zip(p,p[1:]):
        n=max(1,int(math.dist(a,b)/st)); o+=[(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(n)]
    return o+[p[-1]]
hol=[];oth=[]
for e in M.d:
    t=e.get('tags',{})
    if t.get('roller_coaster')=='track' and e.get('geometry'): (hol if 'ハリウッド' in str(t.get('name')) else oth).append(M.geom(e))
print('coaster',len(hol),len(oth))
def join(S):
    S=[list(q) for q in S]; S.sort(key=len,reverse=True); r=S.pop(0)
    while S:
        k=min(range(len(S)),key=lambda i:min(math.dist(S[i][0],r[-1]),math.dist(S[i][-1],r[-1]))); q=S.pop(k)
        if math.dist(q[-1],r[-1])<math.dist(q[0],r[-1]): q=q[::-1]
        if math.dist(q[0],r[-1])<25: r+=q
    return r
TRAIN=[]
def coaster(p,hm,m,lt,ph=0):
    D=dens(p,2.5); n=len(D); 
    if n<8: return
    f=lambda u:4+hm*(.5+.5*math.sin(ph+u*math.pi*2*max(1,n/75)))**1.4*(1-.55*u); Q=[(x,y,f(k/n)) for k,(x,y) in enumerate(D)]
    for o in(-.8,.8): tube('c',[(x+o,y+o*.4,z) for x,y,z in Q],.28,m,None,True,res=2)
    tube('cl',[(x,y,z-.7) for x,y,z in Q],.36,lt,None,True,res=1)
    if hm>20: # 光る車両と支柱の灯り
        for c0 in(int(n*.30),int(n*.62)):
            for c in range(9):
                if c0+c<n: x,y,z=Q[c0+c]; _o=box('car',(x,y,z+.9),(2.2,1.9,1.2),led('cartr',(1,.45,.08) if c0<n/2 else (.05,.45,1),10),None,.2); TRAIN.append((_o,Q,c0+c))
    for k in range(0,n,5): x,y,z=Q[k]; tube('cs',[(x,y,0),(x,y,z-.6)],.32,sup,None,False,res=2)
coaster(join(hol),36,rail,rc[0],-1.2)
for i,o in enumerate(sorted(oth,key=len,reverse=True)[:12]): coaster(o,15 if i else 22,rb,rc[1+i%2],i)
# 木と灯り
pts=[]; tl=[led('tl1',(1,.36,.07),12),led('tl2',(1,.62,.3),12),led('tl3',(.05,.25,1),11),led('tl4',(1,.05,.22),9)]
ok=lambda x,y:-290<x<385 and -280<y<410
W_=[p for t,p,i in M.polys('natural','water')]; BB=[(min(q[0] for q in p),max(q[0] for q in p),min(q[1] for q in p),max(q[1] for q in p)) for t,p,i in P if inpark(p)]
def inside(p,x,y):
    c=False;j=len(p)-1
    for q in range(len(p)):
        if (p[q][1]>y)!=(p[j][1]>y) and x<(p[j][0]-p[q][0])*(y-p[q][1])/(p[j][1]-p[q][1])+p[q][0]: c=not c
        j=q
    return c
def litree(k,cols):
    Rk=random.Random(k); o=leafy('lf',(0,0,0),3.2,5,360,(.06,.10,.04),k,.55); L_=[]
    for i in range(120): d=V((Rk.gauss(0,1),Rk.gauss(0,1),Rk.gauss(0,1))).normalized(); L_.append((d.x*3.0*Rk.uniform(.8,1.1),d.y*3.0*Rk.uniform(.8,1.1),5+d.z*2.6,Rk.choice(cols)))
    for i in range(36): a=i*.8; L_.append((.32*math.cos(a),.32*math.sin(a),i*.11,cols[0]))
    return collect([o,bulbs('tb',L_,BM,.13)],f'lt{k}')
lf=[litree(0,[0,4]),litree(1,[0,0,4]),litree(2,[2,4]),litree(3,[1,5]),litree(4,[0,4]),litree(5,[3,4])]; n=0
while n<2300:
    x,y=R.uniform(-300,390),R.uniform(-290,420)
    if any(a<x<b and c<y<d for a,b,c,d in BB) or any(inside(p,x,y) for p in W_): continue
    if R.random()<.85: inst(R.choice(lf),(x,y,0),R.uniform(0,6),R.uniform(.6,1.2))
    pts.append((x+R.uniform(-2,2),y+R.uniform(-2,2),R.uniform(3,6),.55,R.choice([0,0,1,1,2,3]))); n+=1
for gm,w,_ in L:
    for a,b in zip(gm,gm[1:]):
        for i in range(int(math.dist(a,b)/24+R.random())): t=R.random(); pts.append((a[0]+(b[0]-a[0])*t+R.uniform(-w,w)*.45,a[1]+(b[1]-a[1])*t,R.uniform(4,7),.6,R.choice([0,0,1])))
for i in range(5200): 
    x,y=R.uniform(-6500,2600),R.uniform(-9000,-1500)
    if (y<-3700 and x<-700) or x>-200+(-y-1500)*.0: pts.append((x,y,R.uniform(4,18),2.4,R.choice([0,0,1,2])))
vs=[];fs=[];mi=[]
for x,y,z,q,m in pts:
    n=len(vs); vs+=[(x+a*q,y+b*q,z+c*q) for a,b,c in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; fs+=[(n+4,n,n+2),(n+4,n+2,n+1),(n+4,n+1,n+3),(n+4,n+3,n),(n+5,n+2,n),(n+5,n+1,n+2),(n+5,n+3,n+1),(n+5,n,n+3)]; mi+=[m]*8
o=meshobj('pl',vs,fs,tl); o.data.polygons.foreach_set('material_index',mi)
far=[]
for i in range(1500):
    x,y=R.uniform(-200,2600),R.uniform(-4200,-1500); w=R.uniform(14,40); far.append(({'height':str(R.choice([7,9,12,20,34]))},[(x,y),(x+w,y),(x+w,y+w*.7),(x,y+w*.7)],i*37+3))
for i in range(260):
    x,y=R.uniform(-5200,-900),R.uniform(-5600,-4000); w=R.uniform(40,120); far.append(({'height':str(R.choice([12,20,40,80]))},[(x,y),(x+w,y),(x+w,y+w*.7),(x,y+w*.7)],i*37+4))
buildings(far,city,RF)
TX,TY=118,12
TL=[]; Rt=random.Random(3)
for i in range(3600): t=Rt.random()**.75; h=31*(1-t)+1.5; r=10.2*t+.2; a=Rt.uniform(0,6.283); w=1+.10*math.sin(h*2.2); TL.append((TX+r*w*math.cos(a),TY+r*w*math.sin(a),h,Rt.choice([0,0,4,4,1,2,3])))
for i in range(900): t=i/900; h=32*(1-t)+1; r=10.8*t+.3; a=t*2*math.pi*7; TL.append((TX+r*math.cos(a),TY+r*math.sin(a),h,4))
cyl('tc',(TX,TY,0),(TX,TY,33),10,hmat('treeg',(.02,.07,.03)),None,24,r2=.2); bulbs('tree',TL,BM,.19); st_=led('star',(1,.42,.05),9); cyl('st',(TX,TY-.6,35),(TX,TY+.6,35),2.2,st_,None,5); area((TX,TY,26),(TX,TY,0),26,4000,(1,.55,.22))
AL=[]
for (ax,ay),(bx,by),n_ in(((330,215),(150,60),26),((150,60),(20,-20),18),((120,20),(110,-130),16),((60,180),(130,40),16)):
    dx,dy=bx-ax,by-ay; L_=math.hypot(dx,dy); nx,ny=-dy/L_,dx/L_
    for i in range(n_):
        t=i/(n_-1); x,y=ax+dx*t,ay+dy*t
        for q in range(34): a=math.pi*q/33; AL.append((x+nx*7*math.cos(a),y+ny*7*math.cos(a),1+7*math.sin(a),[0,4,0,1,2][i%5]))
        for q in range(12): u=q/12; x2,y2=ax+dx*(t+u/(n_-1)),ay+dy*(t+u/(n_-1)); [AL.append((x2+nx*g,y2+ny*g,6.6-1.2*math.sin(math.pi*u),4)) for g in(-3.5,0,3.5)]
bulbs('arch',AL,BM,.2)
# 天保山の大観覧車（高さ112m）と海遊館
wx,wy=N.xy(34.65618,135.43106); e=empty('fw',(wx,wy,61)); e.rotation_euler.z=.85; c1=led('fwa',(.02,.60,.28),8); c2=led('fwb',(.03,.22,1),10); st=mat('fws',(.75,.76,.78),.4,.2)
for r,m,b in((50,c1,.75),(46.5,c2,.45),(30,c1,.4)): tube('w',[(r*math.cos(a),0,r*math.sin(a)) for a in[2*math.pi*i/90 for i in range(90)]],b,m,e,False,cyc=True,res=2)
for i in range(30): a=2*math.pi*i/30; tube('s',[(0,0,0),(50*math.cos(a),0,50*math.sin(a))],.3,c2 if i%2 else c1,e,False,res=1); box('gd',(52*math.cos(a),0,52*math.sin(a)),(2.4,2.4,3),mat('gond2',(.5,.55,.6),.3,emit=(1,.9,.7),es=.7),e,.3)
for sx in(-1,1):
    for sy in(-1,1): tube('l',[(0,sy*2.5,0),(sx*24,sy*9,-60)],1.1,st,e,False)
kx,ky=N.xy(34.65455,135.42895); box('k1',(kx,ky,16),(62,46,32),mat('kb',(.03,.12,.42),.5,emit=(.02,.10,.5),es=.35),None,1,(0,0,.6)); box('k2',(kx,ky,37),(40,30,16),mat('kr',(.42,.05,.03),.5,emit=(.6,.05,.02),es=.35),None,1,(0,0,.6)); box('k3',(kx+3,ky,47),(18,16,10),mat('kg',(.2,.3,.36),.1,emit=(.4,.8,1),es=.7),None,1,(0,0,.6))
for x,y,p,c in((180,90,12000,(1,.6,.32)),(230,20,9000,(1,.35,.5)),(120,-60,9000,(1,.6,.3)),(60,200,8000,(.5,.5,1)),(280,170,12000,(1,.6,.3)),(-150,-20,8000,(1,.55,.3))): area((x,y,60),(x,y,0),45,p,c)
camera((246,222,120),(-14,-140,26),25)
save('j_usj',A1,A2)
