"上空から見える神戸（地形は国土地理院の標高、川と道路はOSM、建物は密度から補完）"
from ko import *
def build_wide(M,T=None,z0=0):
    m=sys.modules['__main__']; T=m.TKO; z0=m.ZOFF; land(T,11500,42,cy=0,sea=True,zoff=z0,hole=118); soko(z0-90)
    town(T,90000,near=560,zoff=z0,pt=1.7,power=1.7,lit=.6,rmax=12000,skip=lambda x,y:-60<x<120 and -130<y<215)
    L=[]; R=random.Random(8)
    for t,gm in M.roads({'motorway','trunk','primary','secondary','tertiary','residential','unclassified','service','footway','pedestrian'}):
        big=t['highway'] in('motorway','trunk','primary','secondary'); ft=t['highway'] in('footway','pedestrian')
        for p,q in zip(gm,gm[1:]):
            for _ in range(int(math.dist(p,q)/(13 if big else 30 if ft else 24)+R.random())):
                u=R.random(); x,y=p[0]+(q[0]-p[0])*u+R.uniform(-5,5),p[1]+(q[1]-p[1])*u+R.uniform(-5,5)
                if math.hypot(x,y)>95 and not(-130<x<14 and -12<y<106) and T.alt(x,y)>-1: L.append((x,y,max(0,T.alt(x,y))+z0+7,R.choice([1,4,4,4]) if ft else R.choice([0,4,4])))
    bulbs('kinjo',L,bmats(1.5),1.15)
    bulbs('kisiW',[(x,y,z,c) for x,y,z,c,p in coast(T,(0,0),200,9000,z0)],bmats(1.7),3.2)
    # 観覧車と神戸大橋（遠景用）
    x,y=T.xy(34.6795,135.1843); cs=[led('wa',(1,.12,.10),12),led('wb',(.15,.35,1),12)]; bulbs('kanran',[(x+q*25*math.cos(a),y,32+q*25*math.sin(a),k%2) for k in range(64) for a in [k*.0982] for q in(1,.72,.44)],cs,1.0)
    a,b=V((*T.xy(34.6775,135.1972),22+z0)),V((*T.xy(34.6728,135.2012),22+z0)); B=MB(); r=led('oh',(1,.07,.03),3.2); B.beam(a,b,15,2,r); c=(a+b)/2; d=(b-a).normalized(); P=[c+d*(-108+i*13.5)+V((0,0,-8+50*(1-((i-8)/8)**2))) for i in range(17)]; [B.beam(p,q,5,2.4,r) for p,q in zip(P,P[1:])]; B.done('ohasi')
