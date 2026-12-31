"長崎の町なみの部品：ランタン・洋館・ビル街・路面電車"
from wa import *
import lib,wa,sys
def palN():
    pal(); m=sys.modules['__main__']; [globals().__setitem__(k,getattr(m,k)) for k in 'WD WL WP TL TLR BK GD SG_ VR HI GLOWW GLOWS ST BM_'.split() if hasattr(m,k)]
def sky_n(k=1.): world(top=(.007*k,.020*k,.092*k),hor=(.17*k,.085*k,.125*k)); 
HZN=(.095,.058,.095)
def lamps(L,m,s=.34,tassel=True,cap=None,ribs=True):
    "丸いランタンをまとめて1メッシュに。L=(x,y,z)"
    B=MB(); c=cap or mat('lcap',(.50,.03,.02),.45); t=mat('fusa',(.62,.04,.02),.7,emit=(1,.08,.03),es=.25); n=14; pr=[(-.86,.36),(-.62,.72),(-.30,.95),(0,1.),(.30,.95),(.62,.72),(.86,.36)]
    for p in L:
        x,y,z=p[:3]; r=s*(p[3] if len(p)>3 else 1); vs=[(x+r*q*math.cos(i*6.28319/n)*(1.02 if ribs and i%2 else 1),y+r*q*math.sin(i*6.28319/n)*(1.02 if ribs and i%2 else 1),z+r*.92*h) for h,q in pr for i in range(n)]; B.add(vs,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(6) for i in range(n)],m)
        for u in(-1,1): B.pole((x,y,z+u*r*.79),(x,y,z+u*r*.92),r*.38,c,None,10)
        if tassel: B.pole((x,y,z-r*.92),(x,y,z-r*1.75),r*.05,t,r*.13,6)
    return B.done('lamps',smooth=True)
def strings(a,b,n,sag,m,s=.34,wire=True,tassel=True):
    a,b=V(a),V(b); L=[]; W=[]
    for i in range(n+1): t=i/n; p=a.lerp(b,t)-V((0,0,sag*4*t*(1-t))); W.append(p); L.append((p.x,p.y,p.z-s*1.05))
    if wire: B=MB(); B.pipe(W,.012,mat('wire',(.02,.02,.02),.6),4); B.done('wire')
    return L
def gable(B,w,d,z,h,m,over=.6,wood=None):
    "切妻。棟はY方向。Bの原点中心"
    for s in(-1,1): B.add([(0,-d/2-over,z+h),(0,d/2+over,z+h),(s*(w/2+over),d/2+over,z-over*h/(w/2)),(s*(w/2+over),-d/2-over,z-over*h/(w/2))],[(0,1,2,3) if s<0 else (3,2,1,0)],m)
    for y in(-d/2,d/2): B.add([(-w/2,y,z),(w/2,y,z),(0,y,z+h)],[(0,1,2) if y<0 else (2,1,0)],wood or m)
def hip(B,w,d,z,h,m,over=.7,rid=None,ribs=True,rm=None):
    a0,b0=w/2+over,d/2+over; k=min(a0,b0); a1,b1=(max(.05,a0-k),.05) if a0>b0 else (.05,max(.05,b0-k)); return eave(B,a0,b0,z,a1,b1,z+h,0,m,rm or TLR,pitch=.42,th=.14,sag=.0,nu=6,nt=2,rw=.055)
def shutter(B,x,y,z,w,h,m,g,fr,an=0,open_=True):
    "上げ下げ窓とよろい戸。壁は -Y 向き"
    R=lambda a,b,c:(x+a*math.cos(an)-b*math.sin(an),y+a*math.sin(an)+b*math.cos(an),c); B.box(R(0,-.03,z),(w,.06,h),g,an); B.box(R(0,-.07,z),(.05,.05,h),fr,an); B.box(R(0,-.07,z),(w,.05,.05),fr,an)
    for u in(-1,1): B.box(R(u*(w/2+.05),-.07,z),(.09,.10,h+.16),fr,an); B.box(R(u*(w*.75+.12),-.09,z),(w*.48,.05,h),m,an); [B.box(R(u*(w*.75+.12),-.12,z-h/2+(q+.5)*h/12),(w*.40,.02,.03),m,an) for q in range(12)]
    for u in(-1,1): B.box(R(0,-.08,z+u*(h/2+.06)),(w+.28,.12,.11),fr,an)
def cityrow(y0,y1,xw,seed=0,hs=(10,13,16,20,26),signs=True,F=None,dep=14,names=()):
    "通り両脇のビル。Y方向の通り"
    F=F or [facade('n1',lit=.72,power=1.9,shop=1.7,warm=(1,.70,.38)),facade('n2',lit=.68,power=1.8,cell=(3.2,3.6),glassy=.5,shop=1.7,pal=[(.36,.33,.30),(.22,.21,.22),(.46,.43,.38),(.30,.16,.11)])]; bl=[]; R=random.Random(seed); K=[]
    for u in(-1,1):
        y=y0
        while y<y1:
            w=R.uniform(7,13); h=R.choice(hs); x=sorted((u*xw,u*(xw+dep))); bl.append(({'height':str(h)},[(x[0],y),(x[1],y),(x[1],y+w),(x[0],y+w)],int(y*13)*37+u+seed)); K.append((u,y,w,h)); y+=w+.15
    buildings(bl,F,mat('roof',(.12,.12,.125),.8)); 
    if signs and names:
        for i,(u,y,w,h) in enumerate(K):
            if i%2 or y<y0+4: continue
            t=names[i//2%len(names)]; z=min(h-2.5,R.uniform(5.5,8.5)); c=R.choice([(.50,.02,.02),(.55,.18,.01),(.02,.16,.09),(.03,.06,.30),(.42,.02,.14),(.50,.36,.05)]); hh=.55+len(t)*.62; B=MB(place(u*(xw-.55),y+.6,z)); B.box((0,0,0),(.86,.26,hh),mat(f'ks{seed}{i}',c,.4,emit=c,es=2.0)); B.box((0,.02,0),(.96,.22,hh+.1),BK); B.box((u*.5,0,hh*.3),(.4,.05,.05),BK); B.done('kb'); text(t,.56,(u*(xw-.55),y+.6-.145,z),led('ktn',(1,.95,.86),5.5),depth=.008,vertical=len(t)>1,font=SERIF)
    return K
def tram(loc,rz=0,body=(.86,.80,.62),low=(.035,.17,.10),dest='新地中華街',num='1',tail=False,riders=()):
    "路面電車。長さ11.4m。前は +X"
    root=empty('tram',loc); root.rotation_euler.z=rz; B=MB(); b1=mat(f'tb{body}',body,.30,coat=.6); b2=mat(f'tl{low}',low,.28,coat=.7); W=1.15; L=5.7; gl=led('tglow',(1,.80,.50),2.6); rf=mat('troof',(.32,.33,.33),.5); blk=mat('tblk',(.02,.02,.022),.5); fr=mat('tfr',(.62,.60,.54),.4)
    def ring(z,k=0.): # 角の丸い平面形
        P=[]; 
        for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
            for j in range(6): a=math.radians(a0+j*18); P.append((sx*(L-.55)+(.55-k)*math.cos(a),sy*(W-.42)+(.42-k)*math.sin(a),z))
        return P
    def band(z0,z1,m,k0=0,k1=0): a,b=ring(z0,k0),ring(z1,k1); n=len(a); B.add(a+b,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m)
    band(.38,.62,blk,.06,.03); band(.62,1.42,b2); band(1.42,1.50,fr,-.015,-.015); band(2.52,3.02,b1); band(3.02,3.22,rf,0,.22); B.add(ring(3.22,.22),[tuple(range(24))],rf); band(1.50,1.62,b1,.02,.02)
    for y in(-1,1):
        for i in range(10): x=-L+.75+i*(2*L-1.5)/9; B.box((x,y*W,2.02),(.13,.05,1.04),b1)
        B.box((0,y*(W+.002),2.30),(2*L-1.6,.03,.05),b1); B.box((L-1.7,y*(W+.01),1.62),(1.0,.03,1.95),b1); B.box((L-1.7,y*(W+.02),1.85),(.78,.03,1.25),gl)
    B.box((0,0,.62),(2*L-.3,2*W-.14,.05),mat('yuka_t',(.10,.07,.05),.6)); B.box((0,0,2.96),(2*L-.4,2*W-.2,.04),mat('tenjo_t',(.80,.76,.66),.6)); [B.box((0,y,2.92),(2*L-1.4,.16,.03),led('tlamp',(1,.84,.60),7)) for y in(-.5,.5)]
    for y in(-1,1):
        B.box((-.5,y*(W-.13),1.62),(2*L-3.6,.10,.42),mat('seki',(.05,.16,.10),.8)); B.box((-.5,y*(W-.32),1.16),(2*L-3.6,.42,.14),mat('seki',(.05,.16,.10),.8)); B.box((0,y*.62,2.52),(2*L-1.8,.022,.022),mat('tpipe',(.7,.7,.7),.25,.9))
        for i in range(int((2*L-2.2)/.36)+1): B.box((-L+1.1+i*.36,y*.62,2.44),(.014,.012,.14),fr); B.box((-L+1.1+i*.36,y*.62,2.35),(.09,.016,.06),fr)
    if riders:
        for nm,x,y,rz_,fr_ in riders:
            h=human.Human(nm); h.root.location=(x,y,.62); h.root.rotation_euler.z=rz_; h.up(); h.pose_from('m_idle_neutral_01' if 'Male' in nm and 'Female' not in nm or 'Business_Male' in nm else 'f_idle_neutral_01',fr_); h.root.parent=root
    for u in(-1,1):
        for y in(-.98,-.36,.36,.98): B.box((u*(L-.02),y,2.02),(.07,.10,1.04),b1)
        B.box((u*(L+.03),0,2.78),(.10,1.15,.34),blk); B.box((u*(L+.05),.42*u*0-.0,1.02),(.10,.42,.30),b1)
        for y in(-.66,.66): B.pole((u*(L-.02),y,1.05),(u*(L+.07),y,1.05),.115,led('thead',(1,.95,.82),26) if (u>0)!=tail else led('ttail',(1,.03,.01),12),None,14)
        B.box((u*(L+.10),0,.50),(.16,1.9,.16),blk)
    B.box((0,0,3.36),(2.2,1.3,.26),rf); B.beam((0,0,3.5),(-1.0,0,4.35),.05,.05,blk); B.beam((-1.0,0,4.35),(.1,0,5.2),.05,.05,blk); B.box((.1,0,5.22),(.10,1.3,.05),blk)
    for x in(-2.6,-1.4,1.4,2.6):
        for y in(-.62,.62): B.pole((x,y-.06,.33),(x,y+.06,.33),.33,blk,None,16)
    B.done('tram',parent=root)
    for u in(-1,1): text(dest,.21,(u*(L+.085),0,2.78),led('tdest',(1,.80,.35),7),(math.pi/2,0,u*math.pi/2),.004,parent=root); text(num,.27,(u*(L+.105),0,1.02),mat('tn',(.03,.03,.03),.5),(math.pi/2,0,u*math.pi/2),.004,parent=root)
    for x in(-3.6,0,3.6): q=point((x,0,2.75),46,(1,.78,.48),.3); q.parent=root; q.visible_glossy=False
    h=spot((0,0,0),(1,0,0),900,(1,.92,.76),1.0) if not tail else None
    if h: h.parent=root; h.location=(L+.3,0,1.05); h.rotation_euler=(V((1,0,-.12))).to_track_quat('-Z','Y').to_euler()
    return root
def rails(xs,y0,y1,z=.012):
    m=mat('rail',(.55,.55,.56),.22,.95); g=mat('railg',(.02,.02,.02),.7); B=MB()
    for x in xs:
        for u in(-.7175,.7175): B.box((x+u,(y0+y1)/2,z),(.07,y1-y0,.012),m); B.box((x+u-.06*(1 if u>0 else -1),(y0+y1)/2,z-.004),(.05,y1-y0,.006),g)
    B.done('rails')
def palm(loc,h=5,seed=0,light=None):
    R=random.Random(seed); B=MB(); P=[V(loc)+V((.05*h*math.sin(i*.4+seed),0,h*i/7)) for i in range(8)]; tr=woodmat('shuro',(.05,.035,.022),(.16,.11,.07),.9,(8,8,3)); [B.pole(P[i],P[i+1],.13-.008*i,tr,.125-.008*i,9,False) for i in range(7)]; B.done('ptr'); vs=[];fs=[]
    for k in range(34):
        a=R.uniform(0,6.28); e=R.uniform(-.55,1.1); L=R.uniform(1.1,1.7); K=[]; d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))
        for j in range(5): t=j/4; K.append(P[-1]+d*L*t-V((0,0,.55*L*t*t)))
        c=K[2]
        for j in range(15): # 扇形の葉
            b=(j/14-.5)*2.4; s=d.cross(V((0,0,1))).normalized(); q=(d*math.cos(b)+s*math.sin(b)).normalized()*L*.62; w=d*.022; n=len(vs); tip=c+q-V((0,0,.22*L*abs(math.sin(b)))); vs+=[tuple(c-w),tuple(c+w),tuple(tip)]; fs.append((n,n+1,n+2))
        n=len(vs); vs+=[tuple(P[-1]-V((0,0,.02))),tuple(P[-1]+V((0,0,.02))),tuple(c)]; fs.append((n,n+1,n+2))
    meshobj('pleaf',vs,fs,mat('shurol',(.05,.10,.03),.55))
    if light: spot((loc[0]+light[0],loc[1]+light[1],loc[2]+.3),(loc[0],loc[1],loc[2]+h),light[2],(1,.78,.46),1.4)
def hills(T=None,mt=None): pass
