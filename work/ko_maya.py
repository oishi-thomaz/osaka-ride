from ko import *
s=reset(); world(top=(.006,.022,.100),hor=(.32,.115,.115),low=(.07,.05,.08)); haze(17000,(.12,.058,.072),1.6); palN()
T=Terra(34.73245,135.2044,190); H0=T.alt(0,0)+6; land(T,12500,62,cy=6200,zoff=-H0,hole=60); town(T,74000,near=420,zoff=-H0,pt=1.8,power=1.6,lit=.62,rmax=12500)
# 展望台：木のデッキと手すり、夏の葉
wd=woodmat('deckH',(.10,.055,.028),(.26,.155,.080),.5,(3,.5,3)); st=mat('tesuri',(.62,.66,.72),.25,.8); B=MB(); [B.box((-7+i*.165,-4.2,-.03),(.155,11.5,.07),wd) for i in range(86)]; B.box((0,1.45,-.25),(14.4,.2,.5),WD)
for z,r in((1.14,.045),(.18,.02)): B.pipe([(-7,1.35,z),(7,1.35,z)],r,st,8); [B.pipe([(u*7,1.35,z),(u*7,-9,z)],r,st,8) for u in(-1,1)]
[B.pole((-7+i*.14,1.35,.18),(-7+i*.14,1.35,1.14),.009,st,None,6) for i in range(101)]; [B.pole((-7+i*1.4,1.35,0),(-7+i*1.4,1.35,1.16),.032,st,None,8) for i in range(11)]; B.box((0,1.28,.05),(14,.05,.05),led('ashi',(1,.66,.32),4))
B.box((3.0,-.4,.45),(1.9,.5,.08),wd); [B.box((3.0+u*.75,-.4,.2),(.1,.42,.42),BK) for u in(-1,1)]; B.done('deck')
for u in(-1,1): lamp((u*4.6,-2.2,0),3.0,0,0,70,style='ball')
lighttree([(-7.4,3.0,-3.4,.95),(7.6,3.2,-3.5,1.0),(-10.5,5.5,-6,1.),(11,5.5,-6,1.)],8.,3400,r=.022)
# 床に埋めこんだ星の灯り
R=random.Random(6); B=MB(); [B.pole((x,y,.006),(x,y,.016),r_,led('hosi',(.55,.78,1),9) if k%3 else led('hosi2',(1,.80,.50),8),None,8) for k in range(190) for x,y,r_ in[(R.uniform(-6.6,6.6),R.uniform(-8.5,1.0),R.uniform(.010,.028))]]; B.done('hosi')
people([('Female_Adult_14',(2.1,.75,0),math.pi/2,-5),('Male_Adult_17',(2.75,.72,0),math.pi/2+.1,-26)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.9,-.6,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:0,z=lambda y:0,y0=-.6,dx=-.9)
cam=(.35,-7.6,3.6); camera(cam,(0,60,-10.5),32); area((1.4,-3.6,3.6),(-.9,-.6,1.2),1.5,55,(1,.84,.66))
bulbs('kishi',[(x,y,z,c) for x,y,z,c,p in coast(T,(0,0),800,11500,-H0)],bmats(1.8),7.); lib.CAMS[-1]['o'].data.clip_end=60000
save('ko_maya',A1,A2)
