from ko import *
s=reset(); sky_k(.9); haze(420,(.10,.045,.045)); palN(); soko()
pv=ptex('pv','rectangular_paving',2.4,wet=1,puddle=.46,tint=(.80,.72,.68)); poly_flat('rd',[(-60,-40),(60,-40),(60,160),(-60,160)],0,pv)
F=[facade('n1',lit=.66,power=1.5,shop=.35,warm=(1,.66,.34),pal=[(.30,.24,.19),(.36,.31,.27),(.20,.12,.09)]),facade('n2',lit=.6,power=1.5,cell=(3.0,3.4),shop=.35,pal=[(.26,.22,.19),(.30,.12,.08),(.36,.32,.27)])]; cityrow(-26,70,5.3,11,(8,9,11,13),F=F,names=['点心','豚まん','小籠包','広東料理','北京ダック','龍','月餅','福','飯店','胡麻団子'])
def shops(u,y0,y1,names):
    "中華街の店先：朱の柱・緑の瓦庇・金文字の看板・格子窓・品書き"
    GT=mat('ryuriS',(.03,.15,.095),.32,coat=.5); CRs=mat('shuS',(.46,.022,.012),.38,coat=.4); R=random.Random(7+u); y=y0; k=0
    while y<y1:
        w=R.uniform(4.6,6.2); a=-math.pi/2 if u>0 else math.pi/2; B=MB(place(u*5.0,y+w if u>0 else y,0,a)); gl=led('sgl',(1,.62,.28),1.5); gl2=led('sgl2',(1,.72,.42),1.1); C=R.choice([(.42,.02,.012),(.02,.02,.02),(.03,.12,.08),(.42,.02,.012)]); bd=mat(f'bd{C}',C,.35,coat=.4,emit=C,es=.5)
        B.box((w/2,.10,1.45),(w,.06,2.9),gl2)
        for i in range(int(w/.5)): B.box((.25+i*.5,.05,.9+R.uniform(0,.3)),(.42,.05,R.uniform(.5,1.5)),R.choice([gl,gl,CRs,BK,WD,GD]))
        for x in(.10,w*.36,w*.64,w-.10): B.pole((x,-.05,0),(x,-.05,3.0),.10,CRs,None,12)
        for s0,s1 in((.10,.36),(.64,.99)): # 腰壁と格子
            B.box((w*(s0+s1)/2,-.0,.38),(w*(s1-s0),.12,.76),CRs); n=5; [B.box((w*(s0+(s1-s0)*i/n),-.02,1.6),(.035,.05,1.7),CRs) for i in range(n+1)]; [B.box((w*(s0+s1)/2,-.02,z),(w*(s1-s0),.05,.04),CRs) for z in(.8,1.25,2.0,2.42)]
        B.box((w/2,-.04,2.72),(w,.16,.30),bd); [B.box((w*(i+.5)/7,-.13,2.72),(.34,.02,.14),GD) for i in range(7)]
        import wa; B.grid(lambda i,j:V((-.02+(w+.04)*i,-1.0+1.0*j,3.02+.40*j+.10*(1-j)**2)),1,4,GT); B.grid(lambda i,j:V((-.02+(w+.04)*i,-1.0+1.0*j,2.95+.40*j)),1,2,CRs,True); [B.beam((w*i/int(w/.26),-1.02,3.15),(w*i/int(w/.26),0,3.47),.10,.08,GT) for i in range(int(w/.26)+1)]; B.box((w/2,-1.02,3.08),(w,.05,.12),GD)
        B.box((w/2,-.22,4.0),(w*.86,.16,.92),bd); [B.box((w/2,-.31,4.0+q*.44),(w*.86,.04,.05),GD) for q in(-1,1)]; [B.box((w/2+q*w*.43,-.31,4.0),(.05,.04,.92),GD) for q in(-1,1)]
        if R.random()<.8: B.box((w*.5+.9,-.45,.62),(.55,.08,1.1),mat('mban',(.70,.62,.42),.5,emit=(1,.72,.36),es=.7)); [B.box((w*.5+.9,-.50,.25+q*.14),(.36,.01,.03),BK) for q in range(6)]
        B.done('mise'); nm=names[k%len(names)]; text(nm,min(.62,w*.72/len(nm)),(u*(5.0-.33),y+w/2,4.0),led('kin_t',(1,.60,.14),4.2),(math.pi/2,0,a),.02,font=SERIF); area((u*4.3,y+w/2,2.8),(u*2.6,y+w/2,0),2.2,46,(1,.62,.30)); y+=w+.05; k+=1
for u,nn in((-1,['海龍飯店','豚まん','福寿楼','金龍菜館']),(1,['小籠包','広東料理','点心の福','中華菓子'])): shops(u,-8,52,nn)
RD=led('rred',(1,.045,.012),3.0); YL=led('ryel',(1,.52,.05),3.0); OR=led('rora',(1,.17,.025),3.2); PK=led('rpnk',(1,.10,.10),2.8)
# 中華門：4本柱・三間の牌楼
GL=mat('ryuri',(.62,.30,.04),.30,coat=.5); GL2=mat('ryuri2',(.74,.40,.07),.3); CR=hmat('dairi',(.66,.62,.56),.45); BL=mat('ran',(.02,.07,.26),.4,emit=(.03,.10,.5),es=.25); B=MB(place(0,9.5,0)); import wa
for x in(-3.35,-2.15,2.15,3.35): B.box((x,0,.45),(.62,.8,.9),ST); B.pole((x,0,.9),(x,0,6.3 if abs(x)<3 else 5.0),.21,CR,None,16); [B.pole((x,0,z),(x,0,z+.16),.235,GD,None,16) for z in(1.0,4.2)]
def beamz(x0,x1,z,h,m,d=.34): B.box(((x0+x1)/2,0,z),(x1-x0,d,h),m); [B.box(((x0+x1)/2,-d/2-.01,z+u*(h/2-.04)),(x1-x0,.02,.05),GD) for u in(-1,1)]
beamz(-2.3,2.3,4.35,.42,CR); beamz(-2.3,2.3,5.0,.62,BL); beamz(-2.3,2.3,5.62,.36,CR); [beamz(u*2.75-.6,u*2.75+.6,4.2,.5,BL) for u in(-1,1)]; [beamz(u*2.75-.6,u*2.75+.6,3.6,.32,CR) for u in(-1,1)]
for i in range(9): B.box((-2.0+i*.5,-.19,5.62),(.26,.03,.20),GD); B.box((-2.0+i*.5,-.18,4.35),(.30,.03,.22),GD)
wa.TL,wa.TLR=GL,GL2
B.T=place(0,9.5,0); bracket(B,2.35,.35,5.85,.55,.55,CR,GD,3,.55); P=eave(B,3.35,1.35,6.45,2.3,.12,7.35,.95,GL,GL2,pitch=.24,th=.14,sag=.45,fl=4); B.box((0,0,7.42),(4.7,.24,.32),GL2); [B.box((u*2.35,0,7.7),(.24,.24,.8),GD) for u in(-1,1)]; B.pole((0,0,7.55),(0,0,7.95),.16,OR,.02,10)
for u in(-1,1): B.T=place(u*2.95,9.5,0); bracket(B,.62,.35,4.5,.45,.45,CR,GD,3,.5); eave(B,1.35,1.15,5.0,.7,.12,5.65,.6,GL,GL2,pitch=.24,th=.12,sag=.45,fl=4); B.box((0,0,5.72),(1.5,.2,.26),GL2)
B.done('mon'); wa.TL,wa.TLR=TL,TLR; text('長安門',.62,(0,9.5-.20,5.0),led('mongt',(1,.66,.18),6),depth=.03,font=SERIF)
for x in(-2.6,0,2.6): spot((x,7.2,.3),(x*.7,9.5,5.6),620,(1,.76,.44),1.4)
area((0,8.3,8.6),(0,9.4,5),3,120,(1,.60,.30))

def azumaya(y0):
    "南京町広場の六角のあずまや"
    B=MB(place(0,y0,0)); R1=mat('shuA',(.50,.020,.010),.35,coat=.5); YG=mat('kiA',(.55,.30,.05),.3,coat=.4); n=6; B.pole((0,0,0),(0,0,.5),3.6,ST,None,6); B.pole((0,0,.5),(0,0,.62),3.4,R1,None,6); gl=led('azl',(1,.62,.22),7); H=[(2.9*math.cos(k*1.0472),2.9*math.sin(k*1.0472)) for k in range(7)]
    for x,y in H[:6]: B.pole((x,y,.6),(x,y,4.3),.20,R1,None,14); B.pole((x,y,.6),(x,y,.9),.28,GD,None,14)
    for (x0,y0_),(x1,y1) in zip(H,H[1:]):
        for z,h in((4.2,.5),(3.6,.18)): B.beam((x0,y0_,z),(x1,y1,z),.18,h,R1 if h>.3 else GD)
        for z in(.95,1.3): B.beam((x0,y0_,z),(x1,y1,z),.07,.08,R1)
        for t in(.2,.35,.5,.65,.8): B.box((x0+(x1-x0)*t,y0_+(y1-y0_)*t,3.9),(.16,.16,.4),GD,math.atan2(y1-y0_,x1-x0)); B.pole((x0+(x1-x0)*t,y0_+(y1-y0_)*t,.62),(x0+(x1-x0)*t,y0_+(y1-y0_)*t,1.3),.03,R1,None,5)
    def roof(z0,z1,r0,r1,up):
        m=18
        for k in range(6):
            a0,a1=k*1.0472,(k+1)*1.0472
            for j in range(6):
                for i in range(m):
                    def q(u,v): rr=r0+(r1-r0)*v; c=abs(2*u-1)**3*(1-v)**2; p0=V((math.cos(a0),math.sin(a0),0)); p1=V((math.cos(a1),math.sin(a1),0)); p=p0.lerp(p1,u)*rr*(1+.10*c); return (p.x,p.y,z0+(z1-z0)*v**1.6+up*c)
                    B.add([q(i/m,j/6),q((i+1)/m,j/6),q((i+1)/m,(j+1)/6),q(i/m,(j+1)/6)],[(0,1,2,3)],YG if i%2 else GL)
            E=[V((math.cos(a0),math.sin(a0),0)).lerp(V((math.cos(a1),math.sin(a1),0)),u/12)*r0*(1+.10*abs(2*u/12-1)**3)+V((0,0,z0-.05+up*abs(2*u/12-1)**3)) for u in range(13)]; B.pipe(E,.06,gl,5); K=[V((math.cos(a0),math.sin(a0),0))*(r0+(r1-r0)*v)*(1+.10*(1-v)**2)+V((0,0,z0+(z1-z0)*v**1.6+up*(1-v)**2+.06)) for v in[i/8 for i in range(9)]]; B.pipe(K,.09,gl if r0>4 else YG,6)
    roof(4.5,6.3,4.6,2.0,.75); B.pole((0,0,5.9),(0,0,7.1),1.9,R1,None,6); [B.box((1.72*math.cos(k*1.0472+.5236),1.72*math.sin(k*1.0472+.5236),6.6),(.10,1.2,.6),led('azw',(1,.66,.28),3),k*1.0472+.5236) for k in range(6)]; roof(7.1,9.6,2.9,.12,.6); B.pole((0,0,9.5),(0,0,10.6),.22,GD,.03,10); B.done('azumaya'); lamps([(x*1.45,y0+y*1.45,3.9) for x,y in H[:6]],RD,.30); spot((0,y0-7,.4),(0,y0,6),1500,(1,.62,.28),1.2); q=point((0,y0,3.6),420,(1,.55,.25),.4); q.visible_glossy=False
azumaya(21.0)
# 頭上のランタン：道いっぱいに
L={0:[],1:[],2:[],3:[]}; R=random.Random(4)
for k,y in enumerate([-7+i*1.55 for i in range(38)]):
    if 8.2<y<10.8 or 15.5<y<26.5: continue
    z=5.3+.5*math.sin(k*.9)+(1.2 if y>11 else .4); q=strings((-4.6,y,z+.5),(4.6,y+R.uniform(-.5,.5),z+.5),9,.55,None,.30)
    for i,p in enumerate(q[1:-1]): L[(k%2) if R.random()<.86 else R.choice([2,3])].append((*p,R.uniform(.85,1.15)))
for i,m in enumerate((RD,YL,OR,PK)): lamps(L[i],m,.30)
for y in range(-7,54,5): area((0,y,4.5),(0,y,0),4.5,95,(1,.36,.12) if y%2 else (1,.55,.20))
for u in(-1,1): # 店先の縦の連なり
    for y in range(-6,46,5): lamps([(u*3.9,y+.5*u,3.9-i*.52) for i in range(4)],RD if y%4 else OR,.23)
# 門の前の大きなランタン飾り（花）と正方形の福
fk=MB(place(0,9.25,3.45,0)); fk.box((0,0,0),(.78,.10,.78),mat('fukub',(.60,.02,.015),.4,emit=(1,.03,.01),es=1.2),0,0,math.pi/4); fk.done(); text('福',.44,(0,9.17,3.45),led('fukt',(1,.72,.22),6),depth=.01,font=SERIF)
B=MB(); B.box((0,64,6),(9,2,12),mat('oku',(.10,.05,.04),.7)); [B.box((x,62.9,z),(1.4,.1,1.5),GLOWW) for x in(-3,-1,1,3) for z in(1.6,4.5,7.4,10)]; B.done()
people([('Female_Adult_12',(1.1,6.2,0),-1.57,5),('Female_Adult_14',(1.75,6.5,0),-1.57,20),('Business_Male_01',(-1.6,12,0),1.57,14),('Female_Adult_05',(-2.2,12.3,0),1.57,3),('Male_Adult_17',(2.9,15,0),1.57,18),('Male_Adult_02',(-3.0,17,0),-1.57,12),('Business_Female_01',(3.1,27,0),-1.57,24),('Female_Adult_15',(2.3,30,0),1.57,9)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-.35,.6,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); WALK=dict(H=H,x=lambda y:0,z=lambda y:0,y0=.6,dx=-.35)
cam=(.35,-4.2,1.45); camera(cam,(.0,12,4.35),23); area((1.1,-2.9,3.1),(-.35,.6,1.2),1.2,34,(1,.80,.62))
save('ko_nankin',A1,A2)
