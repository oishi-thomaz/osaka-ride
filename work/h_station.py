from hi import *
s=reset(); sky_s(1.); haze(5200,HZS,1.5); palN()
MODE=os.environ.get('MODE',''); PFX='hi_'; WIDE='wide_hi'; BUSD='広島港'; KAWA=1; FY=66.; RT=90; LA,LO=34.39548,132.45361-70/91800
M=OSM('hi_dome',LA,LO,RT); THI=Terra(LA,LO,RT); ZOFF=-2.7; P=[]
for t,p,i in M.polys('building'):
    t=dict(t); h=height(t,p,i); t['height']=str(h); t['min_height']='0'; P.append((t,p,i))
def sk(t,p,i):
    if t.get('building')=='roof' or t.get('historic'): return True
    if MODE in('open','up') and any(abs(x)<34 and y<-40 and float(t['height'])>(-y-46)/1.15-6 and y>-330 for x,y in p): return True
    xs=[q[0] for q in p]; ys=[q[1] for q in p]
    if min(xs)<60 and max(xs)>-60 and min(ys)<FY+30 and max(ys)>-60: print('skip',t.get('name'),t.get('building'),round(min(xs)),round(max(xs)),round(min(ys)),round(max(ys)),t['height']); return True
    return any(-34<x<34 and -60<y<FY+34 or abs(y)<62 and abs(x)<150 and y>-40 for x,y in p)
F=[facade('f1',lit=.5,power=1.05,shop=1.2,warm=(1,.60,.28),coolf=.15),facade('f2',lit=.46,power=1.05,cell=(3.2,3.8),glassy=.5,shop=1.2,coolf=.2,warm=(1,.64,.34),pal=[(.20,.20,.21),(.36,.34,.32),(.28,.27,.27),(.48,.45,.41)])]; buildings(P,F,mat('roof',(.16,.16,.175),.8),skip=sk,hfun=lambda t,p,i:float(t['height']))
OP=MODE in('open','up'); WX=150 if OP else 420
# 川（元安川）と両岸
poly_flat('kawa',[(-WX,-9.5),(WX,-9.5),(WX,52),(-WX,52)],-1.6,water('kawa',.55,.05,(.006,.014,.020),.035)); ig=mat('ishigaki_h',(.30,.28,.245),.85); B=MB(); B.box((0,-9.6,-.9),(2*WX,.9,2.0),ig); B.box((0,52.4,-.5),(2*WX,1.0,2.8),ig); B.box((0,-10.0,.14),(2*WX,.7,.28),ST); B.box((0,52.9,.95),(2*WX,.8,.3),ST)
for z in(.62,1.02): B.box((0,-10.1,z+.1),(2*WX if OP else 240,.045,.045),BK)
[B.box((x*1.5,-10.1,.66),(.055,.055,.9),BK) for x in range(-76,77)]; [B.box((x*3,53.1,1.5),(.07,.07,.9),BK) for x in range(-40,41)]; B.box((0,53.1,1.9),(240,.05,.05),BK); B.done('gogan')
# ドーム：川向こう
dome(place(0,FY,1.1),True); gr=forest('sibaf',(.012,.022,.008),(.045,.080,.022),3,.05)
asp=ptex('asp','stone_pavers',2.6,wet=1,puddle=.44,tint=(.66,.62,.60)); pv2=ptex('pv2','stone_pavers',2.2,wet=1,puddle=.36,tint=(.90,.84,.78)); pav=ptex('pav','concrete_pavement',2.4,wet=1,puddle=.32,tint=(.75,.72,.70)); GR=118 if OP else 420
poly_flat('gnd',[(-GR,-GR),(GR,-GR),(GR,-10),(-GR,-10)],-.02,pav); poly_flat('gnd2',[(-GR,52.6),(GR,52.6),(GR,GR if OP else 420),(-GR,GR if OP else 420)],.95,pav); poly_flat('siba',[(-27,55),(27,55),(27,86),(-27,86)],1.05,gr); poly_flat('michi',[(-WX,-25),(WX,-25),(WX,-10),(-WX,-10)],0,asp); box('kerbS',(0,-25.15,.06),(2*WX,.3,.16),mat('kerb',(.35,.35,.34),.6)); poly_flat('walk',[(-WX,-70),(WX,-70),(WX,-25.3),(-WX,-25.3)],.13,pv2)
wl_=mat('line',(.62,.63,.62),.5); rects('lines',[(0,-17.6,2*WX-4,.12,0),(0,-24.4,2*WX-4,.12,0)]+[(x*12.,-21,4,.14,0) for x in range(-12,13)],.006,wl_)
for i,(x,y,r,h) in enumerate(((-26,60,3.4,8.5),(-31,68,4,10),(27,60,3.2,8),(33,67,4,10.5),(-24,80,4,11),(24,82,4,11),(-40,61,3.5,9),(42,61,3.5,9),(-52,64,4,10),(54,64,4,10),(-66,62,3.6,9),(68,62,3.6,9),(0,90,4.5,12),(-12,92,4,11),(13,92,4,11.5),(-84,63,4,10),(86,63,4,10))): leafy('ki',(x,y,1),r,h*.72,5200,(.032,.062,.022),i,.22); spot((x*.97,y-4,1.4),(x,y,h*.7),700,(1,.74,.38),1.6)
B=MB(); [B.box((x,56.2,1.55),(.10,.10,.9),ST) for x in range(-22,23,2)]; B.box((0,56.2,1.85),(44,.07,.07),ST); B.done()
for x in range(-70,71,14): lamp((x+5,54.2,1.1),4.4,0,0,420,style='ball')
for x in(-27,-9,9,27): lamp((x,-25.9,.13),5.2,0,0,260,style='ball')
for i,x in enumerate((-33,-21,-15.5,15.5,21,33)): leafy('kiT',(x,-11.6-.3*(i%2),0),2.0,5.4,5200,(.036,.072,.024),i+30,.13); spot((x+.8,-13.6,.3),(x,-11.6,5),340,(1,.76,.42),1.7)
# 橋と川の船
def hashi(x0,y0,x1,y1,z,w=12):
    a,b=V((x0,y0,z)),V((x1,y1,z)); B=MB(); B.beam(a,b,w,1.1,hmat('hasi',(.36,.35,.33),.7)); n=(b-a).normalized().cross(V((0,0,1))); [B.beam(a+n*u*w*.48+V((0,0,1.1)),b+n*u*w*.48+V((0,0,1.1)),.12,.9,ST) for u in(-1,1)]; [B.beam(a+n*u*w*.5+V((0,0,-.2)),b+n*u*w*.5+V((0,0,-.2)),.12,.12,led('hasil',(1,.66,.30),3)) for u in(-1,1)]; [B.box(tuple(a.lerp(b,t)-V((0,0,2.2))),(2.4,2.4,4),ST) for t in(.28,.72)]; B.done('hasi'); [lamp(tuple(a.lerp(b,t)+n*u*w*.46+V((0,0,.6))),5,0,0,330,style='ball') for t in(.08,.36,.64,.92) for u in(-1,1)]
hashi(-118,-12,-108,56,1.6,22); hashi(150,-12,156,56,1.6,14)
B=MB(place(-26,22,-1.6,.06)); B.box((0,0,.45),(11,2.5,.9),mat('fune_h',(.20,.10,.05),.5,coat=.3)); B.box((0,0,2.5),(8.4,2.5,.12),mat('fune_y',(.30,.17,.09),.5)); [B.box((x,y,1.6),(.09,.09,1.8),WD) for x in(-4,-1.4,1.4,4) for y in(-1.1,1.1)]; B.done('fune'); lamps([(-26+x,22+y+.06*x,.35) for x in(-3.6,-2.2,-.8,.6,2,3.4) for y in(-1.25,1.25)],led('rch',(1,.36,.08),3),.20,False); area((-26,22,.7),(-26,22,-1.5),3,60,(1,.6,.3))
if not OP: land(THI,7600,42,cy=3600,zoff=ZOFF,hole=620,sea=True); town(THI,30000,near=560,zoff=ZOFF,pt=1.4,power=1.6,rmax=7000,skip=lambda x,y:y<200)
people([('Business_Male_01',(-5,-13.2,0),0,5),('Female_Adult_14',(5.5,-13.8,0),math.pi,12),('Female_Adult_12',(6.2,-13.3,0),math.pi,20),('Male_Adult_05',(-15,55.3,1),math.pi,-16),('Female_Adult_15',(12,55.0,1),math.pi,-8),('Business_Male_03',(-9,54.8,1),0,24)])
Y=-28.3; Z=.137
if OP:
    for i in range(7):
        for u in(-1,1): lamp((u*(13+i*1.5),-42-i*11,.13),5.5,0,0,420,style='ball'); leafy('kiO',(u*(24+i*2),-40-i*11,0),3.6,8,1600,(.032,.062,.022),i*2+u,.4); leafy('kiO',(u*(45+i*3),-38-i*11,0),4,9,1300,(.032,.062,.022),i*2+u+40,.45); spot((u*(21+i*2),-43-i*11,.4),(u*(24+i*2),-40-i*11,6),900,(1,.74,.40),1.7)
    Rk=random.Random(9); [leafy('kiO',(Rk.choice([-1,1])*Rk.uniform(40,112),Rk.uniform(-112,-34),0),Rk.uniform(3.5,5),Rk.uniform(7,10),700,(.030,.060,.021),i+90,.6) for i in range(44)]; [leafy('kiO',(Rk.choice([-1,1])*Rk.uniform(34,112),Rk.uniform(74,112),1),Rk.uniform(3.5,5),Rk.uniform(7,10),700,(.030,.060,.021),i+190,.6) for i in range(34)]; bulbs('kouenL',[(Rk.choice([-1,1])*Rk.uniform(30,112),Rk.choice([Rk.uniform(-112,-32),Rk.uniform(72,112)]),4.5,4) for _ in range(110)],bmats(1.5),.45)
    [area((0,-46-i*11,9),(0,-46-i*11,0),14,650,(1,.70,.44)) for i in range(7)]
parked((-1.55,Y+.05,.13),math.pi/2+.12,5,-.72,skip={'photo':(3,4),'up':(3,4),'unlock':(2,3),'go':(3,),'arrive':(3,4)}.get(MODE,())); port(-2.05,2.0,Y-.95,Y+.95,Z,(2.75,Y+.55,.13),-.12); tactile(-14,14,Y-1.75,Z)
CA=(.2,Y-7.6,1.75); TA=(0,FY,13.); LENS=27; HZ=(19000,(.17,.072,.060)); FLY0=4400.
if MODE: exec(open('st_modes.py').read()); sys.exit()
H=human.Human('Male_Adult_10',hero=True); H.root.location=(.35,Y-3.0,.135); H.root.rotation_euler.z=math.pi/2+.06; H.up(); H.pose_from('m_walk_start',14)
camera(CA,TA,LENS); fill(H,CA,70); point((0,Y-1,4.6),240,(1,.9,.78),.4)
save('h_station',A1,A2)
