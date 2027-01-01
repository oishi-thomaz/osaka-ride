from su import *
s=reset(); sky_h(1.); haze(5600,HZH,1.5); palN()
T=Terra(34.80283,135.5383,205); Z0=-T.alt(0,0)-.4; land(T,6500,42,cy=2600,sea=False,zoff=Z0,hole=300); town(T,46000,near=240,zoff=Z0,pt=1.35,power=1.6,rmax=7000,skip=lambda x,y:y<150 and abs(x)<420)
poly_flat('gnd',[(-420,-380),(420,-380),(420,330),(-420,330)],-.1,forest('sibaf',(.010,.016,.008),(.035,.050,.020),1.2,.1)); pv=ptex('pv','concrete_pavement',5,wet=1,puddle=.34,tint=(.72,.70,.70))
def oc(a,b,c,z): return [(a-c,-b,z),(a,-b+c,z),(a,b-c,z),(a-c,b,z),(-a+c,b,z),(-a,b-c,z),(-a,-b+c,z),(-a+c,-b,z)]
poly_flat('plaza',[p[:2] for p in oc(150,130,50,0)],0,pv); B=MB(); n=8
def ring(p,q,m,flip=False): 
    k=len(p); B.add(list(p)+list(q),[((i,(i+1)%k,(i+1)%k+k,i+k) if not flip else (i+k,(i+1)%k+k,(i+1)%k,i)) for i in range(k)],m)
WH_=mat('yaneS',(.80,.81,.83),.45,emit=(.72,.82,1),es=.10); UN=mat('nokiS',(.62,.64,.68),.5,emit=(1,.93,.80),es=.45); CN=hmat('concS',(.36,.35,.34))
I0=oc(60,44,12,35.5); I1=oc(61,45,12,33.6); M1=oc(84,68,24,41.5); O1=oc(110,92,38,37); O2=oc(112,94,39,29)
ring(M1,I0,WH_); ring(O1,M1,WH_); ring(I0,I1,WH_); ring(O2,O1,WH_); ring(oc(106,88,37,30.5),I1,UN,True)
E8=[V(p) for p in O2]; # 外側の折れ板。三角の面で光が変わる
for i in range(8):
    a,b=V(O2[i]),V(O2[(i+1)%8]); m=(a+b)/2; w=(b-a).length; k=2 if w<70 else 4; W2=mat('yaneS2',(.62,.64,.68),.45,emit=(.72,.82,1),es=.05)
    for j in range(k): p=a.lerp(b,j/k); q=a.lerp(b,(j+1)/k); c=(p+q)/2*V((1.035,1.035,1)) if False else V(((p.x+q.x)/2*1.05,(p.y+q.y)/2*1.05,33.5)); d=p.lerp(q,.5); t=V((p.x,p.y,37)); u=V((q.x,q.y,37)); B.add([p,q,c,t,u],[(0,1,2),(1,4,2),(4,3,2),(3,0,2)],WH_ if j%2 else W2)
# 客席：青い椅子と観客。3層
def crowd():
    g=G('kyaku'); tc=g.n('ShaderNodeTexCoord'); v=g.n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=1.55; g.t.links.new(tc.outputs['Object'],v.inputs['Vector']); sp=g.n('ShaderNodeSeparateColor'); g.t.links.new(v.outputs['Color'],sp.inputs[0]); r=g.n('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; el=r.color_ramp.elements; cs=[(.02,.06,.36),(.03,.10,.55),(.02,.05,.30),(.55,.56,.60),(.03,.09,.50),(.40,.28,.22),(.02,.05,.28),(.08,.08,.09)]; el[0].color=(*cs[0],1); el[1].position=1/8; el[1].color=(*cs[1],1); [setattr(el.new(i/8),'color',(*cs[i],1)) for i in range(2,8)]; g.t.links.new(sp.outputs[0],r.inputs[0]); g.t.links.new(r.outputs[0],g.b.inputs['Base Color']); g.t.links.new(r.outputs[0],g.b.inputs['Emission Color']); g.set('Emission Strength',.30); g.set('Roughness',.8); return finish(g)
CR=crowd()
for a,b in((oc(60,42,9,1.6),oc(76,58,19,11)),(oc(77,59,20,14),oc(88,70,27,21)),(oc(89,71,28,23.5),oc(103,85,36,32))): ring(b,a,CR)
ring(oc(76,58,19,11),oc(77,59,20,14),led('ribon',(.10,.30,1),2.2),True); ring(oc(88,70,27,21),oc(89,71,28,23.5),led('ribon',(.10,.30,1),2.2),True)
f_=led('concou',(1,.62,.30),1.5); f2=led('concou2',(1,.74,.46),1.1)
for z0,z1 in((.0,8.5),(9.5,17.5),(18.5,26)): ring(oc(104,86,36,z0),oc(104,86,36,z1),f_ if z0<9 else f2)
for z in(9,18,26.6): ring(oc(107,89,37.4,z-.6),oc(107,89,37.4,z+.6),CN); ring(oc(107,89,37.4,z+.6),oc(103,85,36,z+.6),CN)
P=oc(107,89,37.4,0)
for i in range(8):
    a,b=V(P[i]),V(P[(i+1)%8]); k=int((b-a).length/7)
    for j in range(k+1): p=a.lerp(b,j/k); B.box((p.x,p.y,14.5),(1.1,1.1,29),CN)
SM=mat('seam',(.30,.32,.36),.5)
for i in range(8): # 屋根の継ぎ目
    for r0,r1 in((I0,M1),(M1,O1),(O1,O2)):
        a,b,c,d=V(r0[i]),V(r0[(i+1)%8]),V(r1[i]),V(r1[(i+1)%8]); k=max(2,int((d-c).length/5.5)); [B.beam(a.lerp(b,j/k)+V((0,0,.12)),c.lerp(d,j/k)+V((0,0,.12)),.22,.16,SM) for j in range(k+1)]
    a,b=V(M1[i]),V(M1[(i+1)%8]); B.beam(a+V((0,0,.2)),b+V((0,0,.2)),.5,.3,WH_); a,b=V(O1[i]),V(O1[(i+1)%8]); B.beam(a,b,.6,.6,led('fuchi_s',(.55,.72,1),1.5))
B.done('stad')
# 芝と線
g=G('siba'); tc=g.n('ShaderNodeTexCoord'); sp=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(tc.outputs['Object'],sp.inputs[0]); st=g.m2('GREATER_THAN',g.m2('FRACT',g.m2('DIVIDE',sp.outputs[0],11.6667)),.5); c=g.mix(st,(.045,.22,.035),(.075,.32,.050)); g.set('Base Color',c); g.set('Emission Color',c); g.set('Emission Strength',.55); g.set('Roughness',.8); poly_flat('pitch0',[p[:2] for p in oc(59,41,9,0)],.55,mat('pit0',(.03,.10,.035),.8)); poly_flat('pitch',[(-55,-37),(55,-37),(55,37),(-55,37)],.6,finish(g)); w=mat('lnS',(.9,.9,.9),.6,emit=(1,1,1),es=.8)
L=[(0,u*34,105,.24,0) for u in(-1,1)]+[(x,0,.24,68,0) for x in(-52.5,0,52.5)]
for u in(-1,1):
    for d,h in((16.5,40.3),(5.5,18.3)): L+=[(u*(52.5-d),0,.24,h,0)]+[(u*(52.5-d/2),q*h/2,d,.24,0) for q in(-1,1)]
rects('lnS',L,.63,w); tube('ce',[(9.15*math.cos(i*.10472),9.15*math.sin(i*.10472),.63) for i in range(60)],.13,w,None,False,cyc=True); R=random.Random(6); B=MB(); PL=[]
for i in range(22): x,y=R.uniform(-42,42),R.uniform(-28,28); c=mat('pb',(.03,.08,.5),.7,emit=(.1,.2,1),es=.4) if i%2 else mat('pw',(.85,.85,.85),.7,emit=(1,1,1),es=.3); B.box((x,y,1.5),(.7,.5,1.8),c)
[B.box((u*53.3,0,1.9),(.2,7.3,.16),w) for u in(-1,1)]; [B.box((u*53.3,v*3.66,1.3),(.2,.2,1.4),w) for u in(-1,1) for v in(-1,1)]; B.box((0,-40.2,1.1),(100,.3,1.0),led('kanban_s',(.95,.95,1),1.2)); [B.box((u*66,0,30),(1.2,22,7),led('vis',(.18,.42,1),2.4)) for u in(-1,1)]; B.done()
q=[]; # 屋根の内側にならぶ照明
for i in range(8):
    a,b=V(I1[i]),V(I1[(i+1)%8]); k=int((b-a).length/3.2); q+=[(*(a.lerp(b,(j+.5)/k)+V((0,0,-.3))),4) for j in range(k)]
bulbs('shoumei',q,[led('sl',(1,.98,.92),40)]*6,.75)
for x in(-40,-14,14,40): 
    for y in(-1,1): area((x,y*43,33),(x*.8,0,0),18,20000,(1,.98,.92))
for i in range(8): a,b=V(O2[i]),V(O2[(i+1)%8]); m=(a+b)/2; spot((m.x*1.35,m.y*1.35,1),(m.x,m.y,33),20000,(.72,.82,1),1.5)
# まわり：高速道路と環状線、駐車場、桜並木
asp=ptex('asp','clean_asphalt',4.2,wet=1,puddle=.40,tint=(.70,.72,.80)); C=[(-420,-215),(-250,-205),(-120,-178),(0,-172),(140,-182),(280,-215),(420,-262)]; K=[]; C_=[C[0]]+C+[C[-1]]
for i in range(1,len(C_)-2):
    p0,p1,p2,p3=[V(q) for q in C_[i-1:i+3]]; K+=[tuple(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)) for t in[j/16 for j in range(16)]]
K.append(C[-1]); ribbons('hw',[(K,30,0)],.05,asp); ribbons('hwl',[(K,.3,o) for o in(-14,-8.6,-4.9,-.6,.6,4.9,8.6,14)],.07,mat('line',(.62,.63,.62),.5)); 
def along_(s,off):
    d=0
    for a,b in zip(K,K[1:]):
        l=math.dist(a,b)
        if d+l>=s: t=(s-d)/l; dx,dy=(b[0]-a[0])/l,(b[1]-a[1])/l; return a[0]+dx*l*t-dy*off,a[1]+dy*l*t+dx*off,math.atan2(dy,dx)
        d+=l
    return K[-1][0],K[-1][1],0
KL=sum(math.dist(a,b) for a,b in zip(K,K[1:])); HW=[]
hd=led('hdl',(1,.93,.78),26); tl=led('tll',(1,.03,.01),16)
for i in range(120):
    s_=R.uniform(0,KL); u=R.choice([-1,1]); of=u*R.choice([3,6.6,10.4]); o=empty('hwc',(0,0,0)); B=MB(); B.box((0,0,.8),(4.4,1.8,1.3),mat('hcar',(.12,.12,.14),.3,coat=.5)); [B.box((2.25,y,.75),(.2,.4,.3),hd) for y in(-.65,.65)]; [B.box((-2.25,y,.85),(.2,.4,.3),tl) for y in(-.65,.65)]; B.done('hc',parent=o); HW.append((o,s_,of,1 if u<0 else -1)); x,y,a=along_(s_,of); o.location=(x,y,.1); o.rotation_euler.z=a+(0 if u<0 else math.pi)
bulbs('hwlamp',[(*along_(i*34.,o)[:2],11,4) for i in range(int(KL/34)) for o in(-16,16)],bmats(1.6),.8)
sakuras([(155*math.cos(a)+R.uniform(-6,6),138*math.sin(a)+R.uniform(-5,5),0,R.uniform(8,12)) for a in [i*.0785 for i in range(80)]],6000,.13,3)
for i in range(28): a=i*.2244; spot((143*math.cos(a),127*math.sin(a),.5),(156*math.cos(a),139*math.sin(a),7),3600,(1,.62,.72),1.8)
for i in range(300): 
    x,y=R.uniform(-400,400),R.uniform(-170,310)
    if math.hypot(x/1.25,y)>175 and i<230: leafy('mori',(x,y,0),R.uniform(4,7),R.uniform(7,13),420,(.016,.030,.014),i,.9,trunk=False)
bulbs('kouen',[(R.uniform(-400,400),R.uniform(-150,300),5,R.choice([4,4,0])) for _ in range(520)],bmats(1.5),.75)
for i in range(int(KL/50)): x,y,a_=along_(i*50+9.,0); q=area((x,y,16),(x,y,0),26,5200,(1,.74,.46)); q.visible_glossy=False
cam=(-84,-236,186); camera(cam,(4,0,6),27); lib.CAMS[-1]['o'].data.clip_end=60000
save('s_stadium',A1,A2)
