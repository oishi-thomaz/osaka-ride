from hi import *
s=reset(); world(top=(.008,.026,.110),hor=(.40,.145,.085),low=(.08,.05,.07)); haze(15000,(.17,.075,.065),1.6); palN()
T=Terra(34.36728,132.49061,318); H0=T.alt(0,0)+9; land(T,9800,48,cy=3800,zoff=-H0,hole=60); town(T,64000,near=420,zoff=-H0,pt=1.8,power=1.6,lit=.62,rmax=10500)
# 展望台：木のデッキと手すり、夏の葉
wd=woodmat('deckH',(.10,.055,.028),(.26,.155,.080),.5,(3,.5,3)); st=mat('tesuri',(.62,.66,.72),.25,.8); B=MB(); [B.box((-7+i*.165,-4.2,-.03),(.155,11.5,.07),wd) for i in range(86)]; B.box((0,1.45,-.25),(14.4,.2,.5),WD)
for z,r in((1.14,.045),(.18,.02)): B.pipe([(-7,1.35,z),(7,1.35,z)],r,st,8); [B.pipe([(u*7,1.35,z),(u*7,-9,z)],r,st,8) for u in(-1,1)]
[B.pole((-7+i*.14,1.35,.18),(-7+i*.14,1.35,1.14),.009,st,None,6) for i in range(101)]; [B.pole((-7+i*1.4,1.35,0),(-7+i*1.4,1.35,1.16),.032,st,None,8) for i in range(11)]; B.box((0,1.28,.05),(14,.05,.05),led('ashi',(1,.66,.32),4))
B.box((3.0,-.4,.45),(1.9,.5,.08),wd); [B.box((3.0+u*.75,-.4,.2),(.1,.42,.42),BK) for u in(-1,1)]; B.done('deck')
for u in(-1,1): lamp((u*4.6,-2.2,0),3.0,0,0,70,style='ball')
[leafy('kiO',p,r,h,n,(.030,.060,.020),i,.085) for i,(p,r,h,n) in enumerate((((-7.6,2.8,-3.6),2.6,7.0,11000),((7.8,3.0,-3.8),2.7,7.0,11000),((-12,5,-7),3,8,5000),((12,5,-7),3,8,5000)))]; [spot((u*6.4,.9,.1),(u*7.6,2.9,2.8),240,(1,.74,.40),1.7) for u in(-1,1)]; rs=[((-3+R_*1.,2.6,-.9),.5) for R_ in range(7)]; [leafy('yabu',(-8+i*1.5,3.0,-2.5),1.1,2.0,1600,(.020,.040,.014),i+20,.10,trunk=False) for i in range(12)]
people([('Female_Adult_14',(2.1,.75,0),math.pi/2,-5),('Male_Adult_17',(2.75,.72,0),math.pi/2+.1,-26)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.9,-.6,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:0,z=lambda y:0,y0=-.6,dx=-.9)
cam=(.35,-7.6,3.6); camera(cam,(0,60,-7.2),33); area((1.4,-3.6,3.6),(-.9,-.6,1.2),1.5,55,(1,.84,.66))
save('h_ogon',A1,A2)
