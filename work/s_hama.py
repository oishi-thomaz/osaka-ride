from su import *
s=reset(); sky_h(.95); haze(420,(.105,.058,.080)); palN(); soko()
pv=ptex('pv','stone_pavers',1.9,wet=1,puddle=.40,tint=(.80,.74,.68)); sd=ptex('suna','concrete_pavement',3.,wet=1,puddle=.30,tint=(.80,.70,.58)); poly_flat('mae',[(-60,-40),(60,-40),(60,8),(-60,8)],0,ptex('asp','clean_asphalt',3,wet=1,puddle=.42,tint=(.72,.70,.72))); poly_flat('niwa',[(-60,8),(60,8),(60,80),(-60,80)],0,sd); poly_flat('michi',[(-1.5,2),(1.5,2),(1.5,34),(-1.5,34)],.012,pv)
YK=woodmat('yakisugi',(.012,.010,.009),(.050,.040,.034),.6,(9,9,.8)); WPh=mat('sikkui',(.74,.71,.65),.75); BY=8.0
# 長屋門：黒い腰板と白壁、大きな開口、瓦屋根
B=MB(place(0,BY,0)); W=15.; D=4.4
for u in(-1,1):
    x0,x1=sorted((u*2.1,u*W)); c=(x0+x1)/2; w=x1-x0; B.box((c,D/2,2.0),(w,D,4.0),WPh); B.box((c,-.03,.95),(w,.06,1.9),YK); [B.box((x0+i*.24,-.07,.95),(.03,.05,1.9),WD) for i in range(int(w/.24)+1)]; B.box((c,-.07,1.95),(w,.10,.10),WD); B.box((c,-.05,.10),(w,.2,.2),ST)
    for i in range(3): # 虫籠窓・格子窓
        x=u*(4.4+i*4.0); B.box((x,-.03,2.85),(1.9,.05,.85),GLOWW); [B.box((x-.9+j*.15,-.07,2.85),(.055,.06,.9),WD) for j in range(13)]; [B.box((x,-.08,2.85+q*.47),(2.05,.08,.08),WD) for q in(-1,1)]
    B.box((u*2.0,.0,1.9),(.34,.34,3.8),WL); B.box((u*2.0,D,1.9),(.34,.34,3.8),WL); B.box((u*1.95,D*.5,1.55),(.10,2.0,3.1),woodmat('tobira_h',(.12,.065,.03),(.30,.18,.09),.6)); [B.box((u*1.88,D*.5-.9+j*.45,1.55),(.05,.05,3.1),WD) for j in range(5)]; [B.box((u*1.88,D*.5,z),(.06,2.0,.10),BK) for z in(.5,1.6,2.7)]
B.box((0,0,3.45),(4.6,.40,.42),WL); B.box((0,D,3.45),(4.6,.4,.42),WL); B.box((0,D/2,3.72),(4.2,D,.10),WD); [B.box((-1.8+i*.45,D/2,3.60),(.10,D,.14),WL) for i in range(9)]; B.box((0,-.02,3.85),(4.2,.10,.35),WPh)
B.T=place(0,BY+D/2,0); irimoya(B,W+1.1,D/2+1.2,3.95,W-.2,D/2+.55,4.6,6.6,.12,False,.30,WPh,WD,None,.5,.10,.5); B.done('nagayamon')
sg=mat('kanbanh',(.20,.12,.06),.6); box('kan',(2.95,BY-.16,2.1),(.42,.07,1.9),sg,None,.01); text('浜屋敷',.40,(2.95,BY-.21,2.1),mat('sumih',(.90,.82,.66),.6,emit=(1,.8,.5),es=.5),depth=.004,vertical=True,font=SERIF)
for u in(-1,1): lantern((u*1.55,BY-.35,2.75),1.5,'浜' if u<0 else '吹',red=False,e=3.0,light=60)
# 中庭：主屋と桜
B=MB(place(-2.5,34,0)); B.box((0,3,2.2),(17,7,3.6),WPh); B.box((0,-.6,.35),(17.4,1.4,.12),WL); 
for i in range(9): x=-8.4+i*2.1; B.box((x,-1.2,1.75),(.16,.16,3.1),WL); B.box((x+1.05,-.52,1.55),(1.95,.05,2.2),mat('shojiH',(.8,.74,.62),.8,emit=(1,.66,.34),es=1.5)) if i<8 else None; [B.box((x+.2+j*.42,-.56,1.55),(.035,.04,2.2),WD) for j in range(5)] if i<8 else None
[B.box((0,-.56,z),(17,.05,.05),WD) for z in(.5,1.1,1.65,2.2,2.65)]; B.box((0,-1.2,3.2),(17.2,.18,.24),WL); B.T=place(-2.5,37,0); irimoya(B,10.4,5.4,3.6,6.6,2.5,5.8,8.6,.25,False,.30,WPh,WD,None,.7,.25,.55); B.done('omoya')
sakuras([(3.4,17.5,0,9.2),(-6.5,20,0,8.5),(9.5,25,0,9.5),(-12,29,0,9)],20000,.058,4); [spot((x+dx,y-2.4,.2),(x,y,6.4),1500,(1,.80,.82),1.9) for x,y,dx in((3.4,17.5,-1.4),(-6.5,20,2),(9.5,25,-3),(3.4,17.5,2.4))]
sakuras([(-5.6,4.7,0,6.2),(6.0,5.0,0,6.6)],17000,.058,4); [spot((u*4.4,1.4,.2),(u*5.8,4.8,4.6),900,(1,.80,.80),1.8) for u in(-1,1)]
bamb=B=MB(); 
for u in(-1,1): # 竹垣
    for i in range(34): B.pole((u*(2.7+i*.36),6.6,0),(u*(2.7+i*.36),6.6,.95),.022,BM_,None,7)
    [B.beam((u*2.6,6.55,z),(u*14.6,6.55,z),.04,.05,BM_) for z in(.25,.55,.85)]
B.done('takegaki'); andon([(u*1.75,y,0) for u in(-1,1) for y in(2.4,4.6,13.5,16,18.5,21,23.5,26,28.5,31)],.42,.21,4.6,24)
area((0,BY+2.2,3.5),(0,BY+2.2,0),2.4,190,(1,.70,.38)); [area((x,BY-1.2,3.6),(x,BY,1.5),1.5,60,(1,.72,.42)) for x in(-10,-5.5,5.5,10)]
F=[facade('m1',lit=.6,power=1.6,shop=.4,warm=(1,.66,.34))]; bl=[]; R=random.Random(8)
for i in range(30): x=R.uniform(-90,90); y=R.uniform(56,130); w,d,h=R.uniform(8,15),R.uniform(8,14),R.choice([7,8,10,24,32] if i%3==0 else [7,8,10]); bl.append(({'height':str(h)},[(x,y),(x+w,y),(x+w,y+d),(x,y+d)],i*37+3))
buildings(bl,F,mat('roof',(.12,.12,.125),.8)); petals_ground(-9,9,-5,7.6,0,6500,3); petals_ground(-8,10,12,32,.013,8000,4)
people([('Female_Adult_14',(.75,14.5,.01),-1.57,5),('Female_Adult_12',(.15,14.9,.01),-1.57,20),('Male_Adult_17',(-.7,24,.01),1.57,14)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.12,-.1,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:0,z=lambda y:0,y0=-.1)
cam=(.5,-5.6,1.45); camera(cam,(.1,12,4.0),23); area((1.3,-3.7,3.1),(-.12,-.1,1.2),1.2,40,(1,.84,.70))
save('s_hama',A1,A2)
