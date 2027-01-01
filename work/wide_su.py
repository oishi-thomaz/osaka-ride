"上空から見える吹田・北摂（地形は国土地理院の標高、道路はOSM、建物は密度から補完）"
from su import *
def build_wide(M,T=None,z0=0):
    m=sys.modules['__main__']; T=m.TSU; z0=m.ZOFF; land(T,11500,46,cy=0,sea=False,zoff=z0,hole=118); soko(z0-90)
    st=T.xy(34.80283,135.5383); pk=T.xy(34.8096,135.5315)
    town(T,95000,near=560,zoff=z0,pt=1.75,power=1.7,lit=.6,rmax=12000,skip=lambda x,y:math.hypot(x-st[0],y-st[1])<210 or math.hypot(x-pk[0],(y-pk[1]))<620)
    L=[]; R=random.Random(8)
    for t,gm in M.roads({'motorway','trunk','primary','secondary','tertiary','residential','unclassified','service','motorway_link','trunk_link','footway','pedestrian'}):
        big=t['highway'] in('motorway','trunk','primary','secondary'); ft=t['highway'] in('footway','pedestrian')
        for p,q in zip(gm,gm[1:]):
            d=math.dist(p,q)
            for _ in range(int(d/(15 if big else 34 if ft else 27)+R.random())):
                u=R.random(); x,y=p[0]+(q[0]-p[0])*u+R.uniform(-5,5),p[1]+(q[1]-p[1])*u+R.uniform(-5,5)
                if math.hypot(x,y)>95 and not(abs(y)<45 and abs(x)<300): L.append((x,y,T.alt(x,y)+z0+7,R.choice([1,1,4,4]) if ft else R.choice([0,4,4])))
    bulbs('kinjo',L,bmats(1.5),1.2)
    # 万博公園の夜桜（上空からは桃色の灯りの帯に見える）
    Q=[]; pk2=led('sk_far',(1,.34,.52),2.6); pk3=led('sk_far2',(1,.66,.72),2.2)
    for _ in range(5200):
        a,q=R.uniform(0,6.28),math.sqrt(R.random())*600; x,y=pk[0]+q*math.cos(a),pk[1]+q*math.sin(a)*.8
        if math.hypot(x,y)>125 and math.sin(x*.021+math.sin(y*.013)*2)*math.cos(y*.024)>.05 and not(y<0 and abs(x)<26): Q.append((x,y,T.alt(x,y)+z0+6,R.choice([0,0,1])))
    bulbs('yozakura',Q,[pk2,pk3],4.2)
    # スタジアム（遠景用）
    x,y=st; z=T.alt(x,y)+z0; an=math.radians(205-m.RT); B=MB(place(x,y,z,-an)); wh=mat('stw',(.8,.81,.83),.5,emit=(.72,.82,1),es=.35); o=lambda a,b,c,h:[(a-c,-b,h),(a,-b+c,h),(a,b-c,h),(a-c,b,h),(-a+c,b,h),(-a,b-c,h),(-a,-b+c,h),(-a+c,-b,h)]; I,O,U=o(60,44,12,36),o(110,92,38,38),o(108,90,38,0); [B.add(p+q,[(i,(i+1)%8,(i+1)%8+8,i+8) for i in range(8)],mm) for p,q,mm in((O,I,wh),(U,O,led('stc',(1,.62,.30),1.2)),(I,o(56,38,9,2),mat('sts',(.05,.12,.5),.8,emit=(.1,.25,1),es=.7)))]; B.add(o(58,40,10,2),[tuple(range(8))],mat('stp',(.06,.3,.05),.8,emit=(.08,.42,.06),es=1.4)); B.done('stfar')
