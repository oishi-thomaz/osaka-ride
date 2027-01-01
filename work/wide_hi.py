"上空から見える広島（地形は国土地理院の標高、川と道路はOSM、建物は密度から補完）"
from hi import *
def build_wide(M,T=None,z0=0):
    m=sys.modules['__main__']; T=m.THI; z0=m.ZOFF; land(T,11500,42,cy=0,sea=True,zoff=z0,hole=118); soko(z0-90)
    st=T.xy(34.3920,132.4845); ca=T.xy(34.4027,132.4594); pk=T.xy(34.3915,132.4523)
    town(T,90000,near=560,zoff=z0,pt=1.7,power=1.7,lit=.6,rmax=12000,skip=lambda x,y:math.hypot(x-st[0],y-st[1])<190 or math.hypot(x-ca[0],y-ca[1])<135 or (math.hypot(x-pk[0],y-pk[1])<290))
    L=[]; R=random.Random(8)
    for t,gm in M.roads({'motorway','trunk','primary','secondary','tertiary','residential','unclassified','service','footway','pedestrian'}):
        big=t['highway'] in('motorway','trunk','primary','secondary'); ft=t['highway'] in('footway','pedestrian')
        for p,q in zip(gm,gm[1:]):
            for _ in range(int(math.dist(p,q)/(13 if big else 30 if ft else 24)+R.random())):
                u=R.random(); x,y=p[0]+(q[0]-p[0])*u+R.uniform(-5,5),p[1]+(q[1]-p[1])*u+R.uniform(-5,5)
                if math.hypot(x,y)>95 and not(abs(y)<56 and abs(x)<300): L.append((x,y,max(0,T.alt(x,y))+z0+7,R.choice([1,4,4,4]) if ft else R.choice([0,4,4])))
    bulbs('kinjo',L,bmats(1.5),1.15)
    # お城（遠景用）
    x,y=ca; z=max(3,T.alt(x,y))+z0; B=MB(place(x,y,z)); iz=mat('cw1',(.45,.42,.36),.8,emit=(1,.75,.45),es=.5); wl=mat('cw2',(.5,.42,.34),.7,emit=(1,.70,.38),es=1.0); B.box((0,0,5),(34,30,12),iz)
    for k in range(5): w=26-k*4; B.box((0,0,13.5+k*5),(w,w*.85,3.4),wl); B.box((0,0,15.8+k*5),(w+4,w*.85+4,1.1),mat('cw3',(.05,.05,.055),.6))
    B.done('sirofar'); [leafy('mori',(ca[0]+R.uniform(-130,130),ca[1]+R.uniform(-130,130),z),R.uniform(5,8),R.uniform(7,11),420,(.022,.044,.016),i,.9,trunk=False) for i in range(70)]; bulbs('siroL',[(ca[0]+140*math.cos(a),ca[1]+140*math.sin(a),z+6,4) for a in [i*.13 for i in range(48)]],bmats(1.5),1.3)
    # 球場（遠景用）
    x,y=st; z=T.alt(x,y)+z0; B=MB(place(x,y,z)); o=lambda r,h:[(r*math.cos(i*.2618),r*.95*math.sin(i*.2618),h) for i in range(24)]; [B.add(p+q,[(i,(i+1)%24,(i+1)%24+24,i+24) for i in range(24)],mm) for p,q,mm in((o(112,0),o(112,20),led('stc',(1,.62,.30),1.2)),(o(112,20),o(74,3),mat('sts',(.5,.03,.02),.8,emit=(.8,.05,.03),es=.8)))]; B.add(o(75,3),[tuple(range(24))],mat('stp',(.06,.3,.05),.8,emit=(.08,.42,.06),es=1.4)); B.done('stfar'); bulbs('stL',[(x+125*math.cos(a),y+120*math.sin(a),z+44,0) for a in [i*1.047+.3 for i in range(6)]],[led('stLm',(1,.97,.9),30)],6)
    # 平和記念公園の緑
    for i in range(170):
        a,q=R.uniform(0,6.28),math.sqrt(R.random())*280; x,y=pk[0]+q*math.cos(a),pk[1]+q*math.sin(a)
        if T.alt(x,y)>.5 and math.hypot(x,y)>125 and not(y>-60 and abs(x)<70): leafy('mori',(x,y,T.alt(x,y)+z0),R.uniform(5,8),R.uniform(8,13),420,(.020,.040,.015),i,.9,trunk=False)
