from su import *
s=reset(); sky_h(.95); haze(330,(.105,.058,.080)); palN(); soko()
asp=ptex('asp','clean_asphalt',3.0,wet=1,puddle=.44,tint=(.74,.72,.76)); poly_flat('rd',[(-3.4,-40),(3.4,-40),(3.4,140),(-3.4,140)],0,asp); w=mat('line',(.62,.63,.62),.5); rects('ln',[(u*2.6,50,.13,180,0) for u in(-1,1)],.007,w)
F=[facade('n1',lit=.7,power=1.7,shop=.5,warm=(1,.66,.34)),facade('n2',lit=.62,power=1.6,cell=(3.0,3.3),shop=.5,pal=[(.42,.38,.33),(.30,.16,.11),(.46,.43,.38),(.24,.23,.23)])]; cityrow(-26,96,3.75,17,(7,9,10,13,16),F=F,names=['からあげ','居酒屋','古本','珈琲','カラオケ','定食','ラーメン','お好み焼','たこ焼','餃子','学生服','カレー'],dep=10)
def mise(u,y0,y1,names,seed):
    R=random.Random(seed); y=y0; k=0
    while y<y1:
        w=R.uniform(4.2,6.0); a=-math.pi/2 if u>0 else math.pi/2; B=MB(place(u*3.72,y+w if u>0 else y,0,a)); c=R.choice([(.52,.03,.02),(.58,.30,.03),(.03,.15,.09),(.05,.07,.24),(.42,.10,.02),(.10,.08,.07)]); bd=mat(f'kb{c}',c,.45,emit=c,es=1.0); gl=led('kgl',(1,.70,.40),1.7); gl2=led('kgl2',(1,.80,.56),1.2); wd=woodmat('kwd',(.10,.05,.025),(.28,.16,.08),.6)
        B.box((w/2,.12,1.4),(w,.05,2.8),gl2); dx=R.choice([.15,.62])*w
        for i in range(int(w/.42)): B.box((.2+i*.42,.07,R.uniform(.7,1.6)),(.34,.05,R.uniform(.3,1.0)),R.choice([gl,wd,bd,wd,BK,GLOWW]))
        for x in(.05,w-.05,dx,dx+1.1): B.box((x,-.02,1.4),(.10,.16,2.8),wd)
        B.box((w/2,-.02,.3),(w,.14,.6),wd); B.box((w/2,-.02,2.72),(w,.16,.18),wd); n=4
        nc=mat(f'nr{c}',c,.85,emit=c,es=.35); [B.box((dx+1.1*(i+.5)/n,-.13,2.18),(1.1/n-.02,.012,.55),nc) for i in range(n)]
        if R.random()<.6: B.add([(0,-1.05,2.72),(w,-1.05,2.72),(w,-.05,3.12),(0,-.05,3.12)],[(0,1,2,3),(3,2,1,0)],nc); B.box((w/2,-1.05,2.6),(w,.02,.24),nc)
        B.box((w/2,-.24,3.62),(w*.94,.22,.80),bd); B.done('mise'); nm=names[k%len(names)]; text(nm,min(.58,w*.78/len(nm)),(u*(3.72-.36),y+w/2,3.62),led('kmt',(1,.96,.88),5),(math.pi/2,0,a),.015,font=SERIF if k%2 else FONT)
        x=dx+1.6 if dx<w/2 else dx-.6; B=MB(place(u*3.72,y+w if u>0 else y,0,a)); B.box((x,-.55,.55),(.5,.42,1.0),bd,.0,.10); B.box((x,-.78,.58),(.40,.02,.80),mat('kbw',(.85,.80,.68),.5,emit=(1,.86,.6),es=.8)); [B.box((x,-.80,.32+q*.13),(.30,.01,.03),BK) for q in range(5)]; B.done()
        if R.random()<.6: [lantern((u*(3.72-.62),y+.6+q*.62,2.42),.9,t,red=True,e=2.6,light=16 if q==0 else 0) for q,t in enumerate('大衆酒場'[:3] if k%2 else 'やき鳥')]
        area((u*2.9,y+w/2,2.7),(u*1.6,y+w/2,0),2.0,58,(1,.70,.42)); y+=w+.05; k+=1
mise(-1,-9,58,['学生食堂','からあげ屋','喫茶 青空','ラーメン','カラオケ館','居酒屋 千里'],3); mise(1,-9,58,['お好み焼き','古本','たこ焼き','定食 山手','餃子','文具'],8)
# 街灯の旗と電柱・電線、入学祝いの飾り
B=MB(); po=mat('dench',(.17,.16,.15),.8); fl=[mat(f'fl{i}',c,.8,emit=c,es=.4) for i,c in enumerate(((.03,.10,.46),(.75,.22,.36),(.80,.76,.70)))]
for i in range(9):
    y=-3+i*7.5; u=-1 if i%2 else 1; B.pole((u*3.0,y,0),(u*3.0,y,5.0),.05,po,None,8); B.box((u*2.55,y,4.1),(.62,.02,1.3),fl[i%3]); B.box((u*2.5,y,4.8),(.9,.03,.03),po); B.pole((u*2.5,y,5.05),(u*2.5,y,5.30),.17,led('gait',(1,.86,.66),6),None,10); q=point((u*2.4,y,4.9),130,(1,.80,.56),.15); q.visible_glossy=False; text('入学おめでとう' if i%3 else 'ようこそ',.15,(u*2.55,y-.02,4.1),led('flt',(1,1,1),1.6) if i%3<2 else mat('fld',(.05,.05,.1),.6),depth=.002,vertical=True)
for y in(-6,14,34,54): B.pole((3.35,y,0),(3.35,y,9.5),.15,po,.11,12); B.box((3.35,y,8.9),(1.6,.1,.1),po); B.pole((3.35,y-.35,7.4),(3.35,y-.35,8.3),.25,po)
for x in(-.7,-.25,.25,.7): B.pipe([(3.35+x,y,8.95-.5*math.sin(math.pi*((y+6)%20)/20)) for y in range(-26,56,2)],.012,BK,4)
for k in range(7): B.pipe([(-3.6+7.2*t/8,6+k*8,6.2-.5*4*(t/8)*(1-t/8)) for t in range(9)],.01,BK,4)
B.done('den'); PF=[]; R=random.Random(5)
bulbs('kazari',[(-3.6+7.2*t/16,6+k*8,6.16-.5*4*(t/16)*(1-t/16),[0,4,4,1][t%4]) for k in range(7) for t in range(17)],bmats(1.8),.06)
for i in range(4): inst_=bike.build(f'tm{i}') if False else None
sakuras([(0,104,0,11),(-7,108,0,12),(7,107,0,11),(3,114,0,13)],14000,.09,3); [spot((x,97,.3),(x,104,7),2600,(1,.70,.78),1.9) for x in(-6,0,6)]
P=[('Female_Adult_14',(.95,6.2,0),-1.57,5),('Female_Adult_12',(1.55,6.5,0),-1.57,20),('Male_Adult_17',(-1.5,9.5,0),1.57,14),('Male_Adult_02',(-2.0,10.0,0),1.57,3),('Female_Adult_05',(-1.3,13,0),-1.57,18),('Male_Adult_05',(1.1,15,0),1.57,12),('Female_Adult_15',(1.8,15.4,0),1.57,24),('Business_Male_03',(-.4,20,0),-1.57,9),('Business_Female_01',(.8,25,0),-1.57,2),('Male_Adult_17',(-1.6,29,0),1.57,20),('Female_Adult_12',(-.9,29.4,0),1.57,6)]; people(P)
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.4,.6,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:-.28,z=lambda y:0,y0=.6)
cam=(.35,-4.3,1.45); camera(cam,(0,13,3.7),23); area((1.1,-2.9,3.1),(-.4,.6,1.2),1.2,36,(1,.84,.70))
save('s_kandai',A1,A2)
