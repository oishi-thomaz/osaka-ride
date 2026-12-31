from nw import *
from terra import *
s=reset(); sky_n(); haze(1500,HZN); palN(); soko()
asp=ptex('asp','clean_asphalt',3.2,wet=1,puddle=.40,tint=(.72,.74,.80)); pv=ptex('pv','stone_pavers',2.0,wet=1,puddle=.36,tint=(.84,.79,.74)); poly_flat('rd',[(-9.5,-60),(9.5,-60),(9.5,260),(-9.5,260)],0,asp); [poly_flat('hodo',[(u*9.5,-60),(u*16,-60),(u*16,260),(u*9.5,260)][::u],.0,pv,.15) for u in(-1,1)]; poly_flat('kido',[(-1.1,-60),(5.1,-60),(5.1,260),(-1.1,260)],.004,ptex('kido','rectangular_paving',1.6,wet=1,puddle=.4,tint=(.62,.58,.54)))
rails((.4,3.6),-60,260); w=mat('line',(.62,.63,.62),.5); rects('ln',[(-1.35,100,.14,320,0),(5.35,100,.14,320,0),(-9.1,100,.14,320,0),(9.1,100,.14,320,0)]+[(x,-50+i*9,.14,5,0) for i in range(34) for x in(-5.2,)],.007,w)
F=[facade('n1',lit=.7,power=1.7,shop=1.1,warm=(1,.68,.36)),facade('n2',lit=.66,power=1.7,cell=(3.2,3.6),glassy=.5,shop=1.1,pal=[(.36,.33,.30),(.22,.21,.22),(.46,.43,.38),(.30,.16,.11)])]; cityrow(-40,190,16,5,(14,18,22,27,33),F=F,names=['カステラ','ちゃんぽん','べっ甲','薬','角煮','珈琲','長崎雑貨','旅館','寿司','写真館','眼鏡','文具'])
B=MB(); R=random.Random(3); aw=[mat(f'aw{i}',c,.6,emit=c,es=.35) for i,c in enumerate(((.45,.03,.02),(.03,.16,.10),(.05,.08,.28),(.50,.30,.05)))]
for u in(-1,1):
    y=-20
    while y<120: q=R.uniform(4,8); B.add([(u*16.02,y,3.5),(u*14.6,y,2.9),(u*14.6,y+q,2.9),(u*16.02,y+q,3.5)],[(0,1,2,3),(3,2,1,0)],R.choice(aw)); y+=q+R.uniform(.2,2)
    for y in range(-20,140,6): area((u*15.4,y+2,2.9),(u*12,y+2,0),2.4,60,(1,.72,.42))
# 架線柱と電線、ランタン
for y in range(-24,180,17):
    for u in(-1,1): B.pole((u*9.9,y,.1),(u*9.9,y,7.4),.09,BK,.07,12)
    B.pipe([(-9.9+19.8*t/10,y,6.7-.35*4*(t/10)*(1-t/10)) for t in range(11)],.014,BK,5)
for x in(.4,3.6): B.pipe([(x,y,5.42) for y in range(-60,240,17)],.012,BK,5)
B.done('kasen'); [lamp((u*10.0,y,.15),7.2,1.7,0 if u<0 else math.pi,330) for y in range(-15,150,24) for u in(-1,1)]
RD=led('rred',(1,.05,.014),2.7); YL=led('ryel',(1,.47,.028),2.6); L=[]; [L.extend([(u*10.6,y+.5*i,4.3-.12*math.sin(i*1.57)**2,1) for i in range(12)]) for u in(-1,1) for y in range(-18,120,12)]; lamps(L[::2],RD,.21); lamps(L[1::2],YL,.21)
for i,y in enumerate(range(-14,130,16)): 
    for u in(-1,1): tree((u*11.6,y+5,.15),6.4,i*2+u,leds=[led('lw',(1,.55,.18),13)],ledm=1,ledn=1500,leds_r=.024,trunkled=1)
TR=[tram((3.6,5.2,.02),math.pi/2,(.86,.80,.62),(.035,.17,.10),'崇福寺','4',tail=True,riders=[('Female_Adult_12',2.6,.55,1.4,8),('Business_Male_01',-3.6,.45,-1.6,30),('Female_Adult_14',-1.9,.6,1.7,50),('Male_Adult_17',-.4,.35,.2,12),('Female_Adult_05',.9,.6,-1.5,70),('Business_Female_01',3.9,.4,2.6,20),('Male_Adult_05',-2.7,-.3,1.5,44)]),tram((.4,23,.02),-math.pi/2,(.84,.60,.26),(.03,.14,.09),'赤迫','3',riders=[('Male_Adult_05',4.7,0,0,8),('Female_Adult_15',2.4,.5,1.6,30),('Business_Male_03',.4,-.5,-1.5,50)]),tram((.4,72,.02),-math.pi/2,(.75,.78,.80),(.03,.10,.32),'石橋','5')]
car((-6.9,24,0),math.pi/2,(.02,.02,.022),'taxi'); car((-6.9,42,0),math.pi/2,(.45,.46,.47)); car((7.2,30,0),-math.pi/2,(.3,.02,.02)); car((7.2,58,0),-math.pi/2,(.015,.02,.05),'van')
T=Terra(32.7455,129.8775,62); land(T,5200,50,cy=2500,zoff=-3,sea=False,hole=300); town(T,16000,near=290,zoff=-3,pt=1.1,power=1.6,rmax=3400,skip=lambda x,y:y<230)
people([('Female_Adult_14',(-11.0,8,.15),-1.57,5),('Business_Male_01',(-12.4,16,.15),1.57,14),('Female_Adult_12',(11.2,12,.15),-1.57,20),('Male_Adult_17',(12.4,22,.15),1.57,18),('Business_Female_01',(-11.6,28,.15),-1.57,9)])
hero_ride((-2.0,.4,0),math.pi/2,crank=1.2)
cam=(-.75,-5.9,1.4); camera(cam,(.75,16,3.5),23); area((-.6,-3.4,3.8),(-2.0,.4,1.2),1.8,75,(1,.84,.66))
save('n_tram',A1,A2)
