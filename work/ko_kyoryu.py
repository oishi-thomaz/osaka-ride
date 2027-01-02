from ko import *
s=reset(); sky_k(.9); haze(700,HZK); palN(); soko()
asp=ptex('asp','clean_asphalt',3.2,wet=1,puddle=.44,tint=(.72,.73,.80)); pv=ptex('pv','stone_pavers',2.0,wet=1,puddle=.34,tint=(.86,.80,.74)); poly_flat('rd',[(-5.4,-60),(5.4,-60),(5.4,260),(-5.4,260)],0,asp); [poly_flat('hodo',[(u*5.4,-60),(u*10.2,-60),(u*10.2,260),(u*5.4,260)][::u],.0,pv,.14) for u in(-1,1)]; w=mat('line',(.62,.63,.62),.5); rects('ln',[(0,-50+i*8,.14,4.5,0) for i in range(38)]+[(u*4.9,100,.12,320,0) for u in(-1,1)]+[(-4.2+i*.95,24,.5,3.6,0) for i in range(10)],.006,w)
# 石造りの近代ビルが並ぶ通り
S1=hmat('ishA',(.44,.40,.33)); S2=hmat('ishB',(.54,.51,.45)); S3=hmat('ishC',(.34,.31,.27)); G1=led('kyg1',(1,.66,.32),1.6); G2=led('kyg2',(1,.74,.44),1.8); RG=brick('rengaK'); R=random.Random(8)
BL=[(S1,S2,18,22,5,6,1),(S3,S2,16,20,4,5,0),(RG,S2,17,18,4,5,0),(S2,S1,20,24,5,6,1),(S1,S3,16,21,5,5,0)]
for u in(-1,1):
    y=-22; k=0 if u<0 else 2
    while y<150:
        wl,st,ww,h,fl,bay,o=BL[k%5]; B=MB(place(u*10.3,y+ww if u>0 else y,.14,-math.pi/2 if u>0 else math.pi/2)); yofu(B,ww,h,fl,wl,st,G1 if k%2 else G2,bay,order=bool(o),d=14,seed=k); B.done('yofu')
        if y<80:
            for i in range(bay): x,yy=u*9.9,y+(i+.5)*ww/bay; B2=MB(place(x,yy,0,0)); [B2.add([(-u*(.0+1.3*j),q*1.25,3.9-.75*j) for j in(0,1) for q in(-1,1)],[(0,1,3,2) if u>0 else (2,3,1,0)],mat(f'tent{k%3}',[(.05,.14,.12),(.30,.03,.04),(.05,.07,.18)][k%3],.8,emit=[(.05,.14,.12),(.30,.03,.04),(.05,.07,.18)][k%3],es=.5))]; B2.done('tent')
            for v in(.25,.75): spot((u*9.0,y+ww*v,.4),(u*10.4,y+ww*v,h*.7),1100,(1,.72,.38),1.2); area((u*9.2,y+ww*v,3.2),(u*7.6,y+ww*v,0),3,70,(1,.70,.38))
        y+=ww+.5; k+=1
L=[(u*6.3,y,.14,1.02) for u in(-1,1) for y in[-3+i*7.5 for i in range(20)]]; lighttree(L,8.6,3600,r=.024)
for y in range(-2,110,15):
    for u in(-1,1): lamp((u*5.9,y+3.7,.14),4.4,0,0,300,style='ball')
for y in range(-6,110,10): area((0,y,8),(0,y,0),6,190,(1,.56,.22))
# つきあたりの白い双塔の建物（大通りの奥）
B=MB(place(-16,158,0)); yofu(B,32,30,6,S2,S2,G2,7,order=True,d=14)
for x in(7,25): B.box((x,5,37),(7,7,14),S2); B.box((x,1.4,37),(3,.2,7),G1); B.box((x,5,44.4),(8,8,.8),S2); B.pole((x,5,44.8),(x,5,50),3.2,mat('dou',(.16,.30,.26),.5),.5,8); B.pole((x,5,50),(x,5,53),.2,S2,.05,6)
B.done('sotou'); [spot((x,146,1),(x*.9,158,26),26000,(1,.84,.58),1.1) for x in(-12,0,12)]
car((2.7,26,0),math.pi/2,(.02,.02,.022),'taxi'); car((2.7,44,0),math.pi/2,(.30,.02,.02)); car((-2.7,32,0),-math.pi/2,(.45,.46,.47)); car((-2.7,58,0),-math.pi/2,(.02,.02,.022),'taxi'); car((-2.7,84,0),-math.pi/2,(.5,.5,.5))
people([('Female_Adult_14',(7.6,8,.14),-1.57,5),('Female_Adult_12',(8.3,8.3,.14),-1.57,20),('Business_Male_01',(-7.8,11,.14),1.57,14),('Male_Adult_17',(-8.4,19,.14),-1.57,18),('Business_Female_01',(7.7,22,.14),1.57,9),('Female_Adult_15',(-7.6,30,.14),-1.57,9)])
hero_ride((-1.5,.4,0),math.pi/2,crank=1.2)
cam=(-.3,-5.5,1.45); camera(cam,(.0,17,5.2),21); area((.6,-3.1,3.6),(-1.5,.4,1.2),1.7,62,(1,.82,.62))
save('ko_kyoryu',A1,A2)
