from common import *
s=reset(); world(); haze(1600)
M=OSM('skybldg',34.70525,135.49000,0); P=list(M.polys('building'))
F=[facade('f1',lit=.5),facade('f2',lit=.5,cell=(3.2,3.8),glassy=.6,pal=[(.12,.13,.15),(.3,.3,.3),(.2,.21,.23),(.45,.44,.42)])]; RF=mat('roof',(.12,.12,.125),.8)
buildings(P,F,RF,skip=lambda t,p,i:any((abs(x)<62 and -190<y<45) for x,y in p) or 'スカイ' in str(t.get('name')))
gl=facade('sky',pal=[(.10,.15,.22),(.09,.14,.21)],lit=.55,cell=(1.75,3.7),win=(.05,.10,.94),glassy=-1,power=1.15,warm=(1,.66,.34),cool=(.6,.78,1),coolf=.12,shop=1.0); al=mat('alp',(.62,.65,.68),.3,.5); wf=facade('sk2',pal=[(.62,.64,.66),(.6,.62,.65)],lit=.5,cell=(3.2,3.7),win=(.28,.3,.72),glassy=-1,power=1.5)
Hh=173
# 東西2棟（ガラス面＋白い段々の面）
for sg in(-1,1):
    x0,x1=sorted((sg*20,sg*49)); buildings([({},[(x0,-13),(x1,-13),(x1,15),(x0,15)],3)],[gl],RF,hfun=lambda *a:148)
    a0,a1=sorted((sg*20.0,sg*25.5)); 
    for i,(w,h) in enumerate(((5.5,64),(4.4,92),(3.2,120))): b0,b1=sorted((sg*19.8,sg*(19.8+w+1))); buildings([({},[(b0,-13.9+i*.25),(b1,-13.9+i*.25),(b1,-12),(b0,-12)],5)],[wf],al,hfun=lambda *a,h=h:h)
    for z in range(30,148,30): box('bd',(sg*34.5,-13.15,z),(29,.3,.35),al)
    for x in(20.15,48.85): box('cn',(sg*x,-13.1,74),(.5,.5,148),al)
    for i,(w,z0,z1) in enumerate(((29,148,154),(24,154,160),(19,160,166))): c=sg*(20+ (29-w)*0 + w/2); box('tp',(c,1,(z0+z1)/2),(w,28-i*1.5,z1-z0),wf,None,.1)
# 空中庭園の連結部（中央に円い穴）
R0=13.5; N=64; z0,z1=150,166
vs=[];fs=[]
def sqr(a): 
    c,s_=math.cos(a),math.sin(a); k=min(20.5/abs(c) if abs(c)>1e-6 else 1e9,15/abs(s_) if abs(s_)>1e-6 else 1e9); return k*c,k*s_
for i in range(N):
    a=2*math.pi*i/N; o=sqr(a); q=(R0*math.cos(a),R0*math.sin(a)*.98); 
    for z in(z0,z1): vs+=[(o[0],1+o[1],z),(q[0],1+q[1],z)]
for i in range(N):
    j=(i+1)%N; a,b=4*i,4*j; fs+=[(a,a+1,b+1,b),(a+2,b+2,b+3,a+3),(a+1,a+3,b+3,b+1),(a,b,b+2,a+2)]
g=G('under'); tc=g.n('ShaderNodeTexCoord'); sp=g.n('ShaderNodeSeparateXYZ'); g.t.links.new(tc.outputs['Object'],sp.inputs[0]); L=g.m2('MAXIMUM',g.m2('LESS_THAN',g.m2('FRACT',g.m2('DIVIDE',sp.outputs[0],2)),.05),g.m2('LESS_THAN',g.m2('FRACT',g.m2('DIVIDE',sp.outputs[1],2)),.05)); g.set('Base Color',g.mix(L,(.42,.45,.5),(.1,.11,.13))); g.set('Roughness',.35); g.set('Metallic',.4); meshobj('ring',vs,fs,finish(g))
bl=led('ringb',(.12,.35,1),9); wt=led('ringw',(1,.93,.8),7)
for z,m in((150.0,bl),(166.6,wt)): lathe('rl',[(R0-.02,z-.15),(R0+.3,z-.15),(R0+.3,z+.2),(R0-.02,z+.2)],m,None,'Z',96,(0,1,0))
box('fas',(0,-14.1,158),(41,.5,15.6),wf); box('fas2',(0,-14.5,165.6),(98,.4,.5),wt); box('fas3',(0,-14.5,150.4),(41,.4,.4),bl)
lathe('obs',[(14.5,166),(17,166),(17,168.4),(14.5,168.4)],mat('obsg',(.1,.14,.18),.1,emit=(.5,.7,1),es=.6),None,'Z',72,(0,1,0))
# 斜めのエスカレーター管と中央のエレベーター塔
tr=mat('truss',(.42,.45,.48),.35,.7)
def truss(a,b,r,m=tr,n=14):
    a,b=V(a),V(b); q=(b-a).to_track_quat('Z','Y'); L=(b-a).length; C=[(1,1),(1,-1),(-1,-1),(-1,1)]; P_=lambda k,i:a+q@V((C[k][0]*r,C[k][1]*r,L*i/n))
    for k in range(4): tube('t',[P_(k,0),P_(k,n)],.16,m,None,False,res=2)
    vs=[]
    for i in range(n):
        for k in range(4): tube('t',[P_(k,i),P_((k+1)%4,i+1)],.075,m,None,False,res=1)
truss((-20,-3,128),(-4,-9.5,152),1.3); truss((20,-3,128),(4,-9.5,152),1.3)
for a,b in(((-20,-3,128),(-4,-9.5,152)),((20,-3,128),(4,-9.5,152))): cyl('esc',a,b,.95,mat('escg',(.2,.3,.4),.1,emit=(.75,.88,1),es=1.1))
truss((0,9,0),(0,9,150),2.6,n=30); cyl('ev',(0,9,2),(0,9,150),1.5,mat('evg',(.2,.3,.4),.1,emit=(.6,.8,1),es=.35))
for z in(88,): 
    box('br',(0,2,z),(40,3.4,4.2),gl); 
for x in(-30,-10,10,30): area((x,-24,2),(x,-13,80),2,5200,(.55,.72,1))
area((0,-6,118),(0,1,150),16,9000,(.25,.45,1)); 
# 足元：公園の道
pv=ptex('pv','rectangular_paving',2.4,wet=1,puddle=.42,tint=(.85,.84,.88)); poly_flat('gnd',[(-1500,-900),(1500,-900),(1500,1500),(-1500,1500)],0,pv)
buildings([({},[(-48,-20),(48,-20),(48,-12.5),(-48,-12.5)],9)],[facade('pod',pal=[(.3,.32,.35),(.3,.3,.32)],lit=.8,cell=(3,5),glassy=2,shop=1.8)],al,hfun=lambda *a:9.5)
wl=[led('lw',(.10,.28,1),12),led('lw2',(1,.45,.12),12)]
Yr=-128
for i in range(9):
    for sg in(-1,1): 
        tree((sg*(9.5+(i%2)*.8),Yr+2+i*10,0),8.5,40+i*2+sg,leds=[wl[0]] if i%2 else wl,ledn=5200,leds_r=.017,trunkled=1)
        if i%2==0: lamp((sg*7.2,Yr+6+i*10,0),4.6,style='post',power=300,col=(1,.78,.5),globe=.2)
bush=mat('hedge',(.05,.10,.035),.9)
for sg in(-1,1): 
    for i in range(8): leafy('bs',(sg*8.6,Yr+7+i*10,-.6),1.5,1.0,1300,(.05,.09,.035),i+50*sg,.11,False)
BS=[]; Rt=random.Random(3); tx,ty=0,Yr+62
for i in range(5200): t=Rt.random()**.75; h=17*(1-t)+1; r=(5.4*t+.1)*(1+.1*math.sin(h*4)); a=Rt.uniform(0,6.283); BS.append((tx+r*math.cos(a),ty+r*math.sin(a),h,Rt.choice([0,0,4,4,1,2])))
cyl('tre',(tx,ty,.2),(tx,ty,18),5.3,hmat('treeg',(.02,.07,.03)),None,24,r2=.1); bulbs('ctr',BS,bmats(1.2),.085); cyl('sta',(tx,ty-.3,19),(tx,ty+.3,19),1.1,led('star',(1,.45,.06),12),None,5); area((tx,ty-6,8),(tx,ty-14,0),6,900,(1,.6,.28))
SB=[]; wd=mat('hut',(.16,.075,.03),.7); rfm=mat('hutr',(.09,.03,.025),.8); inn=led('huti',(1,.40,.10),1.1)
for sg in(-1,1):
    for i in range(5):
        x,y=sg*6.6,Yr+11.5+i*9.6; e=empty('ht',(x,y,0)); e.rotation_euler.z=-math.pi/2*sg; box('w',(0,.9,.55),(3.4,1.9,1.1),wd,e); box('b',(0,1.7,1.7),(3.4,.1,1.4),inn,e); [box('p',(q,0,1.7),(.12,.12,1.5),wd,e) for q in(-1.65,1.65)]; [box('sw',(q,.95,1.7),(.08,1.75,1.5),wd,e) for q in(-1.68,1.68)]; [box('sh',(0,1.5,1.35+q*.4),(3.2,.3,.05),wd,e) for q in(0,1,2)]; plate('r',[(-2.0,2.35),(2.0,2.35),(0,3.5)],-.5,2.2,rfm,e,.02)
        for k in range(27): box('g2',(-1.45+(k%9)*.36,1.45,1.48+(k//9)*.4),(.2,.2,.2),[led('gd1',(1,.1,.05),2),led('gd2',(1,.6,.2),2.4),led('gd3',(.1,.6,.2),1.6)][(k*2+k//9)%3],e,.04)
        for k in range(9): box('g',(-1.4+k*.35,.15,1.18),(.2,.2,.16),[led('gd1',(1,.1,.05),2),led('gd2',(1,.6,.2),2.4),led('gd3',(.1,.6,.2),1.6)][k%3],e,.03)
        M_=lambda q:e.matrix_world@V(q); bpy.context.view_layer.update(); SB+=along([M_((-2.0,-.55,2.35)),M_((0,-.55,3.5)),M_((2.0,-.55,2.35))],.13,[4,0]); SB+=swag(M_((-1.9,-.6,2.3)),M_((1.9,-.6,2.3)),.25,.14,[1,4,3,4,2,4]); area(tuple(M_((0,-.3,2.2))),tuple(M_((0,-2.2,0))),1.8,170,(1,.58,.26))
for i in range(10): SB+=swag((-6.4,Yr+9+i*5.0,4.6),(6.4,Yr+9+i*5.0,4.6),1.0,.24,[4,0,4])
bulbs('sbb',SB,bmats(1.2),.04)
TB_=[]
for sg in(-1,1):
    for x in(20.1,48.9): TB_+=along([(sg*x,-13.5,10),(sg*x,-13.5,148)],1.5,2 if x>40 else 4)
    TB_+=along([(sg*20,-14.6,148.5),(sg*49,-14.6,148.5)],1.2,4)
bulbs('tbb',TB_,bmats(1.3),.24)
people([('Female_Adult_12',(4.2,Yr+10,0),math.pi/2,6),('Male_Adult_02',(-4.6,Yr+15,0),-1.57,16),('Female_Adult_14',(-3.9,Yr+15.2,0),-1.57,4),('Business_Male_03',(3.2,Yr+26,0),1.57,12)])
hero_ride((.55,Yr,0),math.pi/2,crank=1.8,tilt=-.03)
cam=(1.0,Yr-5.6,1.25); camera(cam,(0,0,64),24); area((3,Yr-4,3.6),(.5,Yr,1.1),2,95,(.8,.86,1))
save('f_sky',A1,A2)
