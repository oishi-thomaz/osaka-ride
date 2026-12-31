from nw import *
s=reset(); sky_n(); haze(420,(.10,.058,.075)); palN(); soko()
pv=ptex('pv','cobblestone_floor_04',2.2,wet=1,puddle=.4,tint=(.85,.80,.74)) if os.path.exists('../tex/cobblestone_floor_04') else ptex('pv','stone_pavers',2.2,wet=1,puddle=.4,tint=(.85,.78,.70)); poly_flat('rd',[(-40,-40),(40,-40),(40,120),(-40,120)],0,pv)
row(-14,70,4.3,1,31,6.5,9,False,['lat','mushiko','lat'],True,.7); row(14,70,-4.3,-1,33,6.5,9,False,['mushiko','lat'],True,.7)
# カピタン部屋：白壁・緑のベランダと外階段
GN=mat('midori',(.055,.24,.17),.42,coat=.3); GN2=mat('midori2',(.03,.15,.11),.45); WH=mat('shiroD',(.80,.77,.70),.7); gl=led('dgl',(1,.66,.34),2.3)
W=20; D=9; B=MB(place(-5.6,-8,0,math.pi/2)); B.box((W/2,D/2,3.6),(W,D,7.2),WH); hip(B,W,D,7.3,2.9,TL,.9) if False else None
B.T=place(-5.6-D/2,-8+W/2,0,math.pi/2); eave(B,W/2+1.0,D/2+1.9,7.1,W/2-D/2+.5,.12,10.4,0,TL,TLR,pitch=.32,th=.16,sag=.1,nu=6); B.T=place(-5.6,-8,0,math.pi/2)
B.box((W/2,-.75,3.35),(W,1.7,.22),GN); B.box((W/2,-1.58,3.35),(W+.1,.10,.34),GN2)
for i in range(9): x=.12+i*(W-.24)/8; B.box((x,-1.5,1.65),(.17,.17,3.3),GN); B.box((x,-1.5,5.2),(.15,.15,3.5),GN); [B.beam((x+q*.08,-1.5,6.35),(x+q*.62,-1.5,6.92),.08,.08,GN) for q in(-1,1)]
for z in(3.62,4.38): B.box((W/2,-1.5,z),(W,.10,.09),GN)
for i in range(int(W/.17)): B.box((.1+i*.17,-1.5,4.0),(.045,.045,.72),GN)
B.box((W/2,-1.5,6.95),(W+.2,.2,.22),GN)
for i in range(8):
    x=(i+.5)*W/8
    shutter(B,x,-.02,5.15,1.0,1.9,GN,gl,WH); 
    if i not in(3,): shutter(B,x,-.02,1.75,1.0,1.7,GN,gl,WH)
# 外階段（二方から上る三角屋根の階段）
for q in(-1,1):
    for k in range(13): B.box((W*.44+q*(3.9-k*.26),-2.35,(k+1)*3.4/13-.08),(.34,1.3,.14),GN2)
    for z in(0,.85): B.beam((W*.44+q*4.0,-2.95,z+.1),(W*.44+q*.55,-2.95,z+3.45),.08,.10 if z else .24,GN)
    for k in range(8): x=W*.44+q*(3.9-k*.45); zz=k*.45*3.4/3.4; B.box((x,-2.95,zz+.45),(.05,.05,.85),GN)
B.box((W*.44,-2.35,3.42),(1.3,1.3,.14),GN2); [B.box((W*.44+q*.6,-2.95,3.0),(.14,.14,6.0),GN) for q in(-1,1)]; B.add([(W*.44-1.3,-3.2,6.0),(W*.44+1.3,-3.2,6.0),(W*.44,-3.2,6.95),(W*.44-1.3,-1.2,6.0),(W*.44+1.3,-1.2,6.0),(W*.44,-1.2,6.95)],[(0,1,2),(0,2,5,3),(1,4,5,2)],GN); B.done('kapitan')
for i in range(5): area((-6.2,-6+i*4,6.7),(-6.2,-6+i*4,3.5),1.8,52,(1,.76,.48)); area((-6.2,-6+i*4,3.15),(-6.2,-6+i*4,0),1.8,46,(1,.70,.40))
for i in range(4): spot((-2.9,-6+i*5,.25),(-5.6,-6+i*5,4.6),330,(1,.84,.62),1.8)
for u in(-1,1): andon([(u*3.05,y,0) for y in range(-6 if u>0 else 13,60,3)],.42,.24,5,26)
YL=led('ryel',(1,.50,.035),2.6); RD=led('rred',(1,.05,.014),2.6); L=[]
for k,y in enumerate((2,6.5,11.5,17,23,30,38)): L.append(strings((-3.6,y,6.4),(3.7,y+1,6.1),9,.7,None,.27))
lamps([p for q in L[::2] for p in q],YL,.27); lamps([p for q in L[1::2] for p in q],RD,.27); [area((0,y,5),(0,y,0),4,190,(1,.58,.24)) for y in(4,12,20,30)]
B=MB(); B.pole((2.95,-1.4,0),(2.95,-1.4,8.6),.055,mat('polew',(.7,.7,.68),.4),None,10); [B.grid(lambda i,j,k=k:V((2.98+1.75*i,-1.4+.16*math.sin(i*5.2)*i,8.35-.36*k-.36*(1-j)-.10*i*i)),10,1,m) for k,m in enumerate((mat('hr',(.55,.02,.02),.8),mat('hw',(.8,.8,.78),.8),mat('hb',(.02,.06,.32),.8)))]; B.done('hata')
from terra import Terra,land,town
T=Terra(32.7437,129.8735,75); land(T,5200,60,cy=2700,zoff=-3,sea=False,hole=330); town(T,12000,near=230,zoff=-3,pt=1.1,power=3,rmax=4200,skip=lambda x,y:y<150)
people([('Female_Adult_14',(1.5,6.4,0),-1.57,5),('Female_Adult_12',(2.1,6.7,0),-1.57,20),('Business_Male_01',(-1.4,11,0),1.57,14),('Female_Adult_05',(-1.9,18,0),-1.57,3),('Male_Adult_17',(1.0,24,0),1.57,18)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(.55,.4,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:0,z=lambda y:0,y0=.45,dx=.55)
cam=(1.75,-5.4,1.5); camera(cam,(-2.0,9,3.9),23); area((1.9,-2.6,3.4),(.55,.4,1.2),1.3,38,(1,.84,.66))
save('n_dejima',A1,A2)
