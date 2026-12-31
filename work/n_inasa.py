from terra import *
s=reset(); world(top=(.006,.018,.085),hor=(.15,.075,.115)); haze(17000,(.10,.065,.11),1.6); pal()
H0=333.; T=Terra(32.7534,129.8497,124); land(T,9600,48,cy=3600,zoff=-H0,hole=60); town(T,62000,near=330,zoff=-H0,pt=1.7,power=1.5,lit=.62); megami(T,-H0,1.6)
# 展望台：円い手すりと光る床
dk=ptex('dk','stone_pavers',2.,wet=1,puddle=.4,tint=(.62,.66,.74)); N=72; r0=5.6; C=(0,-2.1)
poly_flat('deck',[(C[0]+r0*math.cos(i*2*math.pi/N),C[1]+r0*math.sin(i*2*math.pi/N)) for i in range(N)],0,dk,.4); st=mat('tesuri',(.62,.66,.72),.25,.8); B=MB(); bl_=led('ao',(.25,.52,1),5.5); bw=led('shiro',(.75,.86,1),6)
for z,r,m in((1.12,.035,st),(.62,.014,st),(.38,.014,st),(.86,.014,st)): K=[(C[0]+(r0-.35)*math.cos(i*.0873),C[1]+(r0-.35)*math.sin(i*.0873),z) for i in range(73)]; B.pipe(K,r,m,8)
K=[(C[0]+(r0-.42)*math.cos(i*.0873),C[1]+(r0-.42)*math.sin(i*.0873),1.075) for i in range(73)]; B.pipe(K,.013,bw,6); K=[(C[0]+(r0-.62)*math.cos(i*.0873),C[1]+(r0-.62)*math.sin(i*.0873),.02) for i in range(73)]; B.pipe(K,.03,bl_,6)
for i in range(48): a=i*.1309; B.pole((C[0]+(r0-.35)*math.cos(a),C[1]+(r0-.35)*math.sin(a),0),(C[0]+(r0-.35)*math.cos(a),C[1]+(r0-.35)*math.sin(a),1.12),.02,st,None,8)
R=random.Random(2); [B.box((C[0]+r*math.cos(a),C[1]+r*math.sin(a),.008),(.05,.05,.012),R.choice([bl_,bw]),a) for r,a in [(R.uniform(1,4.6),R.uniform(0,6.28)) for _ in range(150)]]; B.done('tesuri')
for i in range(12): a=i*.5236; q=point((C[0]+(r0-.9)*math.cos(a),C[1]+(r0-.9)*math.sin(a),.35),16,(.42,.62,1),.1); q.visible_glossy=False
people([('Female_Adult_14',(2.1,1.75,0),math.pi/2,-5),('Male_Adult_17',(2.7,1.45,0),math.pi/2+.1,-26)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.9,.6,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:0,z=lambda y:0,y0=.6,dx=-.9)
cam=(.35,-7.6,4.7); camera(cam,(0,60,-9.2),36); area((1.4,-2.6,3.6),(-.9,.6,1.2),1.5,60,(1,.84,.70))
save('n_inasa',A1,A2)
