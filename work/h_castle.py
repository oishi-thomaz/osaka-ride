from hi import *
s=reset(); sky_s(1.); haze(900,HZS); palN(); soko(-4)
# 広島城：黒い下見板の五重の天守。石垣12.4m＋天守26.6m
IG=None
g=G('isigakiC'); tc=g.n('ShaderNodeTexCoord'); v=g.n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); w=g.n('ShaderNodeTexVoronoi')
for n in(v,w): n.inputs['Scale'].default_value=1.05; g.t.links.new(tc.outputs['Object'],n.inputs['Vector'])
sp=g.n('ShaderNodeSeparateColor'); g.t.links.new(w.outputs['Color'],sp.inputs[0]); g.set('Base Color',g.mix(g.m2('LESS_THAN',v.outputs[0],.022),g.mix(sp.outputs[0],(.20,.185,.155),(.44,.41,.345)),(.025,.025,.02))); g.set('Roughness',.88); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.16; g.put(bp.inputs['Height'],g.m2('MINIMUM',v.outputs[0],.10)); bp.inputs['Strength'].default_value=1; g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); IG=finish(g)
YK=woodmat('sitami',(.020,.014,.010),(.085,.058,.038),.55,(9,9,.8)); WPh=mat('sikkui',(.72,.69,.62),.75); CX,CY=3.,64.; ZS=10.5; B=MB(place(CX,CY,0))
def ishi(hx,hy,z0,z1,k=3.4):
    n=8
    for j in range(n):
        f=lambda t:k*(1-t)**1.7; a,b=f(j/n),f((j+1)/n); za,zb=z0+(z1-z0)*j/n,z0+(z1-z0)*(j+1)/n; A_=[(-hx-a,-hy-a,za),(hx+a,-hy-a,za),(hx+a,hy+a,za),(-hx-a,hy+a,za)]; C=[(-hx-b,-hy-b,zb),(hx+b,-hy-b,zb),(hx+b,hy+b,zb),(-hx-b,hy+b,zb)]; B.add(A_+C,[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],IG)
    B.add([(-hx,-hy,z1),(hx,-hy,z1),(hx,hy,z1),(-hx,hy,z1)],[(0,1,2,3)],ST)
ishi(13.2,10.4,-1.5,ZS)
def sou(hx,hy,z,h,board=.62,win=5,gl=True):
    "一重分：腰の黒板と白壁、格子窓"
    B.box((0,0,z+h/2),(2*hx,2*hy,h),WPh); zb=h*board; 
    for sd in range(4):
        a=sd*math.pi/2; L,d=(hx,hy) if sd%2==0 else (hy,hx); R_=lambda x,y,zz:(x*math.cos(a)+(d+y)*math.sin(a),x*math.sin(a)-(d+y)*math.cos(a),zz)
        B.box(R_(0,.05,z+zb/2),(2*L+.1,.12,zb),YK,a); k=int(2*L/.5); [B.box(R_(-L+i*2*L/k,.13,z+zb/2),(.07,.06,zb),WD,a) for i in range(k+1)]; [B.box(R_(0,.13,z+zb*q),(2*L+.1,.07,.09),WD,a) for q in(.02,.5,.98)]
        for i in range(win): x=-L+(i+.5)*2*L/win; B.box(R_(x,.10,z+zb+.1 if board<.5 else z+zb*.58),(1.1,.10,.95),GLOWW if gl else BK,a); [B.box(R_(x-.48+j*.16,.17,z+zb+.1 if board<.5 else z+zb*.58),(.07,.07,.95),WD,a) for j in range(7)]
def chidori(z,w,h,d,sd,x=0.,hx=0):
    "千鳥破風"
    a=sd*math.pi/2; T0=B.T; B.T=T0@Matrix.Rotation(a,4,'Z'); 
    for u in(-1,1): B.add([(x,-hx,z+h),(x,-hx+d,z+h),(x+u*w,-hx+d,z),(x+u*w,-hx,z)],[(0,3,2,1) if u>0 else (0,1,2,3)],TL); B.beam((x,-hx-.05,z+h-.15),(x+u*w*1.02,-hx-.05,z-.15),.14,.34,WPh); n=int(d/.35); [B.beam((x,-hx+i*.35,z+h+.05),(x+u*w,-hx+i*.35,z+.05),.11,.09,TLR) for i in range(n+1)]
    B.add([(x-w*.9,-hx+.25,z),(x+w*.9,-hx+.25,z),(x,-hx+.25,z+h*.9)],[(0,1,2)],YK); B.box((x,-hx-.12,z+h-.5),(.34,.1,.5),GD); B.beam((x,-hx-.1,z+h+.16),(x,-hx+d,z+h+.16),.34,.34,TLR); B.T=T0
Z=ZS
for k,(hx,hy,h,ov) in enumerate(((12.0,9.2,4.6,1.5),(11.2,8.4,4.2,1.5),(8.6,6.4,3.9,1.4),(6.9,5.1,3.5,1.3))):
    sou(hx,hy,Z,h,.66,7 if k<2 else 5); nx=((11.2,8.4),(8.6,6.4),(6.9,5.1),(5.0,4.0))[k]; eave(B,hx+ov,hy+ov,Z+h-.35,nx[0],nx[1],Z+h+(1.5 if k!=1 else 2.3),.55,TL,TLR,pitch=.42,th=.2,sag=.25,fl=3.4)
    if k==1: [chidori(Z+h-.1,4.2,3.0,4.6,sd,0,(hy if sd%2==0 else hx)+.9) for sd in(0,2)]; 
    if k==2: [chidori(Z+h-.2,2.6,2.0,3.2,sd,0,(hy if sd%2==0 else hx)+.7) for sd in(1,3)]
    Z+=h+(1.1 if k!=1 else 1.7)
sou(4.7,3.7,Z,3.3,.34,4); B.box((0,0,Z+.5),(11.2,9.2,.16),WD); [[B.box((sx*5.5*(1 if q else t),sy*4.5*(t if q else 1),Z+1.0),(.09,.09,.95),WL) for t in np.linspace(-1,1,11)] for q in(0,1) for sx in(-1,1) for sy in(-1,1)]; [B.box((0,sy*4.5,Z+1.42),(11.2,.10,.10),WL) for sy in(-1,1)]; [B.box((sx*5.5,0,Z+1.42),(.1,9.1,.10),WL) for sx in(-1,1)]
T0=B.T; irimoya(B,6.3,5.3,Z+3.1,4.0,2.9,Z+4.5,Z+6.9,.55,False,.42,WPh,WD,None,.6,.25,.6,True,wallm=WPh); [B.pole((u*4.7,0,Z+7.4),(u*4.9,0,Z+8.9),.24,GD,.05,8) for u in(-1,1)]; B.done('tenshu')
# 本丸の石垣と堀
B=MB(); B.T=place(0,78,0); ishi(70,26,-1.5,4.6,1.8); B.done('honmaru'); poly_flat('hori',[(-160,2),(160,2),(160,60),(-160,60)],-1.5,water('hori',.8,.022,(.008,.014,.012),.03)); pv=ptex('pv','stone_pavers',2.4,wet=1,puddle=.4,tint=(.84,.79,.72)); poly_flat('kisi',[(-160,-60),(160,-60),(160,2),(-160,2)],0,pv); B=MB(); B.box((0,2.2,-.7),(320,.8,1.8),IG); B.box((0,2.0,.15),(320,.7,.3),ST); [B.box((-60+i*2,1.9,.62),(.12,.12,.75),ST) for i in range(61)]; B.box((0,1.9,.92),(120,.1,.1),ST); B.done('kisi')
R=random.Random(4)
def matu(x,y,z,h,sd):
    r=random.Random(sd); P=[V((x,y,z))]
    for i in range(6): P.append(P[-1]+V((r.uniform(-.35,.35)*h/6,r.uniform(-.2,.2)*h/6,h/6)))
    B=MB(); [B.pole(P[i],P[i+1],.24-.03*i,woodmat('matuk',(.05,.030,.020),(.17,.11,.07),.9,(6,6,2)),.21-.03*i,8,False) for i in range(6)]; B.done(); vs=[];fs=[]
    for c,rr in[(P[k]+V((r.uniform(-1,1)*h*.28,r.uniform(-1,1)*h*.22,.2)),h*r.uniform(.15,.25)) for k in(3,4,4,5,5,6,6,3)]:
        for _ in range(900): a,q=r.uniform(0,6.28),math.sqrt(r.random())*rr; p=c+V((q*math.cos(a),q*math.sin(a),r.uniform(-.1,.5)*(1-q/rr)*rr*.8)); d=V((r.gauss(0,1),r.gauss(0,1),abs(r.gauss(0,1))+.5)).normalized()*.24; w_=d.cross(V((1,.3,0))).normalized()*.022; k=len(vs); vs+=[tuple(p-w_),tuple(p+w_),tuple(p+d)]; fs.append((k,k+1,k+2))
    meshobj('matu',vs,fs,mat('matuha',(.030,.065,.022),.6))
for i,(x,y,h) in enumerate(((-17,57,8.5),(-25,60,10),(-34,58,9),(22,58,9),(31,60,10.5),(41,58,9),(-46,60,10),(52,60,10),(-12,55.5,6),(17.5,55.8,6.5))): matu(x,y,4.5,h,i); spot((x+1.5,y-4,4.8),(x,y,4.5+h*.8),900,(1,.78,.42),1.6)
for i in range(26): leafy('mori',(R.uniform(-75,75),R.uniform(84,110),4),R.uniform(4,6),R.uniform(8,13),900,(.022,.042,.016),i,.5,trunk=False)
W=(1,.82,.54)
for x,y,tx,tz,p in((-16,47,-4,16,9000),(16,47,8,16,9000),(3,45,3,24,12000),(-10,48,0,33,9000),(16,48,6,33,9000),(-22,60,-6,22,7000),(28,60,12,22,7000)): spot((x,y,5),(tx,CY-6,tz),p,W,1.05)
spot((3,44,5),(3,CY,38),9000,(1,.90,.70),.5); [spot((x,50,-.5),(x*1.02,56,7),2400,(1,.74,.42),1.9) for x in range(-50,56,14)]
for i,x in enumerate((-10.5,-5.6,6.4,11.2)): leafy('yanagi',(x,.2,0),1.8,5.4,5200,(.040,.085,.028),i,.11); spot((x+1,-1.6,.3),(x,.2,5),300,(1,.78,.42),1.7)
andon([(x,1.1,0) for x in range(-14,15,2)],.44,.22,4.6,22)
T=Terra(34.4020,132.4593,20); land(T,7000,45,cy=3400,zoff=-3,sea=False,hole=330); town(T,24000,near=300,zoff=-3,pt=1.3,power=1.6,rmax=6000,skip=lambda x,y:y<300)
people([('Female_Adult_14',(2.6,.4,0),math.pi/2,-5),('Male_Adult_17',(3.3,.6,0),math.pi/2+.1,-26),('Business_Male_01',(-4.2,-1,0),0,14)])
hero_ride((-1.9,-3.4,0),0.,crank=1.2)
cam=(-1.0,-13.2,3.1); camera(cam,(1.2,50,16.5),27); area((-.6,-7.2,3.8),(-1.9,-3.4,1.2),1.8,80,(1,.84,.66))
save('h_castle',A1,A2)
