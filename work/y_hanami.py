from wa import *
s=reset(); sky_dusk(); haze(700,(.15,.085,.13)); pal(); soko()
pv=ptex('pv','rectangular_paving',2.6,wet=1,puddle=.42,tint=(.84,.79,.74)); poly_flat('fg',[(-300,120),(300,120),(300,900),(-300,900)],-.02,WD); poly_flat('rd',[(-3.6,-40),(3.6,-40),(3.6,160),(-3.6,160)],0,pv); gt=ptex('gt','stone_pavers',1.5,wet=1,puddle=.2,tint=(.55,.53,.5))
for u in(-1,1): poly_flat('gt',[(u*3.6,-40),(u*4.6,-40),(u*4.6,160),(u*3.6,160)],.012,gt)
row(-14,90,-4.35,-1,13,5.2,8.2,styles=['sudare','lat','sudare','mushiko'],signs=['祇園','お茶','京料理','花','おばんざい']); row(-14,90,4.35,1,29,5.2,8.2,styles=['sudare','mushiko','sudare','lat'],signs=['祇園','酒','懐石','舞','鍵'])
row(-29,-14.2,-4.35,-1,71,5.2,7,signs=['祇園','酒']); row(-29,-14.2,4.35,1,73,5.2,7,signs=['舞','花'])
# 赤い柱の大きな提灯灯籠（通りの両脇）
rd=mat('akabo',(.42,.03,.012),.4,coat=.3); gl=led('kakuan',(1,.78,.52),3.0)
for i,(u,y) in enumerate(((1,2.5),(-1,7.5),(1,15),(-1,22),(1,30),(-1,38),(1,47),(-1,56))):
    B=MB(place(u*3.35,y,0)); B.pole((0,0,0),(0,0,2.45),.055,rd); B.pole((0,0,2.45),(0,0,3.30),.21,gl,.34,6); B.pole((0,0,3.30),(0,0,3.36),.38,rd,.38,6); B.pole((0,0,3.36),(0,0,3.56),.30,rd,.06,6); B.pole((0,0,2.40),(0,0,2.46),.24,rd,.24,6)
    for k in range(6): a_=k*1.0472; B.beam((.21*math.cos(a_),.21*math.sin(a_),2.45),(.34*math.cos(a_),.34*math.sin(a_),3.30),.022,.022,rd)
    B.done('kk'); text('祇園',.27,(u*3.35,y-.262,2.90),rd,(math.pi/2-.15,0,0),.003,vertical=True,font=SERIF); q=point((u*2.9,y-.2,2.7),130,(1,.68,.38),.25); q.visible_glossy=False
andon([(u*3.5,y,0) for u in(-1,1) for y in range(-7,70,5)],.38,.19,light=9)
L=[(u*3.7,y,4.3) for u in(-1,1) for y in[-4+i*3.4 for i in range(20)]]
for i,p in enumerate(L): lantern(p,.8,None,red=True,e=2.6,light=0)
for y in range(-8,70,9): area((0,y,6.5),(0,y,0),3.5,46,(1,.62,.34))
for u,y,h,c in((-1,33,7,0),(1,52,8,1),(-1,72,8,0)): maple((u*5.6,y,2),h,y,c,9000,.12,light=(-u*2.4,-2,500))
mountain([(x,1000+50*math.sin(x*.01),95+50*math.sin(x*.005+2)+16*math.sin(x*.02)) for x in range(-900,901,60)],forest('mt',(.03,.03,.035),(.11,.055,.035),.05,8),back=260)
leaves_ground(-3.4,3.4,-9,2,.0,170,2)
people([('Female_Adult_12',(1.5,6.5,0),-1.57,5),('Female_Adult_14',(2.1,6.8,0),-1.57,20),('Business_Male_01',(-2.0,11,0),1.57,14),('Female_Adult_05',(-2.7,11.3,0),1.57,3),('Male_Adult_17',(1.8,18,0),1.57,18),('Female_Adult_15',(2.5,18.4,0),1.57,6),('Male_Adult_02',(-1.6,25,0),-1.57,12),('Business_Female_01',(.6,31,0),-1.57,24),('Male_Adult_07',(-2.4,37,0),1.57,9)])
hero_ride((-.7,-2.0,0),math.pi/2,crank=1.1,tilt=.02)
cam=(.35,-7.8,1.5); camera(cam,(.25,30,6.2),24); area((1.9,-6.3,3.6),(-.7,-2,1.1),1.8,70,(1,.86,.72))
save('y_hanami',A1,A2)
