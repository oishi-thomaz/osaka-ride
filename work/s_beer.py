from su import *
s=reset(); sky_h(.95); haze(700,HZH); palN(); soko()
asp=ptex('asp','clean_asphalt',3.2,wet=1,puddle=.42,tint=(.72,.72,.78)); br=ptex('renp','rectangular_paving',2.2,wet=1,puddle=.36,tint=(.86,.56,.46)); poly_flat('rd',[(-80,-30),(80,-30),(80,5.5),(-80,5.5)],0,asp); poly_flat('mae',[(-80,5.5),(80,5.5),(80,80),(-80,80)],.0,br,.12); w=mat('line',(.62,.63,.62),.5); rects('ln',[(0,4.9,160,.14,0),(0,-6,160,.14,0)],.007,w)
def brick():
    g=G('akarenga'); tc=g.n('ShaderNodeTexCoord'); sx=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(tc.outputs['Object'],sx.inputs[0]); cx=g.n('ShaderNodeCombineXYZ'); g.put(cx.inputs[0],g.m2('ADD',sx.outputs[0],sx.outputs[1])); g.put(cx.inputs[1],sx.outputs[2]); b=g.n('ShaderNodeTexBrick'); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=.23; b.inputs['Row Height'].default_value=.075; b.inputs['Mortar Size'].default_value=.007; b.inputs['Color1'].default_value=(.36,.085,.040,1); b.inputs['Color2'].default_value=(.24,.050,.026,1); b.inputs['Mortar'].default_value=(.20,.16,.13,1); g.t.links.new(cx.outputs[0],b.inputs['Vector']); no=g.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.6; no.inputs['Detail'].default_value=7; g.t.links.new(tc.outputs['Object'],no.inputs['Vector']); g.set('Base Color',g.mix(g.m2('MULTIPLY',no.outputs[0],.55),b.outputs[0],(.10,.028,.018))); g.set('Roughness',.82); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.02; g.put(bp.inputs['Height'],g.m2('SUBTRACT',1,b.outputs[1])); g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); return finish(g)
RG=brick(); SC=mat('ishiob',(.50,.44,.37),.7); gl=led('bgl',(1,.64,.30),2.2); FRb=mat('madow',(.10,.05,.03),.5); RFb=mat('yaneb',(.06,.062,.07),.5)
B=MB(place(-6,15,.12)); W,D,H=17.,30.,9.2; hw=W/2
B.box((0,D/2,H/2),(W,D,H),RG); B.T=place(-6,15+D/2,.12); gable(B,W,D,H,4.6,RFb,.35,RG); B.T=place(-6,15,.12)
for a,b in(((-hw-.3,H-.1),(0,H+4.75)),((hw+.3,H-.1),(0,H+4.75))): B.beam((a[0],-.16,a[1]),(b[0],-.16,b[1]),.42,.36,SC)
def arch(x,z,w,h,m,y=-.10,k=14):
    K=[(x+w/2*math.cos(math.pi*i/k),z+h-w/2+w/2*math.sin(math.pi*i/k)) for i in range(k+1)]; K=[(x+w/2,z)]+K+[(x-w/2,z)]; B.add([(p,y,q) for p,q in K],[tuple(range(len(K)))[::-1]],m); [B.beam((p[0],y-.06,p[1]),(q[0],y-.06,q[1]),.26,.20,SC) for p,q in zip(K,K[1:])]; B.box((x,y-.08,z-.1),(w+.5,.3,.22),SC)
    for i in range(1,4): B.box((x-w/2+w*i/4,y-.05,z+(h-w*.18)/2),(.06,.06,h-w*.18),FRb)
    for i in range(1,int(h/.62)): B.box((x,y-.05,z+i*.62),(w,.06,.05),FRb) if z+i*.62<z+h-w*.3 else None
arch(0,.15,3.4,4.4,gl); [arch(u*5.4,1.3,2.0,3.6,gl) for u in(-1,1)]; [arch(x,6.2,1.7,3.0,gl) for x in(-5.4,-1.8,1.8,5.4)]
K=[(1.0*math.cos(i*.2618),-.12,H+2.0+1.0*math.sin(i*.2618)) for i in range(24)]; B.add(K,[tuple(range(24))[::-1]],gl); [B.beam(K[i],K[(i+1)%24],.24,.2,SC) for i in range(24)]
for x in(-hw+.35,-3.6,3.6,hw-.35): B.box((x,-.14,H/2),(.62,.34,H),RG); B.box((x,-.18,H+.05),(.8,.44,.28),SC)
for z in(.35,5.35,H-.25): B.box((0,-.10,z),(W+.1,.26,.24),SC)
for i in range(7): # 側面の窓
    y=3+i*4; B.box((hw+.05,y,5.2),(.10,1.7,3.4),gl); B.box((hw+.10,y,7.0),(.2,2.1,.28),SC); B.box((hw+.10,y,3.4),(.2,2.1,.2),SC); [B.box((hw+.12,y+q,5.2),(.05,.06,3.4),FRb) for q in(-.4,.0,.4)]; B.box((hw+.14,y+2,H/2),(.32,.6,H),RG)
B.box((0,-.30,5.35),(6.4,.16,1.16),mat('kanb_b',(.035,.018,.014),.35,coat=.4)); [B.box((0,-.36,5.35+q*.55),(6.4,.08,.06),GD) for q in(-1,1)]; [B.box((q*3.18,-.36,5.35),(.06,.08,1.16),GD) for q in(-1,1)]; B.done('kojo'); M=place(-6,15,.12); text('BREWERY',.86,M@V((0,-.40,5.35)),led('brt',(1,.70,.30),4.5),(math.pi/2,0,0),.06,font=SERIF)
# 発酵タンク：銀色の縦すじの筒が2列
g=G('tank'); tc=g.n('ShaderNodeTexCoord'); g.set('Base Color',(.62,.63,.66,1)); g.set('Metallic',.85); g.set('Roughness',.30); TK=finish(g); TR=mat('tanks',(.42,.43,.46),.35,.8); B=MB(); PK=[]
for r in range(2):
    for i in range(7):
        x=8.4+i*5.9; y=26+i*2.1+r*6.4; h=20.5; R_=2.65; B.pole((x,y,2.2),(x,y,h),R_,TK,None,40); B.pole((x,y,h),(x,y,h+1.3),R_,TK,.5,40); B.pole((x,y,2.2),(x,y,.6),R_,TK,.7,40); [B.pole((x+R_*1.01*math.cos(a*.1964),y+R_*1.01*math.sin(a*.1964),2.4),(x+R_*1.01*math.cos(a*.1964),y+R_*1.01*math.sin(a*.1964),h-.1),.045,TR,None,5,False) for a in range(32)]; [B.pole((x,y,z),(x,y,z+.18),R_+.07,TR,None,40) for z in(6.5,11,15.5,20.2)]; [B.box((x+a*2.0,y+b*2.0,1.1),(.3,.3,2.2),TR) for a in(-1,1) for b in(-1,1)]; B.box((x,y,h+2.3),(2.2,2.2,.1),TR); PK.append((x,y,h+2.5,4))
        if i<6: B.beam((x,y,h+2.3),(x+5.9,y+2.1,h+2.3),1.0,.10,TR); [B.beam((x,y+q,h+z),(x+5.9,y+2.1+q,h+z),.05,.05,TR) for q in(-.5,.5) for z in(2.9,3.4)]
for z in(3.4,4.2,5.0): B.pipe([(5.5,23.0,z),(8,23.2,z),(48,37,z)],.16,TR,8)
B.done('tank'); bulbs('tkl',PK,bmats(1.8),.22); 
for i in range(6): x=8+i*6; y=20+i*2.1; spot((x,y-1.5,.3),(x+.6,y+6,14),15000,[(1,.70,.36),(.62,.76,1)][i%2],1.2)
for x in(-13,-8.4,-3.6,1.0): spot((x,11.6+.12*x,.3),(x*.95,15.2,7),1700,(1,.72,.42),1.6)
# 樽と桜、街灯
wd=woodmat('taru',(.14,.075,.035),(.36,.22,.11),.55,(3,3,8)); B=MB(); ho=mat('taga',(.10,.09,.08),.4,.6)
def barrel(x,y,z,rz=0):
    n=8; P=[(.36+.10*math.sin(math.pi*i/n),i/n*1.05) for i in range(n+1)]
    for (r0,h0),(r1,h1) in zip(P,P[1:]): B.pole((x,y,z+h0),(x,y,z+h1),r0,wd,r1,20,False)
    [B.pole((x,y,z+h),(x,y,z+h+.05),.36+.10*math.sin(math.pi*h/1.05)+.012,ho,None,20) for h in(.10,.33,.68,.92)]; B.pole((x,y,z+1.0),(x,y,z+1.03),.34,wd,None,20)
for i in range(4): barrel(-12.6+i*.98,8.6,.12)
for i in range(3): barrel(-12.1+i*.98,8.6,1.18)
barrel(-11.6,8.6,2.24); barrel(-11.6+.0,8.6,2.24); [barrel(3.0+i*.98,9.6,.12) for i in range(2)]
B.done('taru'); spot((-11,6.2,.3),(-11.2,8.6,1.6),190,(1,.76,.46),1.5)
sakuras([(-15.8,9.6,.12,8.0),(6.4,12.0,.12,7.6),(15,13.5,.12,8.4),(24,17,.12,8.4),(-24,12,.12,9),(33,20,.12,9)],17000,.06,4); [spot((x+dx,y-2.2,.3),(x,y,6),1150,(1,.74,.78),1.9) for x,y,dx in((-15.8,9.6,2),(6.4,12,-1.6),(15,13.5,-1),(24,17,-1))]
for x in(-9,2,13,24): lamp((x,6.4,.12),4.4,0,0,380,style='ball')
B=MB(); [B.box((x,6.0,.55),(.08,.08,.9),BK) for x in[-40+i*2 for i in range(45)] if abs(x+6)>4]; B.box((-26,6.0,.95),(32,.06,.06),BK); B.box((24,6,.95),(52,.06,.06),BK); B.done(); petals_ground(-20,20,-4,12,.0,6000,2)
F=[facade('n1',lit=.55,power=1.5,shop=.4)]; R=random.Random(4); bl=[]
for i in range(34): x=R.uniform(-150,150); y=R.uniform(80,190); a,b,h=R.uniform(10,24),R.uniform(9,16),R.choice([8,10,13,22,38]); bl.append(({'height':str(h)},[(x,y),(x+a,y),(x+a,y+b),(x,y+b)],i*37+5))
buildings(bl,F,mat('roof',(.12,.12,.125),.8)); STEAM=1
people([('Female_Adult_14',(1.2,7.6,.12),math.pi,5),('Male_Adult_17',(2.0,7.9,.12),math.pi,14),('Business_Male_01',(-2.6,8.8,.12),1.57,20)])
hero_ride((-1.6,1.6,0),0.,crank=1.2)
cam=(-2.0,-8.0,1.8); camera(cam,(.4,16,7.4),20); area((-.6,-2.6,3.8),(-1.6,1.6,1.2),1.8,90,(1,.84,.70))
save('s_beer',A1,A2)
