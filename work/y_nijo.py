from wa import *
s=reset(); sky_dusk(); haze(900,(.15,.085,.13)); pal(); soko()
g=G('ishigaki'); tc=g.n('ShaderNodeTexCoord'); mp=g.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.75,.75,1.15); g.t.links.new(tc.outputs['Object'],mp.inputs[0]); a=g.n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE',distance='CHEBYCHEV') if False else g.n('ShaderNodeTexBrick'); a.inputs['Scale'].default_value=1.; a.inputs['Mortar Size'].default_value=.022; a.inputs['Brick Width'].default_value=1.05; a.inputs['Row Height'].default_value=.72; a.offset=.42; a.squash=.8; a.inputs['Bias'].default_value=0
cx=g.n('ShaderNodeCombineXYZ'); sx=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(mp.outputs[0],sx.inputs[0]); g.put(cx.inputs[0],g.m2('ADD',sx.outputs[0],sx.outputs[1])); g.put(cx.inputs[1],sx.outputs[2]); wa_=g.n('ShaderNodeTexNoise'); wa_.inputs['Scale'].default_value=1.1; g.t.links.new(tc.outputs['Object'],wa_.inputs['Vector']); vm=g.n('ShaderNodeVectorMath',operation='ADD'); g.t.links.new(cx.outputs[0],vm.inputs[0]); sc=g.n('ShaderNodeVectorMath',operation='SCALE'); sc.inputs[3].default_value=.22; g.t.links.new(wa_.outputs[1],sc.inputs[0]); g.t.links.new(sc.outputs[0],vm.inputs[1]); g.t.links.new(vm.outputs[0],a.inputs['Vector'])
a.inputs['Color1'].default_value=(.20,.18,.145,1); a.inputs['Color2'].default_value=(.42,.38,.31,1); a.inputs['Mortar'].default_value=(.02,.018,.015,1); no=g.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=7; no.inputs['Detail'].default_value=6; g.t.links.new(tc.outputs['Object'],no.inputs['Vector']); g.set('Base Color',g.mix(g.m2('MULTIPLY',no.outputs[0],.55),a.outputs[0],(.10,.09,.075))); g.set('Roughness',.82); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.12; g.put(bp.inputs['Height'],g.m2('ADD',g.m2('SUBTRACT',1,a.outputs[1]),g.m2('MULTIPLY',no.outputs[0],.4))); g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); IS=finish(g)
# 門：石垣の間に木の大扉、上に白壁の櫓
def batter(B,x0,x1,y0,y1,z0,z1,m,b=.7): B.add([(x0-b*(x0<x1 and x0<0 and x0<-8),y0-b,z0),(x1+b*(x1>8),y0-b,z0),(x1+b*(x1>8),y1,z0),(x0-b*(x0<-8),y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
B=MB()
batter(B,-16,-5.2,0,8,0,5.4,IS); batter(B,5.2,16,0,8,0,5.4,IS)
B.box((0,3,5.1),(10.8,6,.9),WD)
for x in(-5.0,-1.9,1.9,5.0): B.box((x,1.2,2.6),(.62,.62,5.2),WD); [B.box((x,.87,h),(.66,.04,.30),GD) for h in(.35,2.6,4.55)]
for u in(-1,1):
    B.box((u*3.45,1.6,2.3),(2.5,.16,4.6),WD) # 脇の扉
    T0=B.T; B.T=place(u*1.6,1.5,0,u*1.15); B.box((-u*.85,0,2.3),(1.7,.16,4.6),WD); [B.box((-u*.85,-.10,h),(1.66,.05,.22),GD) for h in(.5,1.7,2.9,4.1)]; [B.box((-u*(.15+.28*q),-.11,.3+j*.42),(.07,.06,.07),GD) for q in range(6) for j in range(10)]; B.T=T0

B.box((0,3.6,7.6),(23,6.4,4.3),WP); B.box((0,.32,5.62),(23.2,.2,.42),WD)
for x,w in((-7.7,3.6),(0,8.2),(7.7,3.6)): # 出格子窓
    B.box((x,.36,7.55),(w,.14,1.75),BK); [B.box((x-w/2+w*i/int(w/.36),.24,7.55),(.15,.16,1.75),WD) for i in range(int(w/.36)+1)]; [B.box((x,.20,q),(w+.3,.22,.16),WD) for q in(6.62,8.48)]
B.box((0,.33,9.1),(23.1,.14,.16),WD)
B.T=place(0,3.6,0); irimoya(B,13.4,5.4,9.65,9.6,2.3,12.0,13.9,.55,pitch=.33,raft=(11.6,3.3,9.75),wallm=WP); 
for u in(-1,1): # 鯱
    K=[(u*10.1,0,14.5),(u*10.15,0,15.1),(u*9.95,0,15.7),(u*9.55,0,16.2)]; [B.pole(p,q,r,TLR,r2,8) for p,q,r,r2 in zip(K,K[1:],(.34,.30,.20),(.30,.20,.05))]; B.add([(u*9.95,0,15.6),(u*9.3,.0,16.75),(u*9.0,0,16.0)],[(0,1,2),(2,1,0)],TLR)
B.T=Matrix()
# 両側へ続く石垣と白塀
for u in(-1,1):
    x0,x1=(16,90) if u>0 else (-90,-16); B.add([(x0,-.5,-2.5),(x1,-.5,-2.5),(x0,.6,4.2),(x1,.6,4.2),(x0,8,4.2),(x1,8,4.2)],[(0,1,3,2),(2,3,5,4)],IS); B.box(((x0+x1)/2,1.4,5.2),(74,.5,2.0),WP); B.grid(lambda i,j:V((x0+(x1-x0)*i,.55+.9*j,6.2+.45*j)),1,1,TL); B.grid(lambda i,j:V((x1+(x0-x1)*i,2.25-.8*j,6.2+.45*j)),1,1,TL); B.box(((x0+x1)/2,1.42,6.72),(74,.3,.22),TLR); [B.beam((x0+.33*i,.55,6.24),(x0+.33*i,1.4,6.68),.11,.08,TLR) for i in range(224)]
# 堀と橋、手前の歩道
poly_flat('hori',[(-90,-13),(90,-13),(90,0),(-90,0)],-2.0,water('mizu',.7,.02,(.004,.010,.014),.03))
B.box((0,-6.8,-.25),(11.5,13.6,.5),ST); 
for u in(-1,1):
    B.box((u*5.6,-6.6,1.06),(.22,13,.16),WD); B.box((u*5.6,-6.6,.55),(.12,13,.10),WD); [B.box((u*5.6,-.3-i*1.55,.6),(.26,.26,1.25),WD) for i in range(9)]; [B.box((u*5.6,-.3-i*1.55,1.26),(.30,.30,.10),GD) for i in range(9)]
    B.add([(u*5.7,-13.2,-2.5),(u*90,-13.2,-2.5),(u*90,-13.4,0),(u*5.7,-13.4,0)],[(0,1,2,3) if u<0 else (3,2,1,0)],IS); [B.box((u*(7+i*2.4),-13.9,.45),(.24,.24,.9),ST) for i in range(30)]; [B.box((u*(8.2+i*2.4),-13.9,h),(2.4,.07,.07),ST) for i in range(30) for h in(.42,.76)]
B.done('nijo')
pl=ptex('pl','stone_pavers',2.0,wet=1,puddle=.42,tint=(.86,.80,.74)); poly_flat('fr',[(-90,-60),(90,-60),(90,-13.4),(-90,-13.4)],0,pl); poly_flat('fr2',[(-5.4,-13.4),(5.4,-13.4),(5.4,6),(-5.4,6)],.012,pl)
for u in(-1,1): spot((u*13,-1.5,.2),(u*9,2,8),9000,(.70,.82,1),1.8); spot((u*22,-3,-1.6),(u*24,1,4.5),9000,(.10,.26,1),1.9); spot((u*38,-3,-1.6),(u*40,1,4.5),9000,(.08,.20,1),2.0); spot((u*56,-3,-1.6),(u*58,1,4.5),9000,(.08,.20,1),2.0)
spot((0,-7,.4),(0,2,8.4),9500,(1,.90,.74),1.7); spot((-3.8,-1.4,.3),(-3.6,1.6,4),700,(1,.66,.33),1.8); spot((3.8,-1.4,.3),(3.6,1.6,4),700,(1,.66,.33),1.8); point((0,3.6,3.4),260,(1,.62,.30),.3)
andon([(u*4.9,-1.2-i*2.0,.0) for i in range(7) for u in(-1,1)],.55,.27,5,30); andon([(u*(6.6+i*2.4),-14.6,0) for i in range(12) for u in(-1,1)],.44,.23,5,16)
for i,(x,y,h,c) in enumerate(((-18.5,9,8.5,0),(19,9,8.5,1),(-25,10,9,2),(26,10,9,0),(-33,10,9,1),(34,11,9,3),(-43,11,9,0),(44,11,9,2))): maple((x,y,4),h,20+i,c,12000,.13,light=(0,-4.5,1100))
for i in range(24): R=random.Random(i); leafy('bk',(R.uniform(-80,80),R.uniform(16,34),4),R.uniform(3,4.5),R.uniform(6,10),1300,(.02,.036,.014),i,.3)
for i,(x,y,h) in enumerate(((-3.4,15,6.5),(2.6,17,7),(-.4,24,8))): maple((x,y,0),h,440+i,i,9000,.12,light=(0,-3,900))
leaves_ground(-7,7,-22,-14,.004,320,4)
people([('Female_Adult_14',(2.6,-9,.02),1.57,5),('Male_Adult_17',(3.3,-9.3,.02),1.57,22),('Female_Adult_12',(-2.8,-5,.02),-1.57,12),('Business_Male_01',(-7.6,-15.6,0),0,10),('Female_Adult_05',(8.6,-15.9,0),math.pi,20),('Male_Adult_02',(.9,-2,.02),1.57,14)])
B,H=hero_ride((-1.0,-21.6,0),math.radians(74),crank=1.1,tilt=.02)
cam=(.8,-27.4,1.45); camera(cam,(.1,0,8.2),20); area((2.2,-26,3.8),(-1,-21.6,1.1),1.8,75,(1,.88,.76))
save('y_nijo',A1,A2)
