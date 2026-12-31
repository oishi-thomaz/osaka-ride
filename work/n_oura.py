from nw import *
s=reset(); sky_n(); haze(700,HZN); palN(); soko()
WT=mat('sirok',(.80,.77,.70),.7); CG=mat('rokus',(.16,.34,.27),.45,.25,emit=(.10,.42,.28),es=.16); DS=mat('syoin',(.085,.075,.07),.6); TR=mat('fuchi',(.62,.58,.50),.6); RFk=mat('kawaraO',(.06,.062,.07),.5); ZF=6.0; Y0=9.0; YS=-7.; YE=7.; ys=lambda y:0 if y<YS else ZF if y>YE else ZF*(y-YS)/(YE-YS)
B=MB(place(0,Y0,ZF))
B.box((0,9,2.6),(12.6,18,5.2),WT); B.box((0,9,6.6),(5.4,18,3.6),WT); B.__setattr__('T',place(0,Y0+9,ZF)); gable(B,5.6,18,8.4,3.2,RFk,.25,WT); B.__setattr__('T',place(0,Y0,ZF)); 
for u in(-1,1): B.add([(u*2.7,-.1,7.0),(u*6.6,-.1,5.1),(u*6.6,18.2,5.1),(u*2.7,18.2,7.0)],[(0,1,2,3) if u>0 else (3,2,1,0)],RFk); B.add([(u*2.7,-.02,5.1),(u*6.4,-.02,5.1),(u*2.7,-.02,7.0)],[(0,1,2) if u>0 else (2,1,0)],WT)
for x0,x1,z0,z1 in((-6.65,-2.7,5.12,7.05),(6.65,2.7,5.12,7.05),(-2.95,0,8.25,11.55),(2.95,0,8.25,11.55)): B.beam((x0,-.10,z0),(x1,-.10,z1),.30,.26,TR)
def lancet(x,w,z0,z1,g,fr=.16,y=-.06,rays=True):
    "尖頭アーチの開口。左右の円弧の半径＝幅"
    K=[]; n=9; r=w
    for i in range(n+1): a=math.radians(60*i/n); K.append((x-w/2+r*math.cos(a),z1+r*math.sin(a)))
    K=[(x+w/2,z0)]+K; K+=[(2*x-p,q) for p,q in K[::-1]][1:]; B.add([(p,y,q) for p,q in K],[tuple(range(len(K)))[::-1]],g)
    for a,b in zip(K,K[1:]): B.beam((a[0],y-.05,a[1]),(b[0],y-.05,b[1]),fr,.16,TR)
    return K
def stained():
    g=G('stained'); tc=g.n('ShaderNodeTexCoord'); m=g.n('ShaderNodeMapping'); m.inputs['Scale'].default_value=(3.1,1,2.3); g.t.links.new(tc.outputs['Object'],m.inputs[0]); v=g.n('ShaderNodeTexVoronoi',distance='MANHATTAN'); v.inputs['Scale'].default_value=1; g.t.links.new(m.outputs[0],v.inputs['Vector']); e=g.n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); e.inputs['Scale'].default_value=1; g.t.links.new(m.outputs[0],e.inputs['Vector']); sp=g.n('ShaderNodeSeparateColor'); g.t.links.new(v.outputs['Color'],sp.inputs[0]); r=g.n('ShaderNodeValToRGB'); r.color_ramp.interpolation='CONSTANT'; el=r.color_ramp.elements; cs=[(1,.25,.04),(.05,.16,.95),(1,.55,.10),(.75,.02,.03),(.04,.45,.22),(1,.70,.30),(.30,.05,.6)]; el[0].color=(*cs[0],1); el[1].position=1/7; el[1].color=(*cs[1],1); [setattr(el.new(i/7),'color',(*cs[i],1)) for i in range(2,7)]; g.t.links.new(sp.outputs[0],r.inputs[0]); g.t.links.new(r.outputs[0],g.b.inputs['Emission Color']); g.put(g.b.inputs['Emission Strength'],g.m2('MULTIPLY',g.m2('GREATER_THAN',e.outputs[0],.06),2.6)); g.set('Base Color',(.01,.01,.01,1)); return finish(g)
SGm=stained(); IN=led('oku_o',(1,.60,.27),1.6)
lancet(0,2.3,0,2.5,IN,.30); [lancet(u*4.55,1.55,0,2.3,IN,.24) for u in(-1,1)]; [B.box((u*.62,-.10,1.35),(1.0,.08,2.7),mat('tobiraO',(.16,.06,.025),.45,coat=.3)) for u in(-1,1)]; [B.box((u*.62,-.15,z),(.7,.05,.06),GD) for u in(-1,1) for z in(.5,1.35,2.2)]; [B.box((u*.10,-.16,1.3),(.05,.06,.3),GD) for u in(-1,1)]
[lancet(u*4.55,1.25,.0,2.1,DS,.10,-.10) for u in(-1,1)]
[lancet(x,1.0,5.6,7.1+(.45 if x==0 else 0),SGm,.13) for x in(-1.45,0,1.45)]; [lancet(u*4.4,.85,4.1,5.0,SGm,.11) for u in(-1,1)]
n=28; K=[(0+.62*math.cos(i*2*math.pi/n),-.08,9.6+.62*math.sin(i*2*math.pi/n)) for i in range(n)]; B.add(K,[tuple(range(n))[::-1]],SGm); [B.beam(K[i],K[(i+1)%n],.16,.16,TR) for i in range(n)]
for x in(-6.3,-2.75,2.75,6.3): h=5.2 if abs(x)>3 else 8.6; B.box((x,-.18,h/2),(.55,.5,h),WT); B.box((x,-.18,h+.1),(.72,.66,.22),TR); B.pole((x,-.18,h+.2),(x,-.18,h+1.7),.27,WT,.02,8); B.box((x,-.18,h+1.8),(.05,.05,.34),DS); B.box((x,-.18,h+1.85),(.22,.05,.05),DS)
B.box((0,-.12,4.75),(12.8,.26,.22),TR)
# 八角の塔
def octo(z0,r0,z1,r1,m): B.pole((0,1.7,z0),(0,1.7,z1),r0,m,r1,8,False)
B.box((0,1.7,10.4),(2.5,2.5,2.6),WT); octo(11.6,1.28,14.0,1.16,WT); octo(14.0,1.42,14.25,1.42,TR); octo(14.25,1.30,20.6,.05,CG)
for k in range(8): a=k*math.pi/4+math.pi/8; T0=B.T; B.T=T0@Matrix.Translation((0,1.7,0))@Matrix.Rotation(a,4,'Z'); B.box((0,-1.16,12.75),(.46,.10,1.55),DS); [B.box((0,-1.22,12.1+q*.16),(.42,.06,.05),CG) for q in range(9)]; B.T=T0
B.box((0,1.7,21.3),(.09,.09,1.5),GD); B.box((0,1.7,21.55),(.62,.09,.09),GD); B.done('tenshu')
for u in(-1,1):
    for k in range(5): area((u*2.4,YS+k*2.8,ys(YS+k*2.8)+1.5),(u*.6,YS+k*2.8+.5,ys(YS+k*2.8)),.6,38,(1,.66,.30))
text('天主堂',.42,(0,Y0-.22,ZF+4.95),mat('tent',(.10,.08,.06),.6),depth=.02,font=SERIF)
# 石段：y=-5 → 6.6（z 0→6）
SM=mat('ishidan',(.40,.33,.25),.42); SE=mat('dansaki',(.56,.48,.37),.5); N=30; YS=-7.; YE=7.; ys=lambda y:0 if y<YS else ZF if y>YE else ZF*(y-YS)/(YE-YS)
for i in range(N): z=ZF*(i+1)/N; y=YS+(YE-YS)*i/N; box('dan',(0,(y+YE+4)/2,z-ZF/N/2),(5.2,YE+4-y,ZF/N),SM); box('ds',(0,y-.0,z-.02),(5.2,.05,.04),SE)
B=MB(); BR=mat('tesuo',(.16,.15,.14),.4,.5); SW=ptex('ishig','stone_pavers',1.2,tint=(.62,.56,.48))
for u in(-1,1):
    for j in range(14): y=YS+j; z=ys(y+1); B.box((u*2.95,y+.5,z/2-.1),(.7,1.02,z+.75),ST); B.box((u*2.95,y+.5,z+.32),(.82,1.02,.12),TR)
    B.pipe([(u*2.55,YS-.2,.95),(u*2.55,YE,ZF+.95)],.035,BR,8); B.pipe([(u*2.55,YS-.2,.55),(u*2.55,YE,ZF+.55)],.02,BR,6); [B.pole((u*2.55,YS+i*1.4,ys(YS+i*1.4)),(u*2.55,YS+i*1.4,ys(YS+i*1.4)+.95),.022,BR,None,8) for i in range(11)]
    K=[(u*2.95,y,ys(y)+.42) for y in range(-7,8)]; B.pipe(K,.03,led('teline',(1,.66,.30),6),6)
    B.box((u*9.5,2,2.9),(12.4,1.0,5.9),ST); B.box((u*9.5,8,5.8),(12.4,12,.4),ST)
B.pipe([(0,YS-.2,.95),(0,YE,ZF+.95)],.035,BR,8); [B.pole((0,YS+i*1.4,ys(YS+i*1.4)),(0,YS+i*1.4,ys(YS+i*1.4)+.95),.022,BR,None,8) for i in range(11)]; B.done('tesuri')
poly_flat('hiro',[(-60,-60),(60,-60),(60,-7),(-60,-7)],0,ptex('pv','rectangular_paving',2.2,wet=1,puddle=.44,tint=(.80,.76,.72))); poly_flat('ue',[(-5,7),(5,7),(5,12),(-5,12)],ZF+.01,SM)
for u in(-1,1):
    palm((u*3.6,7.4,ZF),4.6,3+u,(0,-1.6,420)); palm((u*5.6,7.9,ZF),3.9,8+u,(0,-1.6,330)); 
    for i,(x,y,h) in enumerate(((5,-3.5,3.2),(6.8,-1.5,4),(4.9,1.2,4.6),(8.5,.5,5),(11,-2,5),(7.4,4.4,6.2),(12,4,7))): leafy('ki',(u*x,y,0),1.9+.12*i,h+1.6,4200,(.045,.085,.03),i*3+u,.12); spot((u*(x-1.1),y-2.0,.4),(u*x,y,h),240,(1,.72,.36),1.5)
    L=[]; R=random.Random(u+3)
    for i in range(420): t=R.random(); L.append((u*(3.5+R.uniform(0,1.6)),-7+t*13,ys(-7+t*13)+.5+R.uniform(0,.7),R.choice([0,4,4])))
    bulbs('ld',L,bmats(1.6),.022)
from terra import Terra,land,town
for i in range(30): R=random.Random(i); leafy('uk',(R.uniform(-34,34),R.uniform(22,40),ZF),R.uniform(3,5),R.uniform(7,13),1100,(.014,.026,.012),i,.3)
for x,p in((-4.8,1500),(4.8,1500),(0,1300)): spot((x,1.6,ZF+.3),(x*.35,Y0,ZF+6.5),p,(1,.86,.64),1.5)
spot((0,3.5,ZF+.4),(0,Y0+1.7,ZF+17),5200,(.78,1,.84),.5); spot((-3,3.8,ZF+.4),(0,Y0+1.5,ZF+13),2200,(1,.90,.72),.6); spot((3,3.8,ZF+.4),(0,Y0+1.5,ZF+13),2200,(1,.90,.72),.6)
for u in(-1,1): B=MB(place(u*3.9,-8.4,0)); B.box((0,0,1.0),(.8,.8,2.0),ST); B.box((0,0,2.1),(.96,.96,.2),TR); B.done(); lamp((u*4.6,-9.6,0),4.2,0,0,260,style='ball')
people([('Female_Adult_14',(-1.3,1.2,ys(1.2)),math.pi/2,18),('Female_Adult_12',(1.5,8.6,ZF),-1.57,-14),('Business_Male_01',(-3.4,-9.2,0),math.pi/2,-26)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(1.05,-4.6,ys(-4.6)); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:1.22,z=lambda y:ys(y)+.04,y0=-4.6,dx=1.05)
cam=(-.25,-13.2,1.55); camera(cam,(0,Y0,ZF+4.6),23); area((2.2,-8.4,4.6),(1.05,-4.6,2.4),1.6,75,(1,.84,.66))
save('n_oura',A1,A2)
