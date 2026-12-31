from wa import *
s=reset(); sky_dusk(); haze(1500,(.15,.085,.13)); pal()
MODE=os.environ.get('MODE','')
FY=44.; LA,LO=34.98754-(FY+17)/110950,135.75933  # タワーが x=0、南の駅側が手前
M=OSM('ky_station',LA,LO,0); P=list(M.polys('building'))
def sk(t,p,i):
    if i in(120374257,5333011,516084204) or t.get('building')=='roof': return True
    if MODE in('open','up'):
        hh=height(t,p,i)
        if any(abs(x)<34 and y<-40 and hh>(-y-46)/1.15-6 and y>-330 for x,y in p): return True
    return any(-75<x<60 and -75<y<FY-4 for x,y in p) or min(q[0] for q in p)<0<max(q[0] for q in p) and min(q[1] for q in p)<-36<max(q[1] for q in p)
F=[facade('f1',lit=.75,power=1.9,shop=1.4),facade('f2',lit=.65,power=1.9,cell=(3.2,3.8),glassy=.6,shop=1.3,pal=[(.12,.13,.15),(.3,.3,.3),(.2,.21,.23),(.45,.44,.42)]),facade('f3',lit=.6,cell=(1.6,3.6),win=(.2,.3,.85))]; RF=mat('roof',(.22,.22,.24),.8)
buildings(P,F,RF,skip=sk,hfun=lambda t,p,i:min(height(t,p,i),31))
# 京都タワービル：横長の窓が並ぶ高さ31mの建物
hb=[p for t,p,i in P if i==120374257][0]; x0,x1=min(q[0] for q in hb),max(q[0] for q in hb); y1=max(q[1] for q in hb); print('hotel',round(x0),round(x1),round(min(q[1] for q in hb)),round(y1))
x0,x1=-27,27; B=MB(); wl=mat('towerb',(.62,.60,.57),.5); B.box(((x0+x1)/2,FY+17,15.5),(x1-x0,34,31),wl)
R=random.Random(4); wn_=[led('tw1',(1,.70,.38),1.9),led('tw2',(1,.86,.66),2.2),led('tw3',(1,.60,.28),1.3),mat('twd',(.03,.04,.06),.1)]
for k in range(7):
    z=6.6+k*3.55
    for i in range(27): x=x0+1+i*2.0; B.box((x,FY-.04,z),(1.9,.10,2.15),R.choice([wn_[0],wn_[0],wn_[1],wn_[2],wn_[3]])); [B.box((x+q,FY-.11,z),(.07,.06,2.15),BK) for q in(-.95,-.32,.32)]; B.box((x,FY-.11,z+.45),(1.9,.05,.05),BK); B.box((x+R.uniform(-.5,.5),FY-.10,z-.75),(R.uniform(.5,1.1),.02,R.uniform(.3,.7)),BK)
    for i in range(16): y=FY+1+i*2.05; [B.box((u,y,z),(.10,1.9,2.15),R.choice(wn_)) for u in(x0-.04,x1+.04)]
    B.box((0,FY-.28,z+1.55),(x1-x0+.6,.7,.95),wl)
for i in range(14): B.box((x0+2+i*3.85,FY-.05,2.3),(3.5,.1,3.9),led('tshop',(1,.72,.42),2.6)); B.box((x0+.1+i*3.85,FY-.25,2.4),(.5,.6,4.8),wl)
B.box((0,FY-.45,30.0),(30,.5,3.0),mat('kanb',(.02,.03,.10),.4,emit=(.03,.07,.6),es=.9)); B.box((0,FY-1.6,4.75),(x1-x0+1,3.4,.5),wl); B.done('towerbld'); text('京都タワー',2.3,(0,FY-.9,30.1),led('twt',(1,.95,.88),6),depth=.15); 
# 塔：白い円筒、展望台、紅白の頂部
c=(0,FY+17,0); tm=mat('towerw',(.80,.74,.70),.45); rd=mat('towerr',(.72,.07,.02),.4,emit=(1,.10,.03),es=.55); lt=lambda n,p,m,seg=64:lathe(n,p,m,axis='Z',seg=seg,center=c,closed=False)
lt('tb0',[(11,31),(11,33.2),(10.2,33.6)],tm); lt('tb1',[(10.8,33.6),(10.9,36.0)],led('tblue',(.06,.16,1),5.5)); lt('tb2',[(11.2,36),(11.2,36.5),(8.4,37.4),(7.2,39.0),(4.4,41.6),(3.65,45)],mat('towerbl',(.25,.32,.7),.4,emit=(.05,.13,1),es=.8))
lt('ts',[(3.65,45),(3.1,60),(2.75,75),(2.65,88),(2.9,93),(3.7,96.2)],tm); lt('td0',[(3.7,96.2),(6.3,98.0),(8.0,99.4)],rd); lt('td1',[(8.0,99.4),(8.25,99.9),(8.25,100.5)],led('tring',(1,.35,.22),7)); lt('td2',[(8.1,100.5),(8.0,103.2)],led('tdeck',(1,.80,.55),3.2)); [cyl('dk',(8.12*math.cos(a),c[1]+8.12*math.sin(a),100.4),(8.02*math.cos(a),c[1]+8.02*math.sin(a),103.3),.13,tm,None,6) for a in[i*math.pi/16 for i in range(32)]]
lt('td3',[(8.4,103.2),(8.4,103.9),(6.5,105.0),(4.4,106.0)],rd); lt('td4',[(4.4,106),(4.3,108.4)],led('tdeck2',(1,.62,.32),4)); lt('td5',[(4.6,108.4),(4.4,109.2),(2.6,110.3),(2.3,113.5)],rd); lt('td6',[(2.3,113.5),(1.9,118)],led('ttop',(1,.72,.40),4.5)); lt('td7',[(1.95,118),(1.5,119),(1.1,123)],rd); lt('td8',[(.75,123),(.4,131)],led('tpin',(1,.80,.58),6))
for a in range(8): q=a*math.pi/4+.2; spot((9.6*math.cos(q),c[1]+9.6*math.sin(q),37.6),(1.5*math.cos(q),c[1]+1.5*math.sin(q),80),15000,(1,.80,.72),.55); spot((5.5*math.cos(q),c[1]+5.5*math.sin(q),44),(2.6*math.cos(q),c[1]+2.6*math.sin(q),60),9000,(1,.74,.64),.8)
# 地面・道路
asp=ptex('asp','clean_asphalt',3.2,wet=1,puddle=.44,tint=(.72,.74,.80)); pv2=ptex('pv2','stone_pavers',2.2,wet=1,puddle=.36,tint=(.90,.84,.80)); pav=ptex('pav','concrete_pavement',2.4,wet=1,puddle=.32,tint=(.75,.73,.72)); kb=mat('kerb',(.35,.35,.34),.6)
GR=115 if MODE in('open','up') else 900; poly_flat('gnd',[(-GR,-GR),(GR,-GR),(GR,GR),(-GR,GR)],-.02,pav); poly_flat('road',[(-400,-25),(400,-25),(400,36),(-400,36)],0,asp); box('kerbS',(0,-25.15,.06),(800,.3,.16),kb); box('kerbN',(0,36.15,.06),(800,.3,.16),kb)
poly_flat('walk',[(-400,-70),(400,-70),(400,-25.3),(-400,-25.3)],.13,pv2); poly_flat('walkN',[(-400,36.3),(400,36.3),(400,FY),(-400,FY)],.13,pav); wl_=mat('line',(.62,.63,.62),.5); L=[]
for y in(-21.7,-18.4,24,28,32): L+=[(x*9.,y,5,.14,0) for x in range(-30,31)]
L+=[(0,-24.6,700,.14,0),(0,-14.9,700,.14,0),(0,20.4,700,.14,0)]; rects('lines',L,.006,wl_)
# バスのりばの島と上屋、植え込みの紅葉
for (ya,yb) in((-14.4,-8.6),(4.2,9.4)): poly_flat('med',[(-90,ya),(90,ya),(90,yb),(-90,yb)],0,pv2,.18)
C=MB()
for x in(-32,-10.5,15.5,37):
    y=6.8; C.box((x,y,3.5),(17,3.6,.18),mat('uwaya',(.30,.30,.32),.4)); C.box((x,y,3.36),(16.4,.35,.07),led('uw',(1,.80,.55),7)); [C.box((x+q,y+1,1.8),(.16,.16,3.3),BK) for q in(-7,0,7)]; [area((x+q,y,3.3),(x+q,y,0),2.4,130,(1,.72,.44)) for q in(-4.5,4.5)]
C.done('uwaya'); 
hv=[];hf=[]; 
for i in range(9000):
    x,y,z=R.uniform(-45,45),R.uniform(-13.8,-9.2),.2+.34*R.random(); a=R.uniform(0,6.28); n=len(hv); hv+=[(x+.07*math.cos(a+j*1.57),y+.07*math.sin(a+j*1.57),z+R.uniform(-.04,.04)) for j in range(4)]; hf.append((n,n+1,n+2,n+3))
meshobj('hedge',hv,hf,mat('hedge',(.05,.09,.03),.9)); box('hin',(0,-11.5,.28),(90,4.6,.25),mat('hedge2',(.008,.018,.008),.95))
for i,(x,h,cc) in enumerate(((-6.6,4.6,0),(-13.5,5.4,1),(6.4,4.8,0),(13.2,5.6,2),(-21,5.4,0),(21,5.4,3),(-29,5.6,1),(29,5.6,0))): maple((x,-11.4,.15),h,820+i,cc,10000 if abs(x)<15 else 6000,.085,light=(0,-1.7,330),glow_=.10)
warm=[led('lw',(1,.55,.18),13),led('lw2',(1,.68,.3),11)]
for i,x in enumerate(range(-44,45,11)): tree((x+3,38.6,.13),8.5,i,leds=warm,ledm=1,ledn=3800,leds_r=.024,trunkled=1)
for x in(-27,-9,9,27): lamp((x,-25.9,.13),7.5,1.6,math.pi/2,330); lamp((x+5,37,.13),8,1.6,-math.pi/2,420)
for x in range(-24,25,8): area((x,FY-2.4,4.4),(x,FY-8,0),3,260,(1,.70,.40))
andon([(x*1.0,-26.6,.14) for x in[-11+i*1.35 for i in range(17)] if not -2.6<x<3.4],.5,.25,5,20)
if MODE not in('open','up'): mountain([(x,2300+60*math.sin(x*.004),190+70*math.sin(x*.003+1)+22*math.sin(x*.013)) for x in range(-2400,2401,110)],forest('mt',(.03,.03,.04),(.10,.06,.05),.03,12),back=400)
bus((-9.5,1.0,0),0,dest='清水寺',col=(.62,.70,.58),stripe=(.03,.22,.08)); bus((17,12.8,0),0,dest='金閣寺',col=(.62,.70,.58),stripe=(.03,.22,.08)); car((13.5,26,0),0,(.02,.02,.022),'taxi'); car((-14,22,0),0,(.45,.46,.47)); car((9,-20,0),math.pi,(.015,.02,.05),'van'); car((26,-16.7,0),math.pi,(.3,.02,.02))
people([('Business_Male_01',(-5,7.4,.18),0,5),('Female_Adult_14',(4.5,8.2,.18),math.pi,12),('Business_Female_01',(8.8,7.8,.18),0,20),('Male_Adult_05',(-14,8,.18),math.pi,-16),('Female_Adult_15',(12,8.6,.18),math.pi,-8),('Business_Male_03',(-17.5,7.2,.18),0,24)])
Y=-28.3; Z=.137
if MODE in('open','up'): # 京都駅ビル：南側の長い建物と、線路・ホーム
    B=MB(); gl_=mat('ekig',(.05,.06,.08),.12,coat=.6,emit=(1,.66,.36),es=.35); dk=mat('ekid',(.13,.125,.14),.5); al=led('ekil',(1,.72,.42),1.7); al2=led('ekil2',(1,.78,.52),1.7)
    for xa,xb,ya,yb,h in((-235,-36,-150,-84,40),(36,232,-150,-84,40),(-36,36,-150,-84,20)):
        B.box(((xa+xb)/2,(ya+yb)/2,h/2),(xb-xa,yb-ya,h),dk); B.box(((xa+xb)/2,(ya+yb)/2,h+.6),(xb-xa-8,yb-ya-8,1.2),mat('ekir',(.17,.17,.19),.6)); n=int((xb-xa)/6)
        for i in range(n):
            for k in range(int(h/5)): 
                if random.random()<.72: B.box((xa+3+i*6,yb+.08,3+k*5),(5.2,.12,3.6),random.choice([al,al,al2,gl_]))
        for i in range(0,n,2): B.box((xa+6+i*6,(ya+yb)/2,h+1.4),(1.2,yb-ya-16,.4),random.choice([al,al2,gl_]))
    B.box((0,-117,21.5),(66,58,1.),gl_); [B.box((-33+i*6,-117,22.2),(.5,58,.5),al2) for i in range(12)]; [B.box((0,-90-i*9,22.2),(66,.4,.4),al2) for i in range(7)]
    for i in range(12): B.box((0,-168-i*13,4.5),(520,7.5,.6),mat('homu',(.20,.20,.22),.6)); [B.box((-250+k*18,-164.0-i*13,4.2),(9,.4,.4),al2) for k in range(28)]
    B.done('eki'); poly_flat('senro',[(-600,-335),(600,-335),(600,-152),(-600,-152)],.05,mat('senro',(.045,.042,.045),.9))
parked((-1.55,Y+.05,.13),math.pi/2+.12,5,-.72,skip={'photo':(3,4),'up':(3,4),'unlock':(2,3),'go':(3,),'arrive':(3,4)}.get(MODE,())); port(-2.05,2.0,Y-.95,Y+.95,Z,(2.75,Y+.55,.13),-.12); tactile(-14,14,Y-1.75,Z)
CA=(.2,Y-7.6,1.75); TA=(.12,FY,25.5); LENS=22; HZ=(16500,(.17,.10,.15))
if MODE: exec(open('st_modes.py').read()); sys.exit()
H=human.Human('Male_Adult_10',hero=True); H.root.location=(.35,Y-3.0,.135); H.root.rotation_euler.z=math.pi/2+.06; H.up(); H.pose_from('m_walk_start',14)
mk=mat('mkg',(0,.62,.5),.4,emit=(0,.75,.6),es=1.3); mw=mat('mkw',(1,1,1),.4,emit=(1,1,1),es=1.5)
lathe('mk1',[(.001,Z+.004),(.62,Z+.004)],mk,axis='Z',seg=64,center=(.35,Y-3.0,0),closed=False); lathe('mk2',[(.62,Z+.004),(.70,Z+.004)],mw,axis='Z',seg=64,center=(.35,Y-3.0,0),closed=False); bikeicon((.35,Y-3.0,Z+.012),.38,mw)
camera(CA,TA,LENS); fill(H,CA,70); point((0,Y-1,4.6),240,(1,.9,.78),.4)
save('y_station',A1,A2)
