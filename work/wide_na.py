"上空から見える長崎（地形は国土地理院の標高、道路と海岸はOSM、建物は密度から補完）"
from terra import *
def build_wide(M,T=None,z0=0):
    m=sys.modules['__main__']; T=m.TNA; z0=m.ZOFF; land(T,11500,46,cy=0,zoff=z0,hole=118); town(T,90000,near=560,zoff=z0,pt=1.75,power=1.7,lit=.6,rmax=12000); megami(T,z0,2.2)
    L=[]; R=random.Random(8)
    for t,gm in M.roads({'trunk','primary','secondary','tertiary','residential','unclassified','service'}):
        big=t['highway'] in('trunk','primary','secondary')
        for p,q in zip(gm,gm[1:]):
            d=math.dist(p,q)
            for _ in range(int(d/(17 if big else 27)+R.random())):
                u=R.random(); x,y=p[0]+(q[0]-p[0])*u+R.uniform(-5,5),p[1]+(q[1]-p[1])*u+R.uniform(-5,5)
                if math.hypot(x,y)>95 and not(abs(y)<45 and abs(x)<300): L.append((x,y,max(0,T.alt(x,y)+z0)+7,R.choice([0,4,4])))
    bulbs('kinjo',L,bmats(1.5),1.15)
