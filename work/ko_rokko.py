from ko import *
s=reset(); world(top=(.008,.026,.110),hor=(.34,.125,.12),low=(.08,.06,.09)); haze(9000,(.13,.065,.075),1.5); palN()
# 六甲ケーブル：雪の斜面をのぼるレトロな車両、うしろに街の灯り。線路は -Y から手前へ登る
T=Terra(34.7420,135.2345,178); H0=430.; land(T,9000,48,cy=4300,zoff=-H0,hole=260); town(T,52000,near=900,zoff=-H0,pt=1.55,power=1.5,lit=.62,rmax=9000,skip=lambda x,y:y<900)
SL=math.tan(math.radians(21)); zs=lambda y:-SL*y; R=random.Random(3)
def gz(x,y): d=max(0,abs(x)-3.2); return zs(y)+min(5,.42*d)+.5*math.sin(x*.31+y*.17)*min(1,d/4)+.35*math.sin(y*.23+x*.5)*min(1,d/3)-(.10 if d==0 else 0)
g=G('yukiK'); tc=g.n('ShaderNodeTexCoord'); no=g.n('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.55; no.inputs['Detail'].default_value=8; g.t.links.new(tc.outputs['Object'],no.inputs['Vector']); k=g.m2('GREATER_THAN',no.outputs[0],.39); g.set('Base Color',g.mix(k,(.055,.042,.030),(.62,.67,.78))); g.set('Roughness',.8); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=.25; g.t.links.new(no.outputs[0],bp.inputs['Height']); g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); SN=finish(g)
nx,ny=61,120; X=[(-60+2*i) for i in range(nx)]; Yy=[-24+j*1.6 for j in range(ny)]; X=[(abs(i-30)/30)**1.5*70*(1 if i>30 else -1) for i in range(nx)]; meshobj('yuki',[(x,y,gz(x,y)) for y in Yy for x in X],[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],SN,smooth=True)
rl=mat('rlK',(.55,.56,.58),.2,.95); B=MB(); Y0,Y1=-22,150
for x in(-.53,.53): B.beam((x,Y0,zs(Y0)+.02),(x,Y1,zs(Y1)+.02),.07,.13,rl)
[B.box((0,y*.62-20,zs(y*.62-20)-.10),(2.1,.22,.14),WD) for y in range(270)]; B.beam((0,Y0,zs(Y0)+.03),(0,Y1,zs(Y1)+.03),.03,.03,BK); [B.box((0,-18+i*5,zs(-18+i*5)+.0),(.2,.1,.14),BK) for i in range(33)]
for i in range(150): B.box((1.75,-21+i*.6,zs(-21+i*.6)-.05),(.9,.6,.18),ST) # わきの階段
B.done('senro')
ang=-math.atan(SL)
def cable(y,col,cc,roof=True,lead=True):
    "前（手前向き -Y）が上の、段々になった客室"
    o=empty('cable',(0,y,zs(y)+.12)); B=MB(); gr=mat(f'cg{col}',col,.32,coat=.6,emit=col,es=.05); cr=mat('ccr',cc,.4,coat=.3); rd=mat('crd',(.40,.035,.02),.35,coat=.5); gl=mat('cglass',(.9,.9,.9),.03); gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.16; wd=woodmat('cwd',(.10,.05,.025),(.26,.14,.07),.5); bk=mat('cbk',(.02,.02,.022),.4); rf=mat('crf',(.30,.30,.30),.5); gd=mat('cgd',(.70,.46,.16),.3,.8); L=9.0; n=6
    B.add([(u*.9,q*L/2,-SL*q*L/2+z) for q in(-1,1) for z in(.12,.52) for u in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,2,6,4),(1,5,7,3),(2,3,7,6),(0,4,5,1)],bk)
    for i in range(n):
        y0,y1=-L/2+i*L/n,-L/2+(i+1)*L/n; ym=(y0+y1)/2; zb=-SL*y1+.52; zf=-SL*ym+.72; zt=zf+2.35
        for u in(-1,1):
            B.add([(u*1.22,y0,-SL*y0+.50),(u*1.22,y1,-SL*y1+.50),(u*1.22,y1,zf+.85),(u*1.22,y0,zf+.85)],[(0,1,2,3) if u>0 else (3,2,1,0)],gr); B.box((u*1.24,ym,zf+.66),(.03,y1-y0,.10),cr); B.box((u*1.23,ym,zf+1.45),(.03,(y1-y0)*.80,.95),gl) if roof else None; [B.box((u*1.23,yy,zf+1.5),(.09,.10,1.4),cr) for yy in(y0,ym,y1)]; B.box((u*1.23,ym,zf+2.12),(.08,y1-y0,.34),gr)
        B.box((0,ym,zf),(2.4,y1-y0,.06),wd); B.box((0,ym+.3,zf+.45),(2.0,.45,.10),wd); B.box((0,ym+.5,zf+.8),(2.0,.07,.7),wd); B.box((0,ym,zt),(2.9,y1-y0+.25,.12),rf); B.box((0,ym,zt+.13),(2.1,y1-y0+.2,.14),rf); B.box((0,ym,zt-.10),(.3,.9,.03),led('clt',(1,.86,.62),7))
    # 前面：三枚窓と丸い前照灯
    y=-L/2; zf=-SL*(y+L/n/2)+.72; B.box((0,y-.03,zf+.33),(2.44,.10,1.15),gr); B.box((0,y-.09,zf+.72),(2.46,.05,.12),cr); B.box((0,y-.09,zf+.0),(2.46,.05,.10),cr)
    for x in(-.80,0,.80): B.box((x,y-.02,zf+1.48),(.68,.05,1.0),gl); [B.box((x+u*.40,y-.05,zf+1.5),(.08,.10,1.3),cr) for u in(-1,1)]
    B.box((0,y-.04,zf+2.14),(2.46,.10,.34),gr); B.box((0,y-.55,zf+2.40),(2.9,1.2,.12),rf); B.pole((0,y-.10,zf+.36),(0,y-.22,zf+.36),.17,gd,.19,20); B.pole((0,y-.22,zf+.36),(0,y-.235,zf+.36),.155,led('chl',(1,.93,.74),30),None,20); [B.pole((u*.95,y-.09,zf+.12),(u*.95,y-.14,zf+.12),.07,led('chl2',(1,.66,.3),14),None,12) for u in(-1,1)]
    B.box((0,y-.35,zf-.38),(2.2,.6,.10),bk); [B.pole((u*.9,y-.1,zf+.95),(u*.9,y-.5,zf+.95),.02,gd,None,6) for u in(-1,1)]; B.pipe([(-.95,y-.62,zf+.62),(.95,y-.62,zf+.62)],.025,gd,6); [B.pole((u*.95,y-.62,zf-.35),(u*.95,y-.62,zf+.62),.025,gd,None,6) for u in(-1,0,1)]
    o2=B.done('cable',parent=o)
    for yy in(-3,0,3): q=point((0,yy,-SL*yy+2.75),120,(1,.74,.42),.25); q.parent=o; q.visible_glossy=False
    q=spot((0,0,0),(0,-1,0),900 if lead else 0,(1,.88,.62),1.1); q.parent=o; q.location=(0,y-.5,zf+.4); q.rotation_euler=V((0,-1,SL*.8)).to_track_quat('-Z','Y').to_euler(); text('六甲',.22,(0,y-.10,zf+2.14),led('ctx',(1,.86,.60),4),(math.pi/2,0,0),.01,parent=o,font=SERIF); return o
CAB=[(o,o.location.copy()) for o in(cable(14.0,(.030,.20,.145),(.60,.50,.30)),cable(23.6,(.36,.040,.022),(.60,.50,.30),lead=False))]
for nm,x,y in(('Female_Adult_14',-.55,-3.45),('Male_Adult_17',.52,-3.4),('Business_Male_01',-.6,1.2),('Female_Adult_12',.3,-.7)): h=human.Human(nm); h.root.location=(x,y,-SL*(y)+.60); h.root.rotation_euler.z=-math.pi/2; h.up(); h.pose_from('m_idle_neutral_01' if 'Female' not in nm else 'f_idle_neutral_01',9); h.root.parent=CAB[0][0]
# 雪をかぶった木立と灯り
def sugi(k):
    R=random.Random(k); v=[];f=[];mi=[]; 
    for L_ in range(26):
        z=.8+L_*.31; r=2.3*(1-L_/26)**.85+.10
        for a in range(26):
            t=a*.2417+R.uniform(-.15,.15)+L_; rr=r*R.uniform(.72,1.1); b=len(v); d=V((math.cos(t),math.sin(t),0)); n_=V((-d.y,d.x,0)); w=.135*rr**.6; v+=[tuple(d*.05+V((0,0,z+.25))),tuple(d*rr*.55+n_*w+V((0,0,z-.02))),tuple(d*rr+V((0,0,z-.48-.16*R.random()))),tuple(d*rr*.55-n_*w+V((0,0,z-.02)))]; f.append((b,b+1,b+2,b+3)); mi.append(0 if R.random()<.50 else 1)
    o=meshobj('sugi',v,f,[mat('sgG',(.018,.036,.020),.85),mat('sgY',(.60,.65,.75),.8)]); o.data.polygons.foreach_set('material_index',mi); cyl('m',(0,0,0),(0,0,8.4),.14,mat('bark',(.09,.07,.055),.85),o,r2=.03); return collect([o]+list(o.children),f'sugi{k}')
SG=[sugi(k) for k in range(5)]
for i in range(430):
    y=R.uniform(-20,140); x=R.choice([-1,1])*(R.uniform(4.6,11) if R.random()<.45 else R.uniform(9,46)); inst(SG[i%5],(x,y,gz(x,y)-.2),R.uniform(0,6),R.uniform(.7,1.5))
bt=[collect(tree((0,0,0),7.,60+k,m=mat('brY',(.34,.34,.37),.8),trunk=.11),f'kare{k}') for k in range(3)]; [inst(bt[i%3],(x,y,gz(x,y)-.1),i,R.uniform(.7,1.15)) for i in range(34) for x,y in[(R.choice([-1,1])*R.uniform(4.2,9),-14+i*3.6)]]
for i,y in enumerate(range(1,100,11)): u=-1 if i%2 else 1; lamp((u*2.9,y,gz(u*2.9,y)),4.0,.0,0,520,style='ball'); spot((u*3.4,y-1.5,gz(u*3.4,y)+.5),(u*7,y+1,gz(u*7,y)+5),330,(1,.70,.36),1.5)
# 舞う粉雪
g=MB(); w=mat('konayuki',(.8,.84,.9),.9,emit=(.9,.93,1),es=.5); FK=[]
R=random.Random(9); FK=[(R.uniform(-5,5),R.uniform(-9,16),R.uniform(0,9),R.uniform(.007,.016)) for _ in range(620)]; vs=[];fs=[]
for x,y,z,r in FK: b=len(vs); vs+=[(r,0,0),(-r,0,0),(0,r,0),(0,-r,0),(0,0,r),(0,0,-r)]; fs+=[(b+4,b,b+2),(b+4,b+2,b+1),(b+4,b+1,b+3),(b+4,b+3,b),(b+5,b+2,b),(b+5,b+1,b+2),(b+5,b+3,b+1),(b+5,b,b+3)]
SNOW=meshobj('fuyu',vs,fs,w); _sn=np.array(vs).reshape(-1,6,3)
def snow_at(t): P=np.array([(x+.25*math.sin(t*.9+x*3)+.25*t,y,(z-t*.85)%9-SL*y-1.5) for x,y,z,r in FK]); SNOW.data.vertices.foreach_set('co',(_sn+P[:,None,:]).ravel()); SNOW.data.update()
snow_at(0)
cam=(-1.9,-4.4,zs(-4.4)+2.5); camera(cam,(1.0,20,zs(20)+4.6),25); area((-3,1,6),(0,10,-2),3,160,(1,.80,.56)); lib.CAMS[-1]['o'].data.clip_end=60000
save('ko_rokko',A1,A2)
