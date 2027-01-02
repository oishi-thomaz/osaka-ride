from ko import *
s=reset(); sky_k(1.); haze(5200,HZK,1.5); palN()
MODE=os.environ.get('MODE',''); PFX='kb_'; WIDE='wide_ko'; BUSD='三宮'; KAWA=1; FY=150.; RT=0; LA,LO=34.68125,135.18688
M=OSM('ko_meriken',LA,LO,RT); TKO=Terra(LA,LO,RT); ZOFF=-2.2; P=[]; OP=MODE in('open','up')
for t,p,i in M.polys('building'):
    t=dict(t); h=height(t,p,i); t['height']=str(h); t['min_height']='0'; P.append((t,p,i))
def sk(t,p,i):
    if t.get('building')=='roof' or (t.get('name') or '') in('神戸ポートタワー','神戸海洋博物館'): return True
    c=[sum(q[k] for q in p)/len(p) for k in(0,1)]
    if OP and any(abs(x)<34 and y<-40 and float(t['height'])>(-y-46)/1.15-6 and y>-330 for x,y in p): return True
    return any(-130<x<125 and -120<y<212 for x,y in p)
F=[facade('f1',lit=.55,power=1.1,shop=1.2,warm=(1,.64,.32),coolf=.15),facade('f2',lit=.5,power=1.1,cell=(3.2,3.8),glassy=.5,shop=1.2,coolf=.25,pal=[(.20,.20,.21),(.36,.34,.32),(.28,.27,.27),(.48,.45,.41)])]; buildings(P,F,mat('roof',(.16,.16,.175),.8),skip=sk,hfun=lambda t,p,i:float(t['height']))
# 奥の高いホテルと街（地図にない高さは見た目で補う）
_bg=((92,300,46,20,118),(-70,330,30,22,62),(-112,300,34,24,46),(22,340,34,24,70),(-30,360,30,22,54),(150,330,30,26,60)); buildings([({'building':'yes','height':str(h)},[(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)],900+i) for i,(x,y,w,d,h) in enumerate(_bg)],F,mat('roof',(.16,.16,.175),.8),name='haikei',hfun=lambda t,p,i:float(t['height']))
WX=150 if OP else 420; GR=118 if OP else 420
# 港の水面とL字の岸壁
poly_flat('umi',[(-WX,-9.5),(9,-9.5),(9,104),(-WX,104)],-1.9,water('umiK',.5,.06,(.005,.013,.022),.035)); B=MB(); 
B.box((-WX/2+4.5,-9.6,-1.0),(WX+9,.9,2.2),ST); B.box((9.3,47,-1.0),(.9,114,2.2),ST); B.box((-WX/2+4.5,104.4,-1.0),(WX+9,.9,2.2),ST); B.box((-WX/2+4.5,-9.9,.14),(WX+9,.6,.28),ST); B.box((9.7,47,.14),(.6,114,.28),ST)
LX=(-WX if OP else -120); [B.box(((LX+9.6)/2,-10.0,z),(9.6-LX,.045,.045),BK) for z in(.72,1.12)]; [B.box((9.8,47,z),(.045,114,.045),BK) for z in(.72,1.12)]; [B.box((9.6-i*1.5,-10,.76),(.055,.055,.9),BK) for i in range(80)]; [B.box((9.8,-10+i*1.5,.76),(.055,.055,.9),BK) for i in range(77)]; B.done('gogan')
asp=ptex('asp','stone_pavers',2.6,wet=1,puddle=.40,tint=(.62,.60,.62)); pv2=ptex('pv2','stone_pavers',2.2,wet=1,puddle=.30,tint=(.88,.84,.80)); pav=ptex('pav','concrete_pavement',2.4,wet=1,puddle=.18,tint=(.66,.64,.64))
poly_flat('gnd',[(-GR,-GR),(GR,-GR),(GR,-10),(-GR,-10)],-.02,pav); poly_flat('gnd2',[(9.3,-10),(GR,-10),(GR,GR if OP else 420),(9.3,GR if OP else 420)],-.02,pav); poly_flat('gnd3',[(-GR,104.6),(9.3,104.6),(9.3,GR if OP else 420),(-GR,GR if OP else 420)],-.02,pav)
if OP: poly_flat('gnd4',[(-44,100),(118,100),(118,214),(-44,214)],-.03,pav)
poly_flat('michi',[(-WX,-25),(WX,-25),(WX,-10),(-WX,-10)],0,asp); box('kerbS',(0,-25.15,.06),(2*WX,.3,.16),mat('kerb',(.35,.35,.34),.6)); poly_flat('walk',[(-WX,-70),(WX,-70),(WX,-25.3),(-WX,-25.3)],.13,pv2)
wl_=mat('line',(.62,.63,.62),.5); rects('lines',[(0,-17.6,2*WX-4,.12,0),(0,-24.4,2*WX-4,.12,0)]+[(x*12.,-21,4,.14,0) for x in range(-12,13)],.006,wl_)
porttower(place(-14,FY,0),True); spaceframe(place(45,166,0,-.12)@Matrix.Scale(.80,4),True)
# 光の並木
LT=[(14.5,-4+i*9.5,0,.92) for i in range(11)]+[(27,-4+i*10.5,0,1.) for i in range(10)]+[(-34+i*9.5,109,0,.9) for i in range(5)]
if OP: LT+=[(u*(15+i*1.6),-41-i*9.5,0,.9) for i in range(8) for u in(-1,1)]
lighttree(LT,8.2,2600 if not OP else 1100,r=.03 if not OP else .06); [spot((x+.5,y-2.2,.3),(x,y,5),260,(1,.66,.32),1.7) for x,y,z,s_ in LT[:8]]
for i in range(8): area((21,2+i*12,7),(21,2+i*12,0),9,300,(1,.62,.28))
# 停泊する遊覧船と対岸の灯り
def ship(x,y,rz,l=1.,z=-1.9):
    B=MB(place(x,y,z,rz)@Matrix.Scale(l,4)); wh=mat('few',(.78,.78,.78),.4,emit=(1,.9,.8),es=.14); g_=led('feg',(1,.70,.38),3.0); B.box((0,0,1.5),(38,8.6,3.0),wh); B.add([(19,-4.3,.0),(19,4.3,.0),(19,4.3,3),(19,-4.3,3),(26,0,3.6)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],wh); B.box((-1,0,4.4),(32,8.0,2.6),wh); B.box((-2,0,6.9),(25,6.8,2.4),wh); B.box((7,0,8.9),(7,6,1.8),wh); [B.box((-1,u*4.05,4.6),(29,.1,1.1),g_) for u in(-1,1)]; [B.box((-2,u*3.45,7.0),(23,.1,1.1),g_) for u in(-1,1)]; B.pole((3,0,9),(3,0,16),.12,wh,None,6); [B.pipe([V((3,0,16)).lerp(V((x_,0,4)),t/10)-V((0,0,1.2*4*(t/10)*(1-t/10))) for t in range(11)],.05,led('fel',(1,.85,.6),6),4) for x_ in(24,-17)]; B.done('ship')
ship(-43,80,.05,.9); 
for x in(-27,-9,9,27): lamp((x,-25.9,.13),5.2,0,0,260,style='ball')
for y in range(4,100,16): lamp((11.3,y,0),4.4,0,0,300,style='ball')
for x in range(-64,8,14): lamp((x,106.5,0),4.4,0,0,420,style='ball')
if not OP: land(TKO,7600,42,cy=3600,zoff=ZOFF,hole=430,sea=True); town(TKO,34000,near=400,zoff=ZOFF,pt=1.35,power=1.5,rmax=6500,skip=lambda x,y:y<230); bulbs('kishi',coast(TKO,(0,0),400,5200,ZOFF),bmats(1.6),.9) if False else None
people([('Business_Male_01',(-5,-13.2,0),0,5),('Female_Adult_14',(5.5,-13.8,0),math.pi,12),('Female_Adult_12',(6.2,-13.3,0),math.pi,20),('Male_Adult_05',(18,6,0),-1.57,16),('Female_Adult_15',(18.7,6.4,0),-1.57,8),('Business_Male_03',(22,18,0),1.57,24)])
Y=-28.3; Z=.137
if OP:
    Rk=random.Random(9); [leafy('kiO',(Rk.choice([-1,1])*Rk.uniform(36,112),Rk.uniform(-112,-34),0),Rk.uniform(3.5,5),Rk.uniform(6,9),600,(.022,.040,.018),i+90,.6) for i in range(34)]; bulbs('kouenL',[(Rk.choice([-1,1])*Rk.uniform(26,112),Rk.uniform(-112,-32),4.5,4) for _ in range(120)]+[(Rk.uniform(14,112),Rk.uniform(0,112),4.5,4) for _ in range(150)],bmats(1.5),.42)
    [area((0,-46-i*11,9),(0,-46-i*11,0),14,650,(1,.70,.44)) for i in range(7)]
parked((-1.55,Y+.05,.13),math.pi/2+.12,5,-.72,skip={'photo':(3,4),'up':(3,4),'unlock':(2,3),'go':(3,),'arrive':(3,4)}.get(MODE,())); port(-2.05,2.0,Y-.95,Y+.95,Z,(2.75,Y+.55,.13),-.12); tactile(-14,14,Y-1.75,Z)
CA=(.2,Y-7.6,1.75); TA=(-4,FY,36.); LENS=25; HZ=(19000,(.11,.055,.066)); FLY0=4400.
if MODE: exec(open('st_modes.py').read()); sys.exit()
H=human.Human('Male_Adult_10',hero=True); H.root.location=(.35,Y-3.0,.135); H.root.rotation_euler.z=math.pi/2+.06; H.up(); H.pose_from('m_walk_start',14)
camera(CA,TA,LENS); fill(H,CA,70); point((0,Y-1,4.6),240,(1,.9,.78),.4)
save('ko_station',A1,A2)
