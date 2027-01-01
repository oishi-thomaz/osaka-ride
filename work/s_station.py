from su import *
s=reset(); sky_h(1.); haze(5200,HZH,1.5); palN()
MODE=os.environ.get('MODE',''); PFX='su_'; WIDE='wide_su'; BUSD='万博外周'; SAKURA=1; FY=62.; RT=146; LA,LO=34.80790,135.53455
M=OSM('su_banpaku',LA,LO,RT); TSU=Terra(LA,LO,RT); ZOFF=-TSU.alt(0,0)-.3; P=[]
for t,p,i in M.polys('building'):
    if '塔' in t.get('name',''): continue
    c=(sum(q[0] for q in p)/len(p),sum(q[1] for q in p)/len(p)); z=TSU.alt(*c)+ZOFF; h=height(t,p,i); t=dict(t); t['height']=str(z+h); t['min_height']=str(z-4); P.append((t,p,i))
def sk(t,p,i):
    if t.get('building')=='roof': return True
    if MODE in('open','up') and any(abs(x)<34 and y<-40 and float(t['height'])>(-y-46)/1.15-6 and y>-330 for x,y in p): return True
    return any(-150<x<150 and -60<y<FY+190 for x,y in p)
F=[facade('f1',lit=.5,power=1.9,shop=1.2,warm=(1,.58,.26),coolf=.12),facade('f2',lit=.48,power=1.9,cell=(3.2,3.8),glassy=.3,shop=1.2,coolf=.12,warm=(1,.62,.30),pal=[(.12,.13,.15),(.3,.3,.3),(.2,.21,.23),(.45,.44,.42)])]; buildings(P,F,mat('roof',(.16,.16,.175),.8),skip=sk,hfun=lambda t,p,i:float(t['height']))
WX=130 if MODE in('open','up') else 400
# モノレールの高架と駅、奥に観覧車と商業施設
rail_beam(-WX,WX,46,12.5,24); MR=[monorail((-18,44,12.5),0),monorail((74,48,12.5),math.pi)]; W=wheel((4,150,0),.06); WH=[W]
fm=facade('mall',lit=.8,power=1.7,shop=1.5,cell=(4.6,4.6),glassy=.8,warm=(1,.70,.40),pal=[(.42,.40,.38),(.30,.29,.29)]); wh=mat('ekiw',(.70,.71,.72),.4); dk=mat('ekid',(.10,.105,.115),.5)
buildings([({'height':'18'},[(-128,104),(-46,104),(-46,190),(-128,190)],37),({'height':'16'},[(50,108),(128,108),(128,186),(50,186)],74),({'height':'23'},[(-120,130),(-70,130),(-70,176),(-120,176)],112)],[fm],mat('roof',(.16,.16,.175),.8))
B=MB(); [B.box((x,103.6,z),(w,.4,h),led(f'ws{x}',c,2.0)) for x,z,w,h,c in((-108,12,26,5,(1,.18,.10)),(-68,12,22,4,(.12,.45,1)))]; B.box((-87,103.4,17.8),(82,.5,.5),led('obi',(.75,.20,1),5)); B.box((89,107.4,15.8),(78,.5,.5),led('obi',(.75,.20,1),5))
buildings([({'height':'24','min_height':'13.4'},[(40,38),(118,38),(118,54),(40,54)],777)],[facade('ekig',lit=.97,power=1.7,shop=0,cell=(2.0,3.5),glassy=1.,win=(.0,.07,.93),warm=(1,.68,.38),cool=(1,.82,.60),coolf=.5,pal=[(.42,.42,.43),(.42,.42,.43)])],dk)
B.box((79,46,24.6),(82,20,.7),wh); [B.box((40+i*6.5,37.7,18.6),(.35,.5,11),wh) for i in range(13)]; [B.box((79,37.6,z),(79,.5,.5),wh) for z in(13.6,17.1,20.6)]; B.box((79,46,13.0),(80,17,.9),wh); [B.box((44+i*11.6,40,6.4),(1.3,1.3,12.8),wh) for i in range(7)]; B.box((62,37.2,22.4),(27,.3,2.3),mat('ekn',(.01,.05,.20),.35,emit=(.02,.08,.40),es=.4)); text('万博記念公園駅',2.0,(62,37.0,22.4),led('ekt',(1,.97,.92),6),depth=.08)
for i in range(7): area((44+i*11.6,40,12.3),(44+i*11.6,38,0),5,560,(1,.72,.42))
B.beam((36,41,12.8),(20,38,.6),3.2,.4,wh); [B.beam((36,41+q,13.9),(20,38+q,1.7),.08,1.0,mat('esc',(.2,.3,.34),.1,.2)) for q in(-1.7,1.7)]; B.done('eki')
# 道路と広場
asp=ptex('asp','clean_asphalt',3.2,wet=1,puddle=.44,tint=(.72,.74,.80)); pv2=ptex('pv2','stone_pavers',2.2,wet=1,puddle=.36,tint=(.90,.82,.80)); pav=ptex('pav','concrete_pavement',2.4,wet=1,puddle=.32,tint=(.75,.72,.72)); kb=mat('kerb',(.35,.35,.34),.6); GR=118 if MODE in('open','up') else 900
poly_flat('gnd',[(-GR,-GR),(GR,-GR),(GR,GR if GR<200 else 330),(-GR,GR if GR<200 else 330)],-.02,pav); poly_flat('road',[(-WX,-25),(WX,-25),(WX,22),(-WX,22)],0,asp); box('kerbS',(0,-25.15,.06),(2*WX,.3,.16),kb); box('kerbN',(0,22.15,.06),(2*WX,.3,.16),kb); poly_flat('walk',[(-WX,-70),(WX,-70),(WX,-25.3),(-WX,-25.3)],.13,pv2); poly_flat('walkN',[(-WX,22.3),(WX,22.3),(WX,104),(-WX,104)],.13,pv2); wl_=mat('line',(.62,.63,.62),.5); L=[]; nx=int(WX/9)
for y in(-21.7,-18.4,7.6,11.2,14.8): L+=[(x*9.,y,5,.14,0) for x in range(-nx,nx+1)]
L+=[(0,y,2*WX-4,.14,0) for y in(-24.6,-14.9,4.0,21.4)]; rects('lines',L,.006,wl_); poly_flat('bunri',[(-WX,-13.6),(WX,-13.6),(WX,2.6),(-WX,2.6)],0,forest('sibaf',(.012,.020,.008),(.050,.070,.024),4,.04),.16); [box('kerbB',(0,y,.07),(2*WX,.3,.18),kb) for y in(-13.7,2.7)]
# 桜並木：中央分離帯と向こうの歩道
warm=[led('lw',(1,.55,.18),13)]; Rs=random.Random(6); S1=[(x+Rs.uniform(-1,1),-7+Rs.uniform(-.8,.8),.15,Rs.uniform(6.2,7.4)) for x in range(-72,73,9) if abs(x)>10]; S2=[(x+4,28+Rs.uniform(-1,1),.13,Rs.uniform(7,8.6)) for x in range(-90,91,10) if not 8<x+4<30]; sakuras(S1+S2,13000,.07,4)
for x,y,z,h in S1+S2:
    if abs(x)<62: spot((x+1.0,y-2.2,.3),(x,y,h*.72),1300,(1,.70,.76),1.9)
for x in(-27,-9,9,27): lamp((x,-25.9,.13),7.5,1.6,math.pi/2,330); lamp((x+5,23.2,.13),8,1.6,-math.pi/2,520)
PKc=led('pcho',(1,.42,.50),2.4); RD=led('rcho',(1,.10,.05),2.0); Q=[]
for x in(-40.5,-31.5,-22.5,-13.5,-4.5,4.5,13.5,22.5,31.5): Q+=strings((x,-26.2,5.0),(x+9,-26.2,5.0),9,.5,None,.21)
lamps(Q[::2],PKc,.21,False); lamps(Q[1::2],RD,.21,False); B=MB(); [B.pole((x-.5,-26.2,.13),(x-.5,-26.2,5.3),.05,BK,None,8) for x in range(-40,51,9)]; B.done(); [area((x,-26,4.6),(x,-26,0),4,120,(1,.56,.48)) for x in(-12,-4,4,12)]
if MODE not in('open','up'): land(TSU,5600,40,cy=2700,sea=False,zoff=ZOFF,hole=340); town(TSU,24000,near=420,zoff=ZOFF,pt=1.35,power=1.6,rmax=5200,skip=lambda x,y:y<330)
car((13.5,9.4,0),0,(.02,.02,.022),'taxi'); car((-14,13,0),0,(.45,.46,.47)); car((9,-20,0),math.pi,(.015,.02,.05),'van'); car((26,-16.7,0),math.pi,(.3,.02,.02)); bus((-24,17.6,0),0,dest=BUSD,col=(.74,.72,.66),stripe=(.03,.16,.45))
people([('Business_Male_01',(-5,24.6,.13),0,5),('Female_Adult_14',(4.5,25,.13),math.pi,12),('Business_Female_01',(8.8,24.4,.13),0,20),('Male_Adult_05',(-14,25.5,.13),math.pi,-16),('Female_Adult_15',(12,26,.13),math.pi,-8),('Business_Male_03',(-10.5,24.8,.13),0,24)])
Y=-28.3; Z=.137; petals_ground(-9,9,-36,-25.4,.132,5000,3); petals_ground(-24,24,-25,-14,.0,7000,4,.026)
if MODE in('open','up'):
    [area((0,-46-i*11,9),(0,-46-i*11,0),14,2600,(1,.60,.62)) for i in range(7)]; petals_ground(-22,22,-112,-36,.132,9000,8,.05)
    for i in range(7):
        for u in(-1,1): lamp((u*(13+i*1.5),-42-i*11,.13),6.5,0,0,420,style='ball'); sakuras([(u*(24+i*2),-40-i*11,.13,8),(u*(46+i*3),-38-i*11,.13,9)],6000,.11,3); spot((u*(22+i*2),-42-i*11,.4),(u*(24+i*2),-40-i*11,6),1500,(1,.68,.76),1.9)
parked((-1.55,Y+.05,.13),math.pi/2+.12,5,-.72,skip={'photo':(3,4),'up':(3,4),'unlock':(2,3),'go':(3,),'arrive':(3,4)}.get(MODE,())); port(-2.05,2.0,Y-.95,Y+.95,Z,(2.75,Y+.55,.13),-.12); tactile(-14,14,Y-1.75,Z)
CA=(.2,Y-7.6,1.75); TA=(-.4,FY,21.); LENS=21; HZ=(19000,(.092,.050,.092)); FLY0=4400.
if MODE: exec(open('st_modes.py').read()); sys.exit()
H=human.Human('Male_Adult_10',hero=True); H.root.location=(.35,Y-3.0,.135); H.root.rotation_euler.z=math.pi/2+.06; H.up(); H.pose_from('m_walk_start',14)
camera(CA,TA,LENS); fill(H,CA,70); point((0,Y-1,4.6),240,(1,.9,.78),.4)
save('s_station',A1,A2)
