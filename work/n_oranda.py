from nw import *
from terra import *
s=reset(); sky_n(); haze(1500,HZN); palN(); soko()
SL=.125; zs=lambda y:SL*max(-14,min(46,y)); PZ=zs
pv=ptex('pvO','stone_pavers',1.7,wet=1,puddle=.38,tint=(.80,.75,.68)); vs=[(x,y,zs(y)) for y in range(-16,60,2) for x in(-3.6,3.6)]; o=meshobj('saka',vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(37)],pv)
def stonewall(name,c1,c2,sc=3.1):
    g=G(name); tc=g.n('ShaderNodeTexCoord'); v=g.n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); w=g.n('ShaderNodeTexVoronoi'); 
    for n in(v,w): n.inputs['Scale'].default_value=sc; g.t.links.new(tc.outputs['Object'],n.inputs['Vector'])
    sp=g.n('ShaderNodeSeparateColor'); g.t.links.new(w.outputs['Color'],sp.inputs[0]); e=g.m2('LESS_THAN',v.outputs[0],.022); g.set('Base Color',g.mix(e,g.mix(sp.outputs[0],c1,c2),(.02,.022,.016))); g.set('Roughness',.88); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.09; no=g.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=12; g.t.links.new(tc.outputs['Object'],no.inputs['Vector']); g.put(bp.inputs['Height'],g.m2('ADD',g.m2('MINIMUM',v.outputs[0],.14),g.m2('MULTIPLY',no.outputs[0],.05))); bp.inputs['Strength'].default_value=1; g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); return finish(g)
IG=stonewall('igaki',(.18,.17,.145),(.40,.37,.31)); br=G('renga'); tc=br.n('ShaderNodeTexCoord'); sx=br.n('ShaderNodeSeparateXYZ'); br.t.links.new(tc.outputs['Object'],sx.inputs[0]); cx=br.n('ShaderNodeCombineXYZ'); br.put(cx.inputs[0],br.m2('ADD',sx.outputs[0],sx.outputs[1])); br.put(cx.inputs[1],sx.outputs[2]); b=br.n('ShaderNodeTexBrick'); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=.22; b.inputs['Row Height'].default_value=.075; b.inputs['Mortar Size'].default_value=.006; b.inputs['Color1'].default_value=(.30,.075,.035,1); b.inputs['Color2'].default_value=(.42,.13,.06,1); b.inputs['Mortar'].default_value=(.30,.27,.23,1); br.t.links.new(cx.outputs[0],b.inputs['Vector']); br.t.links.new(b.outputs[0],br.b.inputs['Base Color']); br.set('Roughness',.8); RG=finish(br)
B=MB(); WLc=mat('siroO',(.70,.67,.61),.75); CAP=mat('kasa',(.075,.08,.09),.45)
def slopewall(x,w,y0,y1,h,m,n=1): B.add([(x+a*w/2,y,zs(y)+q) for y in(y0,y1) for a,q in((-1,-1),(1,-1),(1,h),(-1,h))],[(0,1,2,3),(7,6,5,4),(3,2,6,7),(1,5,6,2),(4,0,3,7)],m)
for y in range(-14,58,4): # 右：石積み＋白塀＋瓦、左：煉瓦塀と生垣
    slopewall(3.95,.7,y,y+4,1.75,IG); slopewall(4.0,.34,y,y+4,2.95,WLc); B.add([(4.0+a,yy,zs(yy)+q) for yy in(y,y+4) for a,q in((-.36,2.93),(0,3.2),(.36,2.93))],[(0,1,4,3),(1,2,5,4)],CAP); [B.beam((4-.36,y+.3*i,zs(y+.3*i)+2.97),(4,y+.3*i,zs(y+.3*i)+3.24),.10,.07,CAP) for i in range(14)]
    if y<14: slopewall(-3.9,.5,y,y+4,1.55,RG); slopewall(-3.9,.62,y,y+4,1.66,ST) if False else [B.box((-3.9,y+1+i*2,zs(y+1+i*2)+1.6),(.62,2.0,.12),ST) for i in(0,1)]
    else: slopewall(-4.0,.8,y,y+4,2.5,IG)
for i in range(38): slopewall(-3.45,.16,-16+i*2,-14+i*2,.16,ST); slopewall(3.45,.16,-16+i*2,-14+i*2,.16,ST)
B.box((-3.55,3.4,zs(3.4)+.9),(.34,.34,1.9),mat('ishibumi',(.30,.28,.25),.8)); B.done('hei'); text('オランダ坂',.27,(-3.55,3.4-.18,zs(3.4)+1.0),mat('hori',(.02,.018,.016),.7),depth=.006,vertical=True,font=SERIF)
# 東山手の洋風住宅：下見板・よろい戸・寄棟の瓦
def yokan(x,y,z,w,d,h,rz,wall,shut,seed=0):
    g=led('yog',(1,.66,.32),2.2); T0=place(x,y,z,rz); B=MB(T0); B.box((0,d/2,h/2),(w,d,h),wall); fr=mat('waku',(.74,.72,.66),.5); [B.box((0,-.02,.18+i*.21),(w+.02,.05,.02),mat('kage',(.20,.19,.18),.8)) for i in range(int(h/.21))]; [B.box((u*w/2,-.03,h/2),(.2,.14,h),fr) for u in(-1,1)]
    n=max(2,int(w/2.3)); R=random.Random(seed)
    for f in range(int(h/3)): [shutter(B,-w/2+(i+.5)*w/n,-.02,1.75+f*3.05,.85,1.55,shut,g if R.random()<.85 else BK,fr) for i in range(n)]
    B.T=T0@Matrix.Translation((0,d/2,0)); hip(B,w,d,h,2.0,CAP,.7,rm=mat('kasa2',(.12,.125,.14),.4)); B.box((w*.2,.6,h+2.1),(.7,.7,1.7),RG); B.box((w*.2,.6,h+3.0),(.9,.9,.14),ST); B.done('yokan')
wA=mat('w1',(.62,.60,.54),.65); wB=mat('w2',(.34,.45,.47),.65); wC=mat('w3',(.62,.52,.34),.65); sA=mat('s1',(.05,.17,.13),.5); sB=mat('s2',(.08,.13,.20),.5); sC=mat('s3',(.20,.07,.04),.5)
ZR=2.0
yokan(4.75,3.5,zs(3.5)+ZR,8.5,8,6.2,-math.pi/2,wA,sA,1); yokan(4.75,14,zs(14)+ZR,8.5,8,6.2,-math.pi/2,wB,wA,2); yokan(4.75,24.5,zs(24)+ZR,8.5,8,6.2,-math.pi/2,wC,sC,3); yokan(4.75,35.5,zs(35)+ZR,8.5,8,6.2,-math.pi/2,wA,sB,4)
yokan(-5.4,20,zs(20)+1.4,9,8,6.2,math.pi/2,wC,sA,5); yokan(-5.4,31,zs(31)+1.4,9,8,6.2,math.pi/2,wA,sC,6); yokan(0,50,zs(46)+.2,11,8,6.4,0,wB,wA,7)
for x,y in((3.2,9.2),(-3.15,13.6),(3.2,21),(-3.15,28),(3.2,34)): lamp((x,y,zs(y)),4.3,0,0,620,style='ball')
for x,y in((3.2,-1.5),(-3.1,5)): q=point((x,y,zs(y)+3.6),170,(1,.72,.42),.2); q.visible_glossy=False
for i,(x,y,r,h) in enumerate(((-6.2,-2,2.0,5),(-6.4,4.4,2.3,6.5),(-6.0,10,2.0,6),(-6.4,14.6,2.0,6),(6.4,-5,2.0,6),(5.6,19.6,1.4,7),(5.6,30,1.4,7.5))): leafy('kO',(x,y,zs(y)),r,h,4200,(.04,.075,.028),i,.13); spot((x+(1.6 if x<0 else -1.6),y-1.5,zs(y)+1.9),(x,y,zs(y)+h),210,(1,.74,.40),1.6)
B=MB(); po=mat('dench',(.16,.15,.14),.8); P=[]
for y in(-6,10,26,42): B.pole((-3.35,y,zs(y)),(-3.35,y,zs(y)+8.2),.14,po,.10,12); B.box((-3.35,y,zs(y)+7.7),(1.4,.09,.09),po); P.append([(-3.35+u,y,zs(y)+7.8) for u in(-.6,0,.6)])
for a,b in zip(P,P[1:]):
    for p,q in zip(a,b): B.pipe([V(p).lerp(V(q),t/8)-V((0,0,.5*4*(t/8)*(1-t/8))) for t in range(9)],.012,BK,4)
B.done('dench'); YL=led('ryel',(1,.47,.028),2.6); RD=led('rred',(1,.05,.014),2.6); [lamps(strings((-3.9,y,zs(y)+5.6),(3.9,y+1,zs(y)+5.6),7,.5,None,.23),YL if k%2 else RD,.23) for k,y in enumerate((8,15,22.5,30.5))]
T=Terra(32.7368,129.8728,120); land(T,5200,50,cy=2400,zoff=-22,sea=False,hole=100); town(T,15000,near=110,zoff=-22,pt=1.,power=1.6,rmax=3000,skip=lambda x,y:y<80 or abs(x)<12 and y<110)
people([('Female_Adult_14',(1.6,9.5,zs(9.5)),-1.57,5),('Female_Adult_12',(2.2,9.8,zs(9.8)),-1.57,20),('Business_Male_01',(-1.8,18,zs(18)),1.57,14)])
hero_ride((-.75,.2,zs(.2)),math.pi/2,crank=1.2,pitch=math.atan(SL)); RIDE=dict(z=zs,sl=math.atan(SL))
cam=(.55,-5.0,1.05); camera(cam,(.35,14,4.6),24); area((1.4,-2.6,3.4),(-.75,.2,1.2),1.6,60,(1,.84,.66))
save('n_oranda',A1,A2)
