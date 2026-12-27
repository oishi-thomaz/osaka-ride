from common import *
s=reset(); world(top=(.010,.020,.095),hor=(.14,.085,.20)); haze(900,(.12,.08,.17))
M=OSM('tsutenkaku',34.65250,135.50632,16.7); P=list(M.polys('building')) # 通天閣が原点、南の通り（通天閣南本通）を +Y に向ける
F=[facade('f1',lit=.6,power=1.7,shop=1.2),facade('f2',cell=(3.0,3.4),glassy=.4,lit=.6,power=1.7,shop=1.2,pal=[(.42,.41,.4),(.3,.3,.3),(.24,.24,.25),(.52,.5,.47)])]; RF=mat('roof',(.12,.12,.125),.8)
X0=-2.5; HW=4.4
hf=lambda t,p,i:height(t,p,i,lambda a:random.choice([8,9,11,14]) if a<200 else random.choice([14,20,26]))
buildings(P,F,RF,skip=lambda t,p,i:any(math.hypot(x,y)<17 for x,y in p) or any(X0-HW-1.2<x<X0+HW+1.2 and -175<y<-20 for x,y in p),hfun=hf)
random.seed(6); fl=[]
for sd in(-1,1):
    y=-160
    while y<-50:
        w=random.uniform(5,9); x=X0+sd*(HW+.12); xs=sorted((x,x+sd*9)); fl.append(({'height':str(random.uniform(7.3,9.6))},[(xs[0],y),(xs[1],y),(xs[1],y+w),(xs[0],y+w)],int(y*7+sd*3+2000))); y+=w
buildings(fl,[mat('sid',(.10,.085,.075),.8),mat('sid2',(.14,.12,.10),.8),mat('sid3',(.07,.075,.085),.8)],RF)
exec(open('tsu.py').read())
pv=ptex('pv','rectangular_paving',2.4,wet=1,puddle=.46,tint=(.95,.85,.78)); poly_flat('gnd',[(-900,-900),(900,-900),(900,900),(-900,900)],0,pv)
wall('sin',(X0+HW,-160),(X0+HW,-51),7.0,17.8,1.25,u0=.35); wall('sin',(X0-HW,-51),(X0-HW,-160),7.0,17.8,1.25,u0=.1)
# 突き出し看板と吊り看板
R=random.Random(4); B=[]
for i,(y,sd,n,w,z) in enumerate(((-109.5,1,'s1',4.6,7.0),(-107.5,-1,'s3',4.6,7.4),(-101,1,'s4',4.4,8.6),(-98,-1,'s6',4.8,7.0),(-92,1,'s2',5.0,6.8),(-88.5,-1,'s5',4.6,8.8),(-82,1,'s6',5,7.6),(-78,-1,'s1',5.2,7.4),(-71,1,'s3',5.2,8),(-67,-1,'s2',5.2,7.6),(-59,1,'s5',5,7.6),(-56,-1,'s4',5.2,8))):
    panel(n,(X0+sd*(HW+.4),y,z),w,-sd*.42 ,1.05,d=.45); h=w*.8
for i in range(12):
    sd=1 if i%2 else -1; blade(f'v{(i*3+1)%8}',X0+sd*(HW-.75),-111.5+i*4.7,4.9+(i%3)*.4,.62,1.1 if (i*3+1)%8 not in(2,3,6,7) else 1.6).__class__
# 通りをまたぐ提灯と電球
CL=[]
for i in range(13):
    y=-113+i*4.8; a,b=(X0-HW,y,6.0),(X0+HW,y,6.0)
    if i%2==0:
        for k in range(9): t=(k+.5)/9; CL.append((a[0]+(b[0]-a[0])*t,y,6.0-1.0*4*t*(1-t)*.6))
    B+=swag((a[0],y,6.35),(b[0],y,6.35),.62,.22,[4,0,4,0,4])
chochin(CL,.19); bulbs('st',B,bmats(1.3),.042)
lm=mat('lanepole',(.05,.05,.055),.5,.5)
for y in range(-116,-52,9): area((X0,y,6.6),(X0,y,0),4.5,120,(1,.62,.36))
for y in(-116,-104,-92,-80): 
    for sd in(-1,1): area((X0+sd*(HW-.3),y,2.7),(X0,y+1,0),2.2,90,(1,.70,.46))
people([('Female_Adult_05',(X0+2.7,-111.4,0),1.57,5),('Male_Adult_02',(X0+3.4,-111.9,0),1.57,15),('Female_Adult_14',(X0-3.0,-108,0),-1.57,8),('Male_Adult_17',(X0-2.4,-107.6,0),-1.57,20),('Business_Male_01',(X0+1.6,-103,0),-1.57,12),('Male_Adult_05',(X0+3.0,-101,0),1.4,-15),('Female_Adult_12',(X0+3.5,-100.4,0),3.6,-30),('Female_Adult_15',(X0-2.6,-98,0),1.57,3),('Male_Adult_07',(X0-3.2,-97.6,0),1.57,24),('Business_Female_01',(X0+.9,-92,0),-1.57,10),('Business_Male_03',(X0-1.0,-88,0),1.57,18),('Female_Adult_05',(X0+2.2,-84,0),1.57,9),('Male_Adult_02',(X0-2.2,-81,0),-1.57,22)])
hero_ride((X0-.75,-116.2,0),math.pi/2,crank=1.1,tilt=.02)
cam=(X0+.25,-122.0,1.55); camera(cam,(X0+.75,-60,20.5),25); area((X0+1.5,-120.6,3.8),(X0-.75,-116.2,1.1),1.8,75,(1,.86,.72))
save('l_shinsekai',A1,A2)
