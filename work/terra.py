"長崎の本物の地形（国土地理院の標高）に、斜面の家と街明かりを乗せる"
from wa import *
import numpy as np,lib
_D=np.load(ROOT+'/osm/na_dem.npz'); _A=_D['a'].astype(np.float32); _Z=int(_D['z']); _X0=int(_D['x0'])*256; _Y0=int(_D['y0'])*256
AN=[(32.790,129.862,800,.8,14),(32.775,129.8635,800,1,16),(32.763,129.866,700,1.1,18),(32.7527,129.8715,520,1.2,26),(32.7465,129.8785,520,1.5,28),(32.7425,129.8745,420,1.1,24),(32.7515,129.891,700,.9,12),(32.7375,129.881,650,.9,10),(32.7335,129.8685,480,.8,12),(32.726,129.8635,520,.6,10),(32.718,129.857,480,.5,12),(32.7455,129.8565,480,.8,14),(32.757,129.8575,650,.8,13),(32.735,129.8505,420,.45,14),(32.7245,129.8415,420,.4,12),(32.7645,129.8815,650,.7,9),(32.7575,129.881,520,.7,9)]
class Terra:
    def __init__(s,lat,lon,rot): s.la,s.lo,s.r=lat,lon,math.radians(rot); s.kx=111320*math.cos(math.radians(lat))
    def ll(s,x,y): c,q=math.cos(s.r),math.sin(s.r); return s.la+(-x*q+y*c)/110950,s.lo+(x*c+y*q)/s.kx
    def xy(s,la,lo): E,N=(lo-s.lo)*s.kx,(la-s.la)*110950; c,q=math.cos(s.r),math.sin(s.r); return E*c-N*q,E*q+N*c
    def alts(s,x,y):
        la,lo=s.ll(np.asarray(x,float),np.asarray(y,float)) if False else (s.la+(-np.asarray(x)*math.sin(s.r)+np.asarray(y)*math.cos(s.r))/110950,s.lo+(np.asarray(x)*math.cos(s.r)+np.asarray(y)*math.sin(s.r))/s.kx)
        px=(lo+180)/360*2**_Z*256-_X0-.5; t=np.radians(la); py=(1-np.log(np.tan(t)+1/np.cos(t))/np.pi)/2*2**_Z*256-_Y0-.5
        px=np.clip(px,0,_A.shape[1]-2.001); py=np.clip(py,0,_A.shape[0]-2.001); i,j=px.astype(int),py.astype(int); u,v=px-i,py-j
        return (_A[j,i]*(1-u)+_A[j,i+1]*u)*(1-v)+(_A[j+1,i]*(1-u)+_A[j+1,i+1]*u)*v
    def alt(s,x,y): return float(s.alts(np.array([x]),np.array([y]))[0])
def land(T,R=9000,st=45,cy=0,mats=None,sea=True,zoff=0,hole=0):
    n=int(2*R/st)+1; g=np.linspace(-R,R,n); X,Y=np.meshgrid(g,g+cy); Z=T.alts(X,Y); Z=np.where(Z<.4,-6,Z)+zoff
    if hole: Z=np.where(np.hypot(X,Y)<hole,np.minimum(Z,zoff-3),Z)
    vs=np.stack([X,Y,Z],-1).reshape(-1,3); i=np.arange((n-1)*(n-1)).reshape(n-1,n-1); a=(np.arange(n-1)[:,None]*n+np.arange(n-1)[None,:]).ravel(); F=np.stack([a,a+1,a+n+1,a+n],1); me=bpy.data.meshes.new('land'); me.from_pydata(vs.tolist(),[],F.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.materials.append(mats or forest('yama_n',(.012,.016,.012),(.045,.050,.030),.018,14)); me.update(); lib.link(bpy.data.objects.new('land',me))
    if sea: poly_flat('umi',[(-60000,-60000),(60000,-60000),(60000,60000),(-60000,60000)],zoff+.05,water('umi',.03,.22,(.006,.014,.026),.13))
def houses(L,mats,rm,name='town',gable=True):
    "L=(x,y,w,d,角度,地面z,高さ,種)。窓は地面からの高さで割り付ける"
    vs=[];fs=[];uv=[];bid=[];mi=[]; nm=len(mats)
    for x,y,w,d,an,z,h,sd in L:
        c,s_=math.cos(an)/2,math.sin(an)/2; p=[(x-c*w+s_*d,y-s_*w-c*d),(x+c*w+s_*d,y+s_*w-c*d),(x+c*w-s_*d,y+s_*w+c*d),(x-c*w-s_*d,y-s_*w+c*d)]; b=len(vs); vs+=[(q[0],q[1],z-6) for q in p]+[(q[0],q[1],z+h) for q in p]; r=(sd*7919%99991)/9999.; u=0; k=sd%nm
        for j in range(4):
            q=(j+1)%4; l=w if j%2==0 else d; fs.append((b+j,b+q,b+4+q,b+4+j)); uv+=[(u,-6),(u+l,-6),(u+l,h),(u,h)]; u+=l; bid.append(r); mi.append(k)
        if gable and h<=9.5:
            rz=z+h+min(w,d)*.30; m0=((p[0][0]+p[3][0])/2,(p[0][1]+p[3][1])/2,rz); m1=((p[1][0]+p[2][0])/2,(p[1][1]+p[2][1])/2,rz); vs+=[m0,m1]
            for f in((b+4,b+5,b+9,b+8),(b+6,b+7,b+8,b+9),(b+5,b+6,b+9),(b+7,b+4,b+8)): fs.append(f); uv+=[(0,0)]*len(f); bid.append(r); mi.append(nm)
        else: fs.append((b+4,b+5,b+6,b+7)); uv+=[(0,0)]*4; bid.append(r); mi.append(nm)
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); l=me.uv_layers.new(name='UV'); l.data.foreach_set('uv',[c for q in uv for c in q]); a=me.attributes.new('bid','FLOAT','FACE'); a.data.foreach_set('value',bid)
    for m in list(mats)+[rm]: me.materials.append(m)
    me.polygons.foreach_set('material_index',mi); me.update(); return lib.link(bpy.data.objects.new(name,me))
def coast(T,cam=(0,0),near=0,rmax=8000,zoff=0,pt=1.,st=34,seed=2):
    R=random.Random(seed); L=[]
    for e in json.load(open(ROOT+'/osm/na_wide_coast.json'))['elements']:
        g=[T.xy(p['lat'],p['lon']) for p in e.get('geometry',[])]
        for a,b in zip(g,g[1:]):
            l=math.dist(a,b); 
            for _ in range(int(l/st+R.random())):
                t=R.random(); x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t; D=math.hypot(x-cam[0],y-cam[1]); la,lo=T.ll(x,y)
                if near<D<rmax and 32.715<la<32.768 and 129.848<lo<129.885: L.append((x,y,zoff+R.uniform(7,12),R.choice([0,0,4,4,4]),pt*(.8+D/2600)))
    return L
def town(T,N=42000,cam=(0,0,0),near=0,skip=None,zoff=0,seed=5,rmax=9500,pt=1.,lit=.66,big=1.,power=2.4,road=True,glow=1.7,shop=.35):
    R=np.random.default_rng(seed); r_=random.Random(seed); W=np.array([a[3]*a[2]**1.6 for a in AN]); W/=W.sum(); k=R.choice(len(AN),N*3,p=W); P=np.array([T.xy(a[0],a[1]) for a in AN]); sg=np.array([a[2] for a in AN]); q=P[k]+R.normal(0,1,(N*3,2))*sg[k][:,None]
    z=T.alts(q[:,0],q[:,1]); gx=(T.alts(q[:,0]+12,q[:,1])-T.alts(q[:,0]-12,q[:,1]))/24; gy=(T.alts(q[:,0],q[:,1]+12)-T.alts(q[:,0],q[:,1]-12))/24; sl=np.hypot(gx,gy); ds=np.hypot(q[:,0]-cam[0],q[:,1]-cam[1])
    sea=np.minimum.reduce([T.alts(q[:,0]+a*26,q[:,1]+b*26) for a,b in((1,0),(-1,0),(0,1),(0,-1))])
    ok=(z>1.2)&(sea>.2)&(z<230)&(sl<.62)&(R.random(N*3)<np.exp(-z/115))&(ds<rmax)&(ds>near); I=np.where(ok)[0][:N]; bl=[]; pts=[]
    for i in I:
        x,y=q[i]; 
        if skip and skip(x,y): continue
        flat=z[i]<14; D=ds[i]; mh=AN[k[i]][4]; h=(r_.choice([6,7,9,mh*.7,mh,mh*1.5]) if flat else r_.choice([6,6,7,7,8,10])); w=(r_.uniform(9,24) if flat else r_.uniform(8,14))*(1+D/14000); d=w*r_.uniform(.7,1.2); an=math.atan2(gy[i],gx[i])+math.pi/2 if sl[i]>.05 else T.r+r_.choice([0,.25,1.1]); c,s_=math.cos(an)/2,math.sin(an)/2
        zz=float(z[i])+zoff; bl.append((x,y,w,d,an,zz,h*big,int(i)*37+3))
        if r_.random()<.62: pts.append((x+r_.uniform(-14,14),y+r_.uniform(-14,14),zz+r_.uniform(4,h+3),r_.choice([0,0,4,4,4,4,0,2] if not flat else [0,0,4,4,4,2,4,1,0,3]),pt*(.55+D/3300)*r_.uniform(.7,1.25)))
    fc=[facade('tf1',lit=lit,power=power,shop=shop,warm=(1,.52,.20),coolf=.10,cell=(2.8,3.2),pal=[(.40,.37,.34),(.30,.29,.29),(.50,.47,.43)]),facade('tf2',lit=lit,power=power,shop=shop,warm=(1,.62,.30),coolf=.25,cell=(3.2,3.6),pal=[(.36,.35,.36),(.46,.45,.45)])]; houses(bl,fc,hmat('trf',(.075,.072,.078)))
    if road:
        try: o=OSM.__new__(OSM); o.d=json.load(open(ROOT+'/osm/na_wide_road.json'))['elements']
        except Exception: o=None
        if o:
            for e in o.d:
                g=[T.xy(p['lat'],p['lon']) for p in e.get('geometry',[])]; hw=e['tags'].get('highway'); st=46 if hw in('trunk','primary','motorway') else 62; tn=e['tags'].get('tunnel')
                if tn: continue
                for a,b in zip(g,g[1:]):
                    L=math.dist(a,b)
                    for _ in range(int(L/st+r_.random())):
                        t=r_.random(); x,y=a[0]+(b[0]-a[0])*t+r_.uniform(-7,7),a[1]+(b[1]-a[1])*t+r_.uniform(-7,7); D=math.hypot(x-cam[0],y-cam[1])
                        if near<D<rmax and not(skip and skip(x,y)): pts.append((x,y,max(0,T.alt(x,y))+zoff+8,r_.choice([0,0,4]),pt*(.7+D/2900)))
    pts+=coast(T,cam,near,rmax,zoff,pt*1.25); BM=bmats(glow); vs=[];fs=[];mi=[]
    for x,y,zz,m,r in pts: n=len(vs); vs+=[(x+r*a,y+r*b,zz+r*c) for a,b,c in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; fs+=[(n+4,n,n+2),(n+4,n+2,n+1),(n+4,n+1,n+3),(n+4,n+3,n),(n+5,n+2,n),(n+5,n+1,n+2),(n+5,n+3,n+1),(n+5,n,n+3)]; mi+=[m]*8
    o=meshobj('hi',vs,fs,BM); o.data.polygons.foreach_set('material_index',mi); print('town',len(bl),'pts',len(pts),flush=True)
def megami(T,zoff=0,seg=1.,la=(32.7213,129.8461),lb=(32.7178,129.8543)):
    "女神大橋：主塔170m・中央径間480mの斜張橋。白いライトアップ"
    a,b=V((*T.xy(*la),0)),V((*T.xy(*lb),0)); L=(b-a).length; d=(b-a)/L; an=math.atan2(d.y,d.x); mid=(a+b)/2; M_=Matrix.Translation((mid.x,mid.y,zoff))@Matrix.Rotation(an,4,'Z'); B=MB(M_); wt=led('mgw',(.86,.93,1),1.5); w2=led('mgc',(.80,.90,1),2.0); dk=mat('mgd',(.30,.31,.33),.5); DZ=66
    B.box((0,0,DZ),(1290,17,2.6),dk); [B.box((0,u*8.7,DZ+1.9),(1290,.3,1.2),wt) for u in(-1,1)]
    for u in(-1,1):
        x=u*240
        for s_ in(-1,1): B.beam((x,s_*13,0),(x,s_*10.5,DZ-2),6.5,5.5,wt); B.beam((x,s_*10.5,DZ-2),(x,s_*4.2,DZ+58),5.,4.6,wt); B.beam((x,s_*4.2,DZ+58),(x,s_*4.2,170),4.2,4.,wt)
        for z in(30,DZ-5,DZ+58,DZ+80,165): B.box((x,0,z),(4.2,22 if z<DZ else 10,4),wt)
        for i in range(1,17):
            for k in(-1,1):
                for s_ in(-1,1): B.beam((x,s_*4.2,DZ+62+i*2.4),(x+k*i*13.6,s_*8.2,DZ+1.5),.42*seg,.42*seg,w2)
    for i in range(-11,12):
        if abs(i*55)>250: B.box((i*55,0,DZ/2),(4,12,DZ),dk)
    B.done('megami'); P=[]; 
    for i in range(-32,33): p=M_@V((i*20,0,DZ+9)); P.append((p.x,p.y,p.z,4))
    bulbs('mgl',P,bmats(1.5),1.3*seg); 
    for u in(-1,1): p=M_@V((u*240,0,171)); bulbs('mgt',[(p.x,p.y,p.z+2,1)],bmats(3),1.8*seg)
    return M_
