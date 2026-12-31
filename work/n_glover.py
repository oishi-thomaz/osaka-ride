from nw import *
from terra import *
s=reset(); sky_n(); haze(9000,(.085,.052,.095),1.5); palN()
T=Terra(32.73425,129.86895,342); H0=44.; land(T,8200,46,cy=3000,zoff=-H0,hole=95); town(T,46000,near=210,zoff=-H0,pt=1.35,power=1.6,lit=.62,skip=lambda x,y:y<120 or T.alt(x,y)>H0+24 and math.hypot(x,y)<900)
WH=mat('shiroG',(.78,.74,.64),.6); LG=mat('ryokuG',(.20,.30,.24),.5); RF=mat('kawaraG',(.075,.080,.088),.42); RR=mat('kawaraG2',(.13,.135,.145),.4); gl=led('ggl',(1,.68,.34),2.4); ISg=mat('ishiyuka',(.34,.31,.27),.35); BRk=mat('entotu',(.55,.50,.42),.8)
B=MB()
def bungalow(cx,cy,r,a0,a1,seg,h=3.1,dep=5.):
    "半円形に張り出したベランダの家。柱・菱格子・アーチの飾り"
    A=[a0+(a1-a0)*i/seg for i in range(seg+1)]; p=lambda a,q,z:(cx+q*math.cos(a),cy+q*math.sin(a),z)
    for i in range(seg):
        a,b=A[i],A[i+1]; B.add([p(a,r-2.0,.12),p(b,r-2.0,.12),p(b,r+.35,.12),p(a,r+.35,.12)],[(0,3,2,1),(0,1,2,3)],ISg); B.add([p(a,r-2.0,0),p(b,r-2.0,0),p(b,r-2.0,h+.1),p(a,r-2.0,h+.1)],[(0,1,2,3),(3,2,1,0)],WH)
        m=(a+b)/2; w=(r-2)*(b-a); an=m+math.pi/2; q=p(m,r-1.96,1.55); B.box(q,(w*.56,.06,2.5),gl,an); 
        for k in range(5): B.box(p(m+(k/4-.5)*w*.56/(r-2),r-1.91,1.55),(.05,.05,2.5),LG,an)
        for z in(.35,1.15,1.95,2.8): B.box(p(m,r-1.91,z),(w*.58,.05,.05),LG,an)
        for s_ in(-1,1): B.box(p(m+s_*w*.40/(r-2),r-1.92,1.55),(w*.20,.06,2.5),LG,an)
        # 屋根：外へゆるく下る。瓦の筋
        n=9
        for (r0,z0,r1,z1) in((r+.85,h+.05,r-1.6,h+1.25),(r-1.6,h+1.25,r-dep,h+2.75)):
            B.add([p(a,r0,z0),p(b,r0,z0),p(b,max(.05,r1),z1),p(a,max(.05,r1),z1)],[(0,1,2,3)],RF); [B.beam(p(a+(b-a)*k/n,r0,z0+.04),p(a+(b-a)*k/n,max(.05,r1),z1+.04),.13,.10,RR) for k in range(n)]
        B.add([p(a,r+.85,h-.02),p(b,r+.85,h-.02),p(b,r-2,h+.1),p(a,r-2,h+.1)],[(3,2,1,0)],WH); B.beam(p(a,r+.86,h+.04),p(b,r+.86,h+.04),.07,.16,WH)
    P=[(cx+(r-.12)*math.cos(a),cy+(r-.12)*math.sin(a)) for a in A]
    for i,(x,y) in enumerate(P):
        B.box((x,y,h/2),(.17,.17,h),WH,A[i]); B.box((x,y,.22),(.30,.30,.4),WH,A[i]); B.box((x,y,2.16),(.27,.27,.10),WH,A[i])
        if i<seg:
            x2,y2=P[i+1]; f=lambda t,z:(x+(x2-x)*t,y+(y2-y)*t,z); K=[f(.5-.5*math.cos(math.pi*k/14)*.94,2.12+.62*math.sin(math.pi*k/14)) for k in range(15)]; [B.beam(u,v,.07,.09,WH) for u,v in zip(K,K[1:])]; B.beam(f(0,h-.10),f(1,h-.10),.10,.18,WH)
            for k in range(13): # 上の菱格子
                t=k/12; zc=2.12+.62*math.sqrt(max(0,1-((t-.5)/.47)**2)); 
                if t<.99: B.beam(f(t,zc),f(min(1,t+.07),h-.14),.025,.025,WH); B.beam(f(min(1,t+.07),2.12+.62*math.sqrt(max(0,1-((min(1,t+.07)-.5)/.47)**2))),f(t,h-.14),.025,.025,WH)
bungalow(5.2,6.6,5.0,math.radians(150),math.radians(292),9); bungalow(12.5,2.2,4.6,math.radians(168),math.radians(300),8)
B.box((9.5,8.5,1.6),(9,7,3.2),WH); B.T=place(10.5,9.,0); eave(B,7,5.5,3.1,2.4,.1,6.0,0,RF,RR,pitch=.3,th=.12,sag=0,nu=5); B.T=Matrix()
for x,y,h in((4.6,7.6,6.9),(9.6,6.4,6.7)): B.box((x,y,h-1),(.75,.75,2.0),BRk); B.box((x,y,h+.05),(.95,.95,.16),BRk); [B.pole((x+u*.2,y,h+.1),(x+u*.2,y,h+.62),.13,RR,None,10) for u in(-1,1)]
B.done('glover')
for a in range(160,290,24): q=math.radians(a); point((5.2+4.1*math.cos(q),6.6+4.1*math.sin(q),2.75),34,(1,.72,.40),.12); q2=math.radians(a+8); point((12.5+3.7*math.cos(q2),2.2+3.7*math.sin(q2),2.75),30,(1,.72,.40),.12)
for a in(165,200,235,270): q=math.radians(a); spot((5.2+7.6*math.cos(q),6.6+7.6*math.sin(q),.2),(5.2+3*math.cos(q),6.6+3*math.sin(q),3.9),360,(1,.80,.50),1.7)
# 石畳の庭と花壇、イルミネーション
pv=ptex('pv','stone_pavers',2.0,wet=1,puddle=.42,tint=(.84,.78,.70)); poly_flat('niwa',[(-60,-40),(60,-40),(60,13),(-60,13)],0,pv); R=random.Random(4)
fl=[mat(f'hana{i}',c,.6,emit=c,es=.10) for i,c in enumerate(((.80,.05,.04),(.85,.55,.05),(.78,.72,.68),(.60,.08,.45)))]; gr=mat('ha',(.05,.11,.03),.7); vs={i:([],[]) for i in range(5)}
def bed(cx,cy,rx,ry,n):
    B=MB(); K=[(cx+rx*math.cos(i*.2094),cy+ry*math.sin(i*.2094)) for i in range(31)]; [B.box(((a[0]+b[0])/2,(a[1]+b[1])/2,.10),(math.dist(a,b)*1.02,.16,.2),ST,math.atan2(b[1]-a[1],b[0]-a[0])) for a,b in zip(K,K[1:])]; B.done(); poly_flat('tuchi',K[:-1],.08,mat('tuchi_',(.035,.028,.018),.95))
    for _ in range(n):
        a,q=R.uniform(0,6.28),math.sqrt(R.random())*.95; x,y=cx+rx*q*math.cos(a),cy+ry*q*math.sin(a); k=R.choice([4,4,int(q*4.2)%4]); z=.12+R.uniform(.02,.22)+(.08 if k<4 else 0); r=R.uniform(.045,.085); v,f=vs[k]; m=len(v); t=R.uniform(0,1.5); v+=[(x+r*math.cos(t+j*1.2566),y+r*math.sin(t+j*1.2566),z+R.uniform(-.02,.02)) for j in range(5)]+[(x,y,z+.035)]; f+=[(m+j,m+(j+1)%5,m+5) for j in range(5)]
bed(-.9,3.9,1.9,1.5,5200); bed(-5.4,8.4,2.2,1.4,3600); [meshobj('hana',v,f,(fl+[gr])[k]) for k,(v,f) in vs.items() if v]
IL=[led('i0',(.20,.35,1),13),led('i1',(1,.60,.22),13),led('i2',(.75,.12,1),12),led('i3',(1,.12,.32),12)]; L=[]
for i in range(1500): x=R.uniform(-14,.4); y=11.2+R.uniform(-.8,.7); L.append((x,y,.25+R.random()*.5,0 if R.random()<.8 else 2))
for i in range(700): a=R.uniform(0,6.28); L.append((-.9+2.05*math.cos(a),3.9+1.65*math.sin(a),.14+R.random()*.12,1))
bulbs('iru',L,IL,.026); B=MB(); [B.box((x,12.3,.55),(.09,.09,1.1),WH) for x in[-22+i*1.5 for i in range(16)]]; B.box((-10.6,12.3,1.08),(23,.09,.08),WH); B.box((-10.6,12.3,.62),(23,.05,.05),WH); B.done('saku')
for i,x in enumerate((-7.6,-10.8)): palm((x,10.4,0),5.6+i*.7,i+4,(.5,-1.6,420))
leafy('kiG',(-4.6,2.0,0),1.0,1.9,3200,(.05,.10,.035),3,.09,leds=None); spot((-4.0,.6,.2),(-4.6,2.0,1.6),130,(.60,.75,1),1.6)
LS=[]; ms=[led('l0',(1,.05,.02),2.8),led('l1',(1,.47,.03),2.6),led('l2',(.05,.55,.30),2.0),led('l3',(.08,.22,1),3.0),led('l4',(1,.12,.34),2.6)]; Q=[]
for a,b in(((-6.4,-1.0,4.9),(1.0,4.4,4.1)),((-7.4,4,5.0),(1.4,7.6,4.2)),((-7.8,9.6,5.1),(3.0,10,5.0))): Q+=strings(a,b,8,.5,None,.21)
for k in range(5): lamps(Q[k::5],ms[k],.21,False)
lamp((-3.1,7.2,0),3.5,0,0,190,style='ball')
people([('Female_Adult_14',(-2.9,10.6,0),math.pi/2,-5),('Male_Adult_17',(-2.2,10.7,0),math.pi/2+.1,-26),('Female_Adult_05',(-3.6,6.0,0),-1.45,14)])
H=human.Human('Male_Adult_10',hero=True); H.root.location=(-2.35,-1.0,0); H.root.rotation_euler.z=math.pi/2; H.up(); H.pose_from('m_walk_neutral',9); X_=lambda y:-2.35-.05*(y+1); WALK=dict(H=H,x=lambda y:-2.23-.05*(y+1),z=lambda y:0,y0=-1.0)
cam=(-1.6,-6.6,1.9); camera(cam,(.25,8,3.0),22); area((-.6,-3.6,3.6),(-2.35,-1,1.2),1.4,52,(1,.84,.66))
save('n_glover',A1,A2)
