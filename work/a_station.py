from common import *
import sys,os
s=reset(); world(); haze(1500)
M=OSM('osakasta',34.7008+22/110950,135.4956+62/(111320*math.cos(math.radians(34.7))),-30.8); P=list(M.polys('building'))
def sk(t,p,i):
    if os.environ.get('MODE') in('open','up'): # 急降下の通り道を空ける
        hh=height(t,p,i)
        if any(abs(x)<34 and y<-40 and hh>(-y-46)/1.15-6 and y>-330 for x,y in p): return True
    if i==161450829 or t.get('building')=='roof': return True
    return any(-60<x<60 and -56<y<28 for x,y in p) or min(q[0] for q in p)<0<max(q[0] for q in p) and min(q[1] for q in p)<-36<max(q[1] for q in p)
F=[facade('f1',lit=.7,power=1.9),facade('f2',lit=.6,power=1.9,cell=(3.2,3.8),glassy=.6,pal=[(.12,.13,.15),(.3,.3,.3),(.2,.21,.23),(.45,.44,.42)]),facade('f3',lit=.55,cell=(1.6,3.6),win=(.2,.3,.85))]; RF=mat('roof',(.22,.22,.24),.8)
buildings(P,F,RF,skip=sk,hfun=lambda t,p,i:height(t,p,i) if i!=17915329 else 28)
sg=[p for t,p,i in P if i==161450829][0]; cx=sum(q[0] for q in sg)/len(sg); cy=sum(q[1] for q in sg)/len(sg); print('SG',[(round(x),round(y)) for x,y in sg],cx,cy)
st=facade('sg',pal=[(.62,.56,.47),(.58,.53,.45)],lit=.8,cell=(1.9,4.1),win=(.2,.2,.86),glassy=-1,coolf=.12,power=1.9,shop=1.6); buildings([({},sg,3)],[st],RF,hfun=lambda *a:58)
tw=[(cx+(x-cx)*.72,cy+(y-cy)*.62) for x,y in sg]; buildings([({'min_height':58},tw,5)],[facade('sgt',pal=[(.5,.48,.44),(.45,.44,.42)],lit=.75,cell=(1.7,3.9),win=(.12,.2,.9),glassy=.9,coolf=.5)],RF,hfun=lambda *a:150)
fy=min(q[1] for q in sg); 
# 地面・道路（X方向が市道南北線）
asp=ptex('asp','clean_asphalt',3.2,wet=1,puddle=.42,tint=(.75,.78,.82)); pav=ptex('pav','concrete_pavement',2.4,wet=1,puddle=.30,tint=(.75,.73,.72)); pv2=ptex('pv2','brick_pavement_02',2.2,wet=1,puddle=.34,tint=(1.1,1.05,1.05))
GR=115 if os.environ.get('MODE') in('open','up') else 900; poly_flat('gnd',[(-GR,-GR),(GR,-GR),(GR,GR),(-GR,GR)],-.02,pav); poly_flat('road',[(-400,-25),(400,-25),(400,8),(-400,8)],0,asp)
box('kerbN',(0,8.15,.06),(800,.3,.16),mat('kerb',(.35,.35,.34),.6)); box('kerbS',(0,-25.15,.06),(800,.3,.16),mat('kerb',(.35,.35,.34),.6))
poly_flat('walk',[(-400,-60),(400,-60),(400,-25.3),(-400,-25.3)],.13,pv2); poly_flat('walkN',[(-400,8.3),(400,8.3),(400,60),(-400,60)],.13,pav)
wl=mat('line',(.62,.63,.62),.5); L=[]
for y in(-21.7,-18.4,-4.9,-1.6,1.7): L+=[(x*9.,y,5,.14,0) for x in range(-30,31)]
L+=[(0,-24.6,700,.14,0),(0,7.5,700,.14,0),(0,-14.9,700,.14,0),(0,-8.2,700,.14,0)]; rects('lines',L,.006,wl)
poly_flat('med',[(-300,-14.4),(300,-14.4),(300,-8.7),(-300,-8.7)],0,mat('medk',(.3,.3,.29),.7),.18)
random.seed(3)
hd=mat('hedge',(.05,.10,.035),.9); 
vs=[];fs=[]
for i in range(9000):
    x,y,z=random.uniform(-45,45),random.uniform(-13.6,-9.5),.2+.32*random.random(); a=random.uniform(0,6.28); q=.07; n=len(vs); vs+=[(x+q*math.cos(a+j*1.57),y+q*math.sin(a+j*1.57),z+random.uniform(-.04,.04)) for j in range(4)]; fs.append((n,n+1,n+2,n+3))
meshobj('hedge',vs,fs,hd); box('hin',(0,-11.55,.28),(90,3.9,.25),mat('hedge2',(.008,.018,.008),.95))
warm=[led('lw',(1,.55,.18),13),led('lw2',(1,.68,.3),11)]
for i,x in enumerate(range(-40,41,10)): tree((x+3,10.6,.13),9.5,i,leds=warm,ledm=1,ledn=6500,leds_r=.014,trunkled=1)
for x in(-36,-18,0,18,36): lamp((x-3,9,.13),7.5,1.6,-math.pi/2,420)
for x in(-27,-9,9,27): lamp((x,-25.9,.13),7.5,1.6,math.pi/2,330)
wl_=led('stw',(1,.93,.8),6); text('大阪駅',3.4,(4,fy-1.0,30),wl_,depth=.25); text('OSAKA STATION',1.25,(4,fy-1.0,27.3),wl_,depth=.15)
for i in range(19): box('pier',(-11+i*6.0,fy-.35,29),(.9,.9,58),mat('pierm',(.6,.55,.47),.6))
for k in range(3): box('band',(43,fy-.4,8.2+k*24.6),(108,1.0,1.1),mat('pierm',(.6,.55,.47),.6))
wall('dept',(-12,fy-.86),(114,fy-.86),11.2,26.7,1.35,u0=.12); box('cor',(51,fy-1.0,11.5),(128,1.3,.7),mat('pierm',(.6,.55,.47),.6))
EB=[]
for z in(12.1,): EB+=along([(-12,fy-1.75,z),(114,fy-1.75,z)],.42,[4,0])
for i in range(19): EB+=along([(-11+i*6.0-.5,fy-.95,12.5),(-11+i*6.0-.5,fy-.95,57)],.75,4)
EB+=along([(-12,fy-.95,58),(114,fy-.95,58)],.5,[4,0]); bulbs('eb',EB,bmats(.8),.075)

for i in range(10): area((-30+i*7,fy-1.4,5),(-30+i*7,fy-9,0),3,190,(1,.68,.38)); area((-30+i*7,fy-2.2,12.6),(-30+i*7,fy-.4,46),1.2,330,(1,.60,.30))
CT=[]; Rt=random.Random(3); tx,ty=11.5,fy-6.5
for i in range(3800): t=Rt.random()**.75; h=11.5*(1-t)+.9; r=(3.6*t+.1)*(1+.1*math.sin(h*5)); a=Rt.uniform(0,6.283); CT.append((tx+r*math.cos(a),ty+r*math.sin(a),h,Rt.choice([0,0,4,4,1,2])))
cyl('tre',(tx,ty,.2),(tx,ty,12.2),3.5,hmat('treeg',(.02,.07,.03)),None,24,r2=.1); bulbs('ctr',CT,bmats(1.1),.05); cyl('sta',(tx,ty-.2,12.9),(tx,ty+.2,12.9),.75,led('star',(1,.45,.06),12),None,5); area((tx,ty-3,7),(tx,ty-7,0),4,320,(1,.6,.28))
bus((-6.5,3.2,0),0,dest='難波'); car((13.5,-.2,0),0,(.02,.02,.022),'taxi'); car((-14,-3.4,0),0,(.45,.46,.47),'sedan'); car((9,-20,0),math.pi,(.015,.02,.05),'van'); car((26,-16.7,0),math.pi,(.3,.02,.02))
people([('Business_Male_01',(-3,12.5,.13),0,5),('Female_Adult_14',(3.5,13.2,.13),math.pi,12),('Business_Female_01',(6.8,11.8,.13),0,20),('Male_Adult_05',(-8,13,.13),math.pi,16),('Female_Adult_15',(11,13.6,.13),math.pi,8),('Business_Male_03',(-12.5,12.2,.13),0,24)])
# ポート（枠・自転車・案内板）
Y=-28.3; Z=.137
parked((-1.55,Y+.05,.13),math.pi/2+.12,5,-.72,skip={'ret':(3,4),'photo':(3,4),'up':(3,4),'unlock':(2,3),'go':(3,),'arrive':(3,4)}.get(os.environ.get('MODE',''),())); port(-2.05,2.0,Y-.95,Y+.95,Z,(2.75,Y+.55,.13),-.12); tactile(-14,14,Y-1.75,Z)
import os
MODE=os.environ.get('MODE','')
if MODE=='ret': exec(open('ret.py').read()); sys.exit()
if MODE: exec(open('st_modes.py').read()); sys.exit()
H=human.Human('Male_Adult_10',hero=True); H.root.location=(.35,Y-3.0,.135); H.root.rotation_euler.z=math.pi/2+.06; H.up(); H.pose_from('m_walk_start',14)
mk=mat('mkg',(0,.62,.5),.4,emit=(0,.75,.6),es=1.3); mw=mat('mkw',(1,1,1),.4,emit=(1,1,1),es=1.5)
lathe('mk1',[(.001,Z+.004),(.62,Z+.004)],mk,axis='Z',seg=64,center=(.35,Y-3.0,0),closed=False); lathe('mk2',[(.62,Z+.004),(.70,Z+.004)],mw,axis='Z',seg=64,center=(.35,Y-3.0,0),closed=False); bikeicon((.35,Y-3.0,Z+.012),.38,mw)
cam=(.2,Y-7.0,2.6); camera(cam,(.25,Y+6,2.15),29); fill(H,cam,70); point((0,Y-1,4.6),240,(1,.9,.78),.4)
import sys
save('a_station',int(sys.argv[1]) if len(sys.argv)>1 else 40,int(sys.argv[2]) if len(sys.argv)>2 else 100)
