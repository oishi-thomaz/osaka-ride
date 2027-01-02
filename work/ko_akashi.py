from ko import *
s=reset(); world(top=(.010,.032,.135),hor=(.48,.165,.095),low=(.09,.055,.07)); haze(11000,(.20,.082,.07),1.7); palN()
# 明石海峡大橋：舞子から。主塔298m、中央支間1991m
la,lo=34.6305,135.0335; T=Terra(la,lo,193); ZO=-2.3; 
try: land(T,9000,45,cy=5200,zoff=ZO,sea=False,hole=150); town(T,16000,near=1500,zoff=ZO,pt=1.5,power=1.5,rmax=9500,skip=lambda x,y:y<1200)
except Exception as e: print('land',e)
# 淡路の山なみ（標高タイルの外は近い形で補う）
mountain([(x,5600+300*math.sin(x*.0012),95+130*math.exp(-((x+500)/900)**2)+90*math.exp(-((x-900)/800)**2)+22*math.sin(x*.006)) for x in range(-5200,5201,130)],mat('awaji',(.035,.030,.045),.95),back=1500); R=random.Random(4); bulbs('awL',[(R.gauss(-300,1100),5450+R.uniform(-40,40),R.uniform(4,26),R.choice([0,4,4,4,2])) for _ in range(900)],bmats(1.8),4.2)
poly_flat('umi',[(-9000,9.5),(9000,9.5),(9000,9000),(-9000,9000)],-1.9,water('umiA',.40,.07,(.006,.014,.024),.04))
# 橋は右手前から奥へ。局所 x が橋軸（0=手前の主塔）
AN_=math.radians(97); BX,BY=120,640; M_=place(BX,BY,0,AN_); B=MB(M_); TW=mat('ak',(.50,.54,.56),.45,emit=(.62,.80,1),es=.10); W=17.7; HT=297.; S=1991.; DZ=72.; CB=led('akc',(.8,.9,1),2)
def towerA(x):
    for v in(-W,W): B.add([(x+a*(7.4-2.4*z/HT),v*(1.30-.30*z/HT)+b*(3.3),z) for z in(0,HT) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],TW)
    zs_=[18,DZ-8,DZ+34,DZ+92,DZ+150,HT-8]; 
    for a,b in zip(zs_,zs_[1:]): va,vb=W*(1.30-.30*a/HT),W*(1.30-.30*b/HT); B.beam((x,-va,a),(x,vb,b),5,4.6,TW); B.beam((x,va,a),(x,-vb,b),5,4.6,TW)
    for z in zs_[1:]: v=W*(1.30-.30*z/HT); B.beam((x,-v,z),(x,v,z),6,6.5,TW)
    B.pole((x,0,-6),(x,0,8),40,hmat('akf',(.40,.40,.40)),None,40); B.box((x,-W,HT+2),(2,2,4),led('red',(1,.04,.02),30)); B.box((x,W,HT+2),(2,2,4),led('red',(1,.04,.02),30))
towerA(0); towerA(S); 
cz=lambda x:(DZ+8+(HT-DZ-8)*((x-S/2)/(S/2))**2) if 0<=x<=S else HT-(HT-DZ+4)*(-x/960 if x<0 else (x-S)/960)**.93
xs=[-900+i*28.4 for i in range(133)]; CL=[]
for v in(-W,W):
    for a,b in zip(xs,xs[1:]): B.beam((a,v,cz(a)),(b,v,cz(b)),1.5,1.5,TW)
    for x in xs: 
        if cz(x)-DZ>6 and abs(x)>10 and abs(x-S)>10: B.beam((x,v,DZ+6),(x,v,cz(x)),.42,.42,TW)
for z in(DZ-8,DZ+6): [B.box((S/2,v,z),(S+1900,1.6,1.8),TW) for v in(-W,W)]
B.box((S/2,0,DZ+4.5),(S+1900,2*W,1.2),hmat('akd',(.20,.21,.22)))
for x in range(-940,2960,16): [B.beam((x,v,DZ-8),(x+8*(1 if (x//16)%2 else -1)+0,v,DZ+6),.9,.9,TW) for v in(-W,W)]; B.box((x,0,DZ-8),(.9,2*W,.9),TW)
for x in(-905,S+930): B.box((x,0,40),(70,44,86),hmat('akf',(.40,.40,.40)))
for x in(-1010,-1090,-1170): B.box((x,0,DZ/2-6),(9,30,DZ-4),hmat('akf',(.40,.40,.40)))
B.box((-1080,0,DZ),(260,2*W,10),TW); B.done('akashi')
# 主ケーブルの七色の灯り
RB=[(1,.05,.03),(1,.30,.03),(1,.70,.08),(.10,.85,.20),(.04,.50,1),(.20,.12,1),(.75,.08,.95)]; cm=[led(f'niji{i}',c,13) for i,c in enumerate(RB)]; Q=[]
for v in(-W,W):
    x=-880
    while x<S+880: 
        u=(x%S)/S if 0<=x<=S else abs(x if x<0 else x-S)/960*.5; Q.append((*(M_@V((x,v,cz(x)+2.4))),min(6,int(u*7)))); x+=15
bulbs('niji',Q,cm,2.6); bulbs('kouroA',[(*(M_@V((x,v*.8,DZ+12))),4) for x in range(-930,2950,42) for v in(-W,W)],bmats(1.8),1.5)
for x in(0,S):
    for v in(-1,1): spot(M_@V((x-120,v*95,4)),M_@V((x,v*W,190)),2.6e6 if x==0 else 2.6e6,(.55,.74,1),.9)
# 手前：舞子の海べの遊歩道と松
pv=ptex('pv','stone_pavers',2.2,wet=1,puddle=.42,tint=(.80,.76,.74)); poly_flat('path',[(-300,-70),(300,-70),(300,9),(-300,9)],.02,pv); B=MB(); B.box((0,9.3,-.9),(600,.7,2.0),ST); B.box((0,9.2,.2),(600,.5,.3),ST); [B.box((0,9.2,z),(300,.05,.05),BK) for z in(.62,1.05)]; [B.box((-45+i*1.5,9.2,.7),(.06,.06,.8),BK) for i in range(61)]; B.done('gogan')
def matuA(x,y,h,lean,sd):
    R=random.Random(sd); B=MB(); bk=mat('mkiA',(.085,.055,.040),.9); P=[V((x,y,0))]; d=V((lean,0,1)).normalized()
    for i in range(9): d=(d+V((R.uniform(-.25,.25)+lean*.1,R.uniform(-.15,.15),.10))).normalized(); P.append(P[-1]+d*h/9)
    [B.pole(P[i],P[i+1],.24*(1-i/10),bk,.24*(1-(i+1)/10),10) for i in range(9)]; B.done('mki')
    for i in range(4,10): 
        for _ in range(2): q=P[i]+V((R.uniform(-1.5,1.5),R.uniform(-1,1),R.uniform(-.1,.4))); leafy('matu',(q.x,q.y,q.z-.55),R.uniform(.9,1.5),.9,2600,(.016,.040,.016),sd*20+i*2+_,.085,trunk=False)
    spot((x+.8,y-1.6,.3),(x,y,h*.8),420,(1,.76,.44),1.6)
matuA(-6.0,5.0,7.4,-.10,3)
for x in(-4.2,10): lamp((x,7.6,.03),4.2,0,0,200,style='ball')
andon([(x,8.2,.03) for x in[-15+i*1.5 for i in range(21)]],.42,.21,4.5,12); SHIP=empty('fune',(-95,520,-1.9)); SHIP.rotation_euler.z=.1; B=MB(); wh=mat('few',(.78,.78,.78),.4,emit=(1,.9,.8),es=.14); g_=led('feg',(1,.70,.38),3.4); B.box((0,0,2.2),(70,12,4.4),mat('feb',(.05,.16,.30),.4)); B.box((-3,0,6.2),(58,11,3.6),wh); B.box((-4,0,9.6),(46,9.6,3.2),wh); B.box((14,0,12.4),(12,8,2.6),wh); [B.box((-3,u*5.6,6.4),(52,.2,1.5),g_) for u in(-1,1)]; [B.box((-4,u*4.9,9.8),(42,.2,1.4),g_) for u in(-1,1)]; B.done('fune',parent=SHIP)
people([('Female_Adult_14',(3.2,7.2,.03),math.pi/2,-5),('Male_Adult_17',(3.85,7.3,.03),math.pi/2+.1,-26)])
hero_ride((-1.4,.4,.03),math.pi/2,crank=1.2)
cam=(-.3,-6.4,1.55); camera(cam,(1.2,70,15.5),23); area((1.,-4.2,3.6),(-1.4,.4,1.1),2,72,(1,.80,.68)); lib.CAMS[-1]['o'].data.clip_end=60000
save('ko_akashi',A1,A2)
