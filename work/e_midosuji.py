from common import *
s=reset(); world(top=(.008,.018,.085),hor=(.10,.07,.17)); haze(700,(.10,.07,.17))
M=OSM('midosuji',34.6782,135.50044,180) # 南を+Yにする
F=[facade('f1',lit=.7,shop=1.3,power=1.9),facade('f2',lit=.7,power=1.9,cell=(3.2,3.8),glassy=.6,pal=[(.12,.13,.15),(.3,.3,.3),(.2,.21,.23),(.45,.44,.42)],shop=1.3),facade('f3',lit=.6,cell=(1.7,3.8),win=(.15,.22,.86),pal=[(.4,.37,.32),(.5,.46,.4)],shop=1.5)]; RF=mat('roof',(.12,.12,.125),.8)
P=list(M.polys('building')); buildings(P,F,RF,skip=lambda t,p,i:any(abs(x)<21 for x,y in p),hfun=lambda t,p,i:height(t,p,i,lambda a:random.choice([31,31,38,45]) if a>300 else random.choice([20,28,31])))
asp=ptex('asp','clean_asphalt',3.2,wet=1,puddle=.45,tint=(.75,.78,.82)); pav=ptex('pav','rectangular_paving',2.4,wet=1,puddle=.30,tint=(.85,.82,.8))
poly_flat('gnd',[(-900,-300),(900,-300),(900,1500),(-900,1500)],-.02,pav); poly_flat('road',[(-8.2,-300),(8.2,-300),(8.2,1500),(-8.2,1500)],0,asp)
for sx in(-1,1):
    poly_flat('side',[(sx*11.4,-300),(sx*15.6,-300),(sx*15.6,1500),(sx*11.4,1500)],0,asp) if sx>0 else poly_flat('side',[(-15.6,-300),(-11.4,-300),(-11.4,1500),(-15.6,1500)],0,asp)
    x0,x1=sorted((sx*8.3,sx*11.3)); poly_flat('isl',[(x0,-300),(x1,-300),(x1,1500),(x0,1500)],0,mat('kerb',(.35,.35,.34),.6),.16)
    x0,x1=sorted((sx*15.7,sx*60)); poly_flat('wk',[(x0,-300),(x1,-300),(x1,1500),(x0,1500)],.0,pav,.14)
wl=mat('line',(.62,.63,.62),.5); L=[(x,y*10.,.15,6,0) for x in(-4.1,0,4.1) for y in range(-20,90)]+[(sx*7.8,300,.15,1200,0) for sx in(-1,1)]; rects('l',L,.006,wl)
B_=led('mb',(.02,.07,1),6.5); C_=led('mc',(.26,.03,1),6.5); W_=led('mw',(.12,.22,1),7); K_=led('mk',(1,.03,.30),6.5)
cols=[]
for k in range(5):
    o=tree((0,0,0),12.5,60+k,leds=[B_,B_,C_,W_] if k<3 else [C_,K_,W_],ledn=26000,leds_r=.017,spread=.56,depth=5,trunk=.2,trunkled=0); cols.append(collect(o,f'g{k}'))
R=random.Random(5)
for i in range(-1,42):
    for sx in(-1,1):
        inst(cols[R.randrange(3)],(sx*9.8,i*8.5+R.uniform(-.4,.4),.16),R.uniform(0,6),R.uniform(.92,1.08))
        if i<20: inst(cols[3+R.randrange(2)],(sx*17.0,i*8.5+4+R.uniform(-.4,.4),.14),R.uniform(0,6),R.uniform(.8,.95))
        if i<22: 
            a=area((sx*9.8,i*8.5,8.5),(sx*9.0,i*8.5,0),5,420,(.34,.36,1)); 
wall('dept',(20.6,-20),(20.6,260),9.6,23,1.35,u0=.1); wall('dept',(-20.6,260),(-20.6,-20),9.6,23,1.35,u0=.4)
for i in range(12):
    for sx in(-1,1): area((sx*19.6,i*12+2,5),(sx*15,i*12+2,0),4,260,(1,.66,.36))
for i in range(9):
    for sx in(-1,1): lamp((sx*11.0,4+i*22,.16),6.2,1.0,0 if sx>0 else math.pi,240,(1,.72,.42))
for x,y,c,k in((-2,16,(.02,.02,.022),'taxi'),(2.1,27,(.5,.51,.52),'sedan'),(-2.1,44,(.35,.02,.02),'sedan'),(2,58,(.02,.02,.022),'taxi'),(6,40,(.02,.03,.07),'van'),(-6,74,(.5,.51,.52),'van')): car((x,y,0),math.pi/2,c,k)
for i,(x,y,t) in enumerate(((-17.5,20,'御堂筋'),(18.2,34,'時計'),(-18,52,'珈琲'),(18.3,66,'洋品'))): sign((x*1.17,y,6.5),1.1,4.2,t,[(.02,.10,.4),(.5,.02,.03),(.25,.12,.02),(.02,.25,.16)][i],e=1.6)
people([('Female_Adult_05',(-17.6,9,.14),1.57,5),('Male_Adult_02',(-18.4,9.4,.14),1.57,16),('Business_Female_02',(18.8,15,.14),-1.57,8),('Business_Male_03',(-18,22,.14),-1.57,8)])
hero_ride((-6.4,4.2,.0),math.pi/2,crank=2.4,tilt=.02) # 進行方向（南）の左側＝東側…OSMを180度回したので -X 側が東
cam=(-5.5,-1.6,1.9); camera(cam,(-1.9,40,7.2),26); area((-3.5,.5,4.4),(-6.4,4.2,1.1),2.2,110,(.72,.76,1))
save('e_midosuji',A1,A2)
