from common import *
s=reset(); world(top=(.010,.022,.10),hor=(.13,.09,.19)); haze(900,(.13,.09,.19))
M=OSM('dotonbori',34.66893,135.50085,0); P=list(M.polys('building'))
F=[facade('f1',lit=.34,shop=.5,cell=(2.2,3.4)),facade('f2',lit=.3,cell=(3.0,3.5),glassy=.6,pal=[(.12,.13,.15),(.3,.3,.3),(.2,.21,.23),(.45,.44,.42)],shop=1.0),facade('f3',lit=.35,cell=(1.7,3.4),win=(.15,.22,.86),pal=[(.4,.33,.28),(.25,.12,.09)],shop=1.1)]; RF=mat('roof',(.12,.12,.125),.8)
hf=lambda t,p,i:height(t,p,i,lambda a:random.choice([18,22,26,30,34]) if a>120 else random.choice([14,18,22]))
def sk(t,p,i): return any(-.8<y<27.2 and -170<x<330 for x,y in p)
buildings(P,F,RF,skip=sk,hfun=hf); rooftop(P,mat('rt',(.2,.2,.21),.6),hf,skip=sk,maxd=140)
# 川沿いで建物が抜けた所を埋める
random.seed(11); fill_=[]
for side in(0,1):
    x=-60
    while x<150:
        w=random.uniform(9,16); y0,y1=((-13,-1.2) if side==0 else (27.6,40)); 
        if not(34<x+w/2<50): fill_.append(({'height':str(random.uniform(17,33))},[(x,y0),(x+w-.4,y0),(x+w-.4,y1),(x,y1)],int(x*13+side*7+900)))
        x+=w
buildings(fill_,F,RF); 
# 水面
g=G('water'); tc=g.n('ShaderNodeTexCoord'); mp=g.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.55,1.5,1); g.t.links.new(tc.outputs['Object'],mp.inputs[0]); n1=g.n('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=1.1; n1.inputs['Detail'].default_value=2; g.t.links.new(mp.outputs[0],n1.inputs['Vector']); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.05; bp.inputs['Strength'].default_value=.55; g.t.links.new(n1.outputs[0],bp.inputs['Height']); g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); g.set('Base Color',(.006,.014,.014,1)); g.set('Roughness',.045); wm=finish(g)
poly_flat('w',[(-300,7),(400,7),(400,20),(-300,20)],-1.1,wm)
pv=ptex('pv','rectangular_paving',2.2,wet=1,puddle=.36,tint=(.9,.82,.76)); wd=mat('deck',(.16,.10,.06),.5)
for a,b in((-1.4,7),(20,27.6)): poly_flat('wk',[(-300,a),(400,a),(400,b),(-300,b)],-1.4,pv,1.4)
poly_flat('gn',[(-600,-600),(700,-600),(700,-1.3),(-600,-1.3)],0,pv); poly_flat('gn',[(-600,27.5),(700,27.5),(700,700),(-600,700)],0,pv)
ml=mat('rail',(.32,.33,.34),.3,1); lt=led('raill',(1,.62,.25),7)
for y,sg in((7.0,-1),(20.0,1)):
    box('rt',(50,y,1.1),(320,.07,.05),ml); box('rl',(50,y+sg*.02,.06),(320,.05,.04),lt)
    for k in(.3,.5,.7,.9): cyl('rw',(-110,y,k),(210,y,k),.007,ml,None,6)
    vs=[];fs=[]
    for i in range(214): 
        x=-110+i*1.5; n=len(vs); vs+=[(x+a*.02,y+b*.03,z) for z in(0,1.1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; fs+=[(n+j,n+(j+1)%4,n+4+(j+1)%4,n+4+j) for j in range(4)]
    meshobj('rp',vs,fs,ml); box('edge',(50,y+sg*-.05,-.55),(320,.12,1.1),mat('edge',(.2,.19,.18),.8))
# 戎橋（円形に広がった橋）
bc=mat('br',(.42,.40,.37),.6); bl=led('brl',(.55,.8,1),6)
box('bd',(41,13.5,3.1),(11,17,.7),bc,None,.1); lathe('bd2',[(8.0,2.8),(8.6,3.45),(8.6,3.5),(.01,3.5),(.01,2.8)],bc,None,'Z',64,(41,13.5,0),False)
for sg in(-1,1): cyl('bh',(41+sg*8.2*0-5.5*0,13.5,0),(41,13.5,0.01),.01,bc)
lathe('bg',[(8.45,4.55),(8.55,4.55),(8.55,4.62),(8.45,4.62)],ml,None,'Z',64,(41,13.5,0)); lathe('bgl',[(8.45,3.5),(8.47,3.5),(8.47,4.5),(8.45,4.5)],mat('bgl',(.5,.65,.7),.1,alpha=.25),None,'Z',64,(41,13.5,0)); lathe('bll',[(8.6,3.0),(8.68,3.0),(8.68,3.12),(8.6,3.12)],bl,None,'Z',64,(41,13.5,0))
for y in(7,20): 
    for i in range(9): box('st',(33.5-i*.34*0,0,-5),(.1,.1,.1),bc)
people([('Female_Adult_05',(35.2,11,3.5),2.6,-10),('Male_Adult_02',(34.6,13,3.5),3.0,-30),('Business_Female_01',(35,15.4,3.5),3.4,-50),('Male_Adult_05',(36.5,8.6,3.5),2.2,-5),('Female_Adult_12',(36.2,17.6,3.5),3.6,-22)])
# 看板（店名・広告は全部架空。面はGeminiで作成、枠と照明は3D）
def neon(name,c,e=9): return led('n_'+name,c,e)
YL=neon('y',(1,.30,.01),3.2); OR=neon('o',(1,.25,.03),8); WT=neon('w',(1,.93,.82),9)
Sx=[('night',17.6,18.2,11.5,1.25,1),('tako',17.6,9.4,11,1.0,0),('kani',29.0,14.2,9.6,1.0,0),('gekijo',38.6,15.6,8.6,1.05,0),
 ('kushi',50.2,9.6,11.6,1.15,0),('kanpai',50.2,18.6,11.6,1.0,0),('coffee',61.6,14.6,9.2,1.5,0),('kusuri',73.2,18.4,11.6,.95,0),('okono',73.2,9.6,11.4,.95,0),('soda',84.8,14.6,9,1.0,0),('watch',94.6,14,8.4,1.6,0),('tako',106.4,18,11.6,1.0,0),('kushi',106.4,9.4,11.4,1.1,0),('beni',118,14,8.6,1.5,0),('kanpai',130,17,11,1,0),('night',130,9,11,1.1,1),('gekijo',142,14,8,1,0),('kani',6.2,14.4,8.4,1.0,0),('okono',-4.6,15.6,10.6,.95,0),('kusuri',-4.6,8.2,10,.9,0)]
for n,x,z,w,e,ld in Sx: billboard(n,x,-.55,z,w,0,e*.92,led=bool(ld))
for n,x,z,w,e in(('okono',18,18.4,9.6,.95),('kushi',18,10.6,9.6,1.1),('beni',25.6,15,6,1.5),('kanpai',50,17,10,1),('kani',58,14,7.6,1),('kusuri',68,17,10,.95),('tako',68,9,10,1),('soda',78,14,8,1),('gekijo',88,14,8,1),('watch',98,14,8,1.5),('night',110,14,11,1.2),('coffee',121,14,8,1.4)): billboard(n,x,27.0,z,w,1,e*.92)
for i,(x,sd) in enumerate([(11.6,0),(23.9,0),(33.9,0),(43.6,0),(56.6,0),(66.7,0),(79.6,0),(89.8,0),(100,0),(112.6,0),(9.0,1),(12.2,1),(23.2,1),(30.4,1),(44.6,1),(54,1),(62.6,1),(73.6,1),(83,1),(93,1)]): blade(f'v{(i*3+sd)%8}',x,(.55 if sd==0 else 25.95),(6.4 if sd==0 else 8.2+(i%3)*2.6),(.82 if sd==0 else 1.35),1.05 if (i*3+sd)%8 not in(2,3,6,7) else 1.6)
# 1階の店先（暖簾・提灯・客席の写真質感）と庇
for y,rot in((-1.12,math.pi),(27.32,0)):
    r=empty('sf',(66,y,1.72)); r.rotation_euler.z=rot; imgplane('shop',180,3.44,1.55,r,(0,0,0),rep=180/15.7); box('hs',(66,y+(.55 if rot else -.55),3.62),(180,1.2,.14),mat('hisashi',(.06,.045,.035),.7)); box('hs2',(66,y+(1.13 if rot else -1.13),3.55),(180,.05,.22),mat('hisashi2',(.12,.07,.04),.6))
# 黄色い楕円の観覧車（川沿いの名物の形だけ・ロゴなし）
el=[(-0+4.2*math.copysign(abs(math.cos(a))**.6,math.cos(a)),9.5*math.copysign(abs(math.sin(a))**.75,math.sin(a))) for a in[2*math.pi*i/72 for i in range(72)]]
for k,yy in((1,27.0),(.9,27.0),(1,25.6),(.9,25.6)): tube('ew',[(37.5+x*k,yy,24+z*k) for x,z in el],.13,YL,None,False,cyc=True)
for i in range(0,72,6): x,z=el[i]; tube('es',[(37.5+x,25.6,24+z),(37.5+x,27,24+z)],.08,ml,None,False); box('eg',(37.5+x*.95,26.3,24+z*.95),(1.1,1.0,1.5),mat('gond',(.6,.32,.03),.3,emit=(1,.35,.02),es=.35),None,.2)
for i in range(6): tube('ex',[(34.5,26.3,17+i*2.6),(40.5,26.3,17+i*2.6)],.08,YL,None,False)
box('eb',(37.5,33.5,9),(9,12,18),F[1],None)
# 提灯の列
ln=led('chochin',(1,.16,.03),4.2)
for i in range(26):
    x=-16+i*1.7; bpy.ops.mesh.primitive_uv_sphere_add(radius=.23,location=(x,26.6,3.3-.12*(i%2)),segments=16,ring_count=10); o=bpy.context.object; o.scale=(1,1,1.3); o.data.materials.append(ln); o.data.shade_smooth()
cyl('lw',(-18,26.6,3.65),(29,26.6,3.65),.012,mat('blk',(.01,.01,.01),.3),None,6)
for x,y,z,p,c,sz in((27.5,2.5,13,1600,(.9,.75,.55),9),(14.5,2.5,12,1300,(1,.3,.2),8),(3.5,2.5,11,900,(.5,1,.6),7),(55,3,14,1200,(1,.45,.2),8),(27,24,13,700,(.4,.8,1),6),(56,24,14,1000,(1,.3,.2),8),(37.5,22,22,1100,(1,.7,.15),8),(80,8,12,1600,(1,.6,.5),10)): area((x,y,z),(x,13.5,-1),sz,p,c)
for x in range(-14,32,5): area((x,27.2,3.0),(x,23,0),1.6,95,(1,.72,.45)); area((x,-1,3.0),(x,3,0),1.6,150,(1,.66,.36))
people([('Female_Adult_14',(13,25.4,0),0,6),('Business_Male_01',(14,25.2,0),0,16),('Female_Adult_15',(20,24.6,0),math.pi,10),('Male_Adult_07',(8.4,4,0),math.pi,20),('Female_Adult_05',(15,3.4,0),0,12),('Male_Adult_17',(9.4,25.9,0),math.pi,26),('Business_Female_02',(27,24,0),0,3),('Male_Adult_05',(7.6,26.0,0),0,9),('Female_Adult_12',(8.4,26.3,0),0,19),('Business_Male_03',(17,23.4,0),math.pi,7),('Female_Adult_05',(23.5,22.6,0),0,15),('Male_Adult_02',(24.3,22.9,0),0,4),('Female_Adult_14',(32,24.6,0),math.pi,12),('Male_Adult_17',(12,5.2,0),0,10),('Female_Adult_15',(18.5,4.4,0),math.pi,20),('Male_Adult_02',(21,5.4,0),0,6),('Female_Adult_12',(24.5,3.6,0),math.pi,14),('Business_Female_01',(28,5.0,0),0,22),('Male_Adult_05',(32,4.2,0),math.pi,3)])
# 遊覧船
b=empty('boat',(19,14.0,-1.0)); ye=mat('boat',(.62,.33,.02),.3,coat=.7); wh_=mat('boatw',(.7,.7,.68),.35,coat=.5)
def hull(z0,z1,k0,k1,m):
    P=[(-6.2,1.45),(3.4,1.6),(5.4,1.05),(6.9,0),(5.4,-1.05),(3.4,-1.6),(-6.2,-1.45)]; n=len(P); vs=[(x*k0,y*k0,z0) for x,y in P]+[(x*k1,y*k1,z1) for x,y in P]; o=meshobj('hl',vs,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m,b); bevel(o,.06); return o
hull(-.3,.55,.86,1.0,ye); hull(.55,.72,1.0,1.015,wh_); hull(.70,.74,.93,.93,mat('deck',(.16,.10,.06),.5))
for i in range(7): box('se',(-5.0+i*1.25,0,.98),(.42,2.3,.1),mat('seat',(.035,.05,.10),.6),b,.03); box('sb',(-5.22+i*1.25,0,1.22),(.07,2.3,.5),mat('seat',(.035,.05,.10),.6),b,.03)
for sy in(-1,1):
    tube('rp',[(-6.1,sy*1.42,1.35),(3.3,sy*1.55,1.35),(5.2,sy*1.0,1.35),(6.6,0,1.35)],.022,mat('rail',(.32,.33,.34),.3,1),b,False)
    for x in(-6.1,-3,0,3.2): cyl('po',(x,sy*1.5,.7),(x,sy*1.5,1.35),.02,mat('rail',(.32,.33,.34),.3,1),b,8)
    for i in range(24): box('bl',(-6.0+i*.4,sy*(1.5+.004*i),.64),(.07,.06,.07),WT if i%2 else OR,b)
cyl('mast',(-5.9,0,.7),(-5.9,0,2.5),.03,mat('rail',(.32,.33,.34),.3,1),b,8); cyl('mast2',(5.6,0,.7),(5.6,0,2.3),.03,mat('rail',(.32,.33,.34),.3,1),b,8)
for i in range(17): t=i/16; bpy.ops.mesh.primitive_uv_sphere_add(radius=.11,location=(19-5.9+11.5*t,14,-1+2.45-.2*t-.55*math.sin(math.pi*t)),segments=12,ring_count=8); o=bpy.context.object; o.scale=(1,1,1.25); o.data.materials.append(led('chochin',(1,.16,.03),4.2))
hero_ride((2.0,22.3,0),0,crank=.7,tilt=.02)
cam=(-3.9,24.0,2.1); camera(cam,(26,12.6,8.6),24); area((-.4,20.4,4),(2.0,22.3,1.1),2,85,(1,.8,.62))
save('c_dotonbori',A1,A2)
