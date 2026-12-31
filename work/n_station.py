from nw import *
from terra import *
s=reset(); sky_n(1.05); haze(5200,(.085,.052,.092),1.5); palN()
MODE=os.environ.get('MODE',''); PFX='na_'; WIDE='wide_na'; FY=62.; RT=287; LA,LO=32.75225,129.87085
M=OSM('na_station',LA,LO,RT); TNA=Terra(LA,LO,RT); ZOFF=-TNA.alt(0,0)-.3; P=[]
for t,p,i in M.polys('building'):
    c=(sum(q[0] for q in p)/len(p),sum(q[1] for q in p)/len(p)); z=max(0,TNA.alt(*c)+ZOFF); h=height(t,p,i); t=dict(t); t['height']=str(z+h); t['min_height']=str(z-4 if z>1 else 0); P.append((t,p,i))
def sk(t,p,i):
    if t.get('building')=='roof': return True
    if MODE in('open','up') and any(abs(x)<34 and y<-40 and float(t['height'])>(-y-46)/1.15-6 and y>-330 for x,y in p): return True
    return any(-128<x<128 and -40<y<FY+46 for x,y in p)
F=[facade('f1',lit=.5,power=1.9,shop=1.2,warm=(1,.58,.26),coolf=.12),facade('f2',lit=.48,power=1.9,cell=(3.2,3.8),glassy=.3,shop=1.2,coolf=.12,warm=(1,.62,.30),pal=[(.12,.13,.15),(.3,.3,.3),(.2,.21,.23),(.45,.44,.42)])]; buildings(P,F,mat('roof',(.16,.16,.175),.8),skip=sk,hfun=lambda t,p,i:float(t['height']))
# 長崎駅：長いガラスの箱と白い骨組み、木のひさし
B=MB(); wh=mat('ekiw',(.70,.71,.72),.4); wd=woodmat('ekiwood',(.16,.085,.04),(.42,.26,.13),.5,(6,2,6)); gls=[led('eg1',(1,.70,.40),1.5),led('eg2',(1,.80,.56),1.9),led('eg3',(1,.60,.30),1.1),mat('eg4',(.03,.05,.08),.12)]; X0,X1=-46,38; R=random.Random(4); dk=mat('ekid',(.10,.105,.115),.5)
buildings([({'height':'13'},[(X0,FY+1),(X1,FY+1),(X1,FY+34),(X0,FY+34)],777)],[facade('ekig',lit=.97,power=1.75,shop=1.5,cell=(1.7,3.3),glassy=1.,win=(.0,.07,.95),warm=(1,.66,.36),cool=(1,.80,.56),coolf=.5,pal=[(.30,.30,.31),(.30,.30,.31)])],dk)
for i in range(int((X1-X0)/3)):
    x=X0+1.5+i*3; B.box((x-1.5,FY+.75,6.8),(.13,.35,13),wh)
    if i%2==0: B.beam((x-1.5,FY+.55,6.2),(x+1.5,FY+.55,12.4),.11,.11,wh); B.beam((x+1.5,FY+.55,12.4),(x+4.5,FY+.55,6.2),.11,.11,wh)
for z in(6.2,12.6,13.5): B.box(((X0+X1)/2,FY+.4,z),(X1-X0+2,.9,.42),wh)
B.grid(lambda i,j:V((X0-3+(X1-X0+6)*i,FY-5+42*j,13.8+1.5*math.sin(math.pi*min(1,.12+j)))),1,12,mat('ekiy',(.42,.44,.46),.4))
B.box(((X0+X1)/2,FY-5.2,5.75),(X1-X0+6,11.5,.22),wh); 
for i in range(int((X1-X0+6)/.55)): B.box((X0-3+i*.55,FY-5.2,5.48),(.12,11.3,.30),wd)
for i in range(15): x=X0+i*6; B.pole((x,FY-9.4,.13),(x,FY-9.4,5.4),.11,wh,None,10); area((x+1,FY-5,5.2),(x+1,FY-6,0),3.4,300,(1,.68,.36))
for i in range(14): spot((X0+3+i*6,FY-3,6.3),(X0+3+i*6,FY+2,12),500,(1,.84,.64),1.5)
B.box((-4,FY-.05,9.4),(14,.3,2.6),mat('ekn',(.015,.018,.025),.35)); text('長崎駅',2.1,(-4,FY-.25,9.4),led('ekt',(1,.97,.90),6),depth=.1); text('NAGASAKI',.8,(23,FY-.0,9.4),led('ekt',(1,.97,.90),6),depth=.06)
# 右に並ぶ駅ビルとホテル（名前は入れない）
fh=facade('hotel',lit=.68,power=1.8,shop=1.2,cell=(3.6,3.5),glassy=.3,warm=(1,.66,.34),pal=[(.36,.34,.32),(.28,.27,.27)]); fm=facade('mall',lit=.8,power=1.8,shop=1.4,cell=(4.4,4.6),glassy=.8,warm=(1,.72,.42),pal=[(.22,.22,.24),(.30,.29,.29)])
buildings([({'height':'30'},[(44,FY-2),(118,FY-2),(118,FY+44),(44,FY+44)],37),({'height':'66'},[(56,FY+8),(102,FY+8),(102,FY+30),(56,FY+30)],74+1),({'height':'34'},[(-122,FY),(-56,FY),(-56,FY+36),(-122,FY+36)],111)],[fm,fh],mat('roof',(.16,.16,.175),.8)); B.box((79,FY+7.8,66.4),(47,.5,.5),led('hl',(1,.80,.55),5)); B.box((81,FY-2.3,29.6),(75,.4,.5),led('hl',(1,.80,.55),5)); [B.box((x,FY-2.4,9+k*7),(6,.3,4.6),led(f'ad{k}{x}',c,1.5)) for x,k,c in((60,1,(1,.30,.10)),(72,0,(1,.62,.22)),(92,1,(.85,.10,.25)),(104,0,(1,.55,.16)))]; B.done('eki')
# 道路・電停
asp=ptex('asp','clean_asphalt',3.2,wet=1,puddle=.44,tint=(.72,.74,.80)); pv2=ptex('pv2','stone_pavers',2.2,wet=1,puddle=.36,tint=(.90,.84,.80)); pav=ptex('pav','concrete_pavement',2.4,wet=1,puddle=.32,tint=(.75,.73,.72)); kb=mat('kerb',(.35,.35,.34),.6); GR=118 if MODE in('open','up') else 900
if MODE in('open','up'): poly_flat('gnd',[(-GR,-GR),(GR,-GR),(GR,GR),(-GR,GR)],-.02,pav)
else: poly_flat('gnd',[(-GR,-GR),(GR,-GR),(GR,FY+48),(-GR,FY+48)],-.02,pav)
WX=130 if MODE in('open','up') else 400; poly_flat('road',[(-WX,-25),(WX,-25),(WX,30),(-WX,30)],0,asp); box('kerbS',(0,-25.15,.06),(2*WX,.3,.16),kb); box('kerbN',(0,30.15,.06),(2*WX,.3,.16),kb); poly_flat('walk',[(-WX,-70),(WX,-70),(WX,-25.3),(-WX,-25.3)],.13,pv2); poly_flat('walkN',[(-WX,30.3),(WX,30.3),(WX,FY+1),(-WX,FY+1)],.13,pv2); wl_=mat('line',(.62,.63,.62),.5); L=[]
nx=int(WX/9)
for y in(-21.7,-18.4,14,18,22,26): L+=[(x*9.,y,5,.14,0) for x in range(-nx,nx+1)]
L+=[(0,y,2*WX-4,.14,0) for y in(-24.6,-14.9,10.4,29.4)]; rects('lines',L,.006,wl_); poly_flat('kido',[(-WX,-7.8),(WX,-7.8),(WX,3.8),(-WX,3.8)],.004,ptex('kido','rectangular_paving',1.6,wet=1,puddle=.4,tint=(.62,.58,.54)))
B=MB(); rl=mat('rail',(.55,.55,.56),.22,.95)
for y in(-4.6,.6): [B.box((0,y+u,.012),(2*WX,.07,.012),rl) for u in(-.7175,.7175)]; B.box((0,y,5.5),(2*WX,.02,.02),BK)
for (ya,yb) in((-11.6,-8.4),(4.4,7.6)): poly_flat('homu',[(-34,ya),(34,ya),(34,yb),(-34,yb)],0,pv2,.24)
for y,q in((-10.6,-1),(6.6,1)):
    for x in(-20,0.5,21): B.box((x,y,3.05),(15,2.4,.14),mat('uwayaN',(.10,.20,.16),.4)); B.box((x,y,2.94),(14.4,.3,.06),led('uw',(1,.80,.55),6)); [B.box((x+u,y+q*.9,1.6),(.10,.10,2.8),BK) for u in(-6.6,-2.2,2.2,6.6)]; [area((x+u,y,2.85),(x+u,y,0),2,75,(1,.72,.44)) for u in(-4,4)]; B.box((x,y+q*1.1,.95),(13.4,.05,.06),BK); B.box((x,y+q*1.1,.55),(13.4,.05,.05),BK)
B.done('dentei'); TRS=[tram((-15,-4.6,.02),math.pi,(.86,.80,.62),(.035,.17,.10),'崇福寺','3'),tram((14,.6,.02),0,(.84,.60,.26),(.03,.14,.09),'赤迫','1')]; [lib.CARS.append(r) if hasattr(lib,'CARS') else None for r in()]
warm=[led('lw',(1,.55,.18),13),led('lw2',(1,.68,.3),11)]
for i,x in enumerate(range(-44,45,11)): tree((x+3,33,.13),7.5,i,leds=warm,ledm=1,ledn=3400,leds_r=.024,trunkled=1)
for x in(-27,-9,9,27): lamp((x,-25.9,.13),7.5,1.6,math.pi/2,330); lamp((x+5,31,.13),8,1.6,-math.pi/2,420)
RD=led('rred',(1,.05,.014),2.7); YL=led('ryel',(1,.47,.028),2.6); Q=[] # ランタンの連なり
for x in(-40.5,-31.5,-22.5,-13.5,-4.5,4.5,13.5,22.5,31.5): Q+=strings((x,-26.2,6.6),(x+9,-26.2,6.6),9,.5,None,.25)
for x in(-13.5,-4.5,4.5,13.5): Q+=strings((x,-26.2,7.0),(x*.8,-11.6,6.2),12,.8,None,.25)
lamps(Q[::2],RD,.25); lamps(Q[1::2],YL,.25); B=MB(); [B.pole((x-.5,-26.2,.13),(x-.5,-26.2,7.1),.05,BK,None,8) for x in range(-40,51,9)]; [B.pole((x*.8,-11.5,.2),(x*.8,-11.5,6.4),.05,BK,None,8) for x in(-13.5,-4.5,4.5,13.5)]; B.done(); [area((x,-26,6),(x,-26,0),4,130,(1,.52,.20)) for x in(-12,-4,4,12)]
# 稲佐山の電波塔と展望台
c=TNA.xy(32.7534,129.8497); zt=TNA.alt(*c)+ZOFF; B=MB()
for q,h in((-70,62),(0,46),(62,70)): B.pole((c[0]+q,c[1],zt-8),(c[0]+q,c[1],zt+h),3.4,mat('denpa',(.5,.16,.10),.6,emit=(1,.16,.05),es=.5),.8,6,False); [B.box((c[0]+q,c[1],zt+h*k),(5,5,3.4),led('dn',(1,.04,.015),16)) for k in(.35,.7,1)]
B.box((c[0]+18,c[1]-10,zt+6),(34,20,9),led('tenbo',(.62,.78,1),3)); B.done('inasa')
if MODE not in('open','up'): land(TNA,5200,40,cy=2700,zoff=ZOFF,hole=170); town(TNA,24000,near=270,zoff=ZOFF,pt=1.35,power=1.6,rmax=4600,skip=lambda x,y:y<140)
car((13.5,20,0),0,(.02,.02,.022),'taxi'); car((-14,16,0),0,(.45,.46,.47)); car((9,-20,0),math.pi,(.015,.02,.05),'van'); car((26,-16.7,0),math.pi,(.3,.02,.02)); bus((-22,24,0),0,dest='稲佐山',col=(.74,.72,.66),stripe=(.42,.05,.03))
people([('Business_Male_01',(-5,-9.6,.24),0,5),('Female_Adult_14',(4.5,-10,.24),math.pi,12),('Business_Female_01',(8.8,-9.4,.24),0,20),('Male_Adult_05',(-14,33.5,.13),math.pi,-16),('Female_Adult_15',(12,34,.13),math.pi,-8),('Business_Male_03',(-10.5,-10,.24),0,24)])
Y=-28.3; Z=.137
if MODE in('open','up'): # 手前の広場の灯りと、駅の大屋根の光の筋
    L=[]; Rq=random.Random(9)
    for i in range(7):
        for u in(-1,1):
            lamp((u*(13+i*1.5),-42-i*11,.13),6.5,0,0,420,style='ball'); tree((u*(24+i*2),-40-i*11,.13),8,i*2+(u>0),leds=warm,ledm=1,ledn=1500,leds_r=.07,trunkled=1); tree((u*(46+i*3),-38-i*11,.13),8,40+i*2+(u>0),leds=warm,ledm=1,ledn=1100,leds_r=.09,trunkled=1)
    B=MB(); [B.box(((X0+X1)/2,FY-3+i*5.4,15.6),(X1-X0+4,.35,.25),led('yane',(1,.74,.44),2.4)) for i in range(8)]; [B.box((X0+i*8.4,FY+16,15.7),(.35,39,.2),led('yane',(1,.74,.44),2.4)) for i in range(11)]
    B.done('hiroba')
parked((-1.55,Y+.05,.13),math.pi/2+.12,5,-.72,skip={'photo':(3,4),'up':(3,4),'unlock':(2,3),'go':(3,),'arrive':(3,4)}.get(MODE,())); port(-2.05,2.0,Y-.95,Y+.95,Z,(2.75,Y+.55,.13),-.12); tactile(-14,14,Y-1.75,Z)
CA=(.2,Y-7.6,1.75); TA=(-1.2,FY,16.5); LENS=22; HZ=(19000,(.075,.045,.090)); FLY0=4700.
if MODE: exec(open('st_modes.py').read()); sys.exit()
H=human.Human('Male_Adult_10',hero=True); H.root.location=(.35,Y-3.0,.135); H.root.rotation_euler.z=math.pi/2+.06; H.up(); H.pose_from('m_walk_start',14)
camera(CA,TA,LENS); fill(H,CA,70); point((0,Y-1,4.6),240,(1,.9,.78),.4)
save('n_station',A1,A2)
