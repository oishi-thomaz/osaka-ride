"和風建築の部品：反り屋根・垂木・塔・町家・鳥居・紅葉・竹・行灯"
from common import *
SERIF='/usr/share/fonts/opentype/noto/NotoSerifCJK-Black.ttc'
if not os.path.exists(SERIF): SERIF=FONT
class MB:
    "たくさんの部材を1つのメッシュにまとめる。Tで置き場所を決める"
    def __init__(s,T=None): s.v=[];s.f=[];s.mi=[];s.ms=[];s.T=T or Matrix(); s.uv={}
    def m(s,x):
        if x not in s.ms: s.ms.append(x)
        return s.ms.index(x)
    def add(s,vs,fs,m,uv=None):
        n=len(s.v); s.v+=[tuple(s.T@V(p)) for p in vs]; k=s.m(m)
        for i,f in enumerate(fs):
            if uv: s.uv[len(s.f)]=uv[i]
            s.f.append(tuple(a+n for a in f)); s.mi.append(k)
    def box(s,c,d,m,rz=0,rx=0,ry=0):
        x,y,z=[q/2 for q in d]; R=Euler((rx,ry,rz)).to_matrix(); c=V(c)
        s.add([c+R@V((a*x,b*y,e*z)) for e in(-1,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    def beam(s,a,b,w,h,m):
        "aからbへの角材"
        a,b=V(a),V(b); d=(b-a); L=d.length; d/=L; u=V((0,0,1)) if abs(d.z)<.95 else V((0,1,0)); r=d.cross(u).normalized(); u=r.cross(d); s.add([p+r*(i*w/2)+u*(j*h/2) for p in(a,b) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m)
    def pole(s,a,b,r,m,r2=None,n=10,cap=True):
        a,b=V(a),V(b); q=(b-a).to_track_quat('Z','Y'); r2=r if r2 is None else r2; vs=[p+q@V((R*math.cos(6.28319*i/n),R*math.sin(6.28319*i/n),0)) for p,R in((a,r),(b,r2)) for i in range(n)]
        s.add(vs,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+([tuple(range(n-1,-1,-1)),tuple(range(n,2*n))] if cap else []),m)
    def pipe(s,P,r,m,n=6):
        for a,b in zip(P,P[1:]): s.pole(a,b,r,m,None,n,False)
    def grid(s,P,nu,nt,m,flip=False):
        "P(i,j)→点 の面"
        vs=[P(i,j) for j in range(nt+1) for i in range(nu+1)]; w=nu+1
        fs=[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(nt) for i in range(nu)]; s.add(vs,[f[::-1] for f in fs] if flip else fs,m)
    def done(s,name='mb',parent=None,smooth=False):
        o=meshobj(name,s.v,s.f,None,parent)
        for m in s.ms: o.data.materials.append(m)
        o.data.polygons.foreach_set('material_index',s.mi)
        if s.uv:
            u=o.data.uv_layers.new(name='UV')
            for i,q in s.uv.items():
                for l,c in zip(o.data.polygons[i].loop_indices,q): u.data[l].uv=c
        if smooth: o.data.shade_smooth()
        return o
def place(x=0,y=0,z=0,rz=0): return Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')
def woodmat(name,a,b,rough=.62,sc=(9,9,.9)):
    g=G(name); tc=g.n('ShaderNodeTexCoord'); mp=g.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=sc; g.t.links.new(tc.outputs['Object'],mp.inputs[0]); no=g.n('ShaderNodeTexNoise'); no.inputs['Detail'].default_value=5; g.t.links.new(mp.outputs[0],no.inputs['Vector']); g.set('Base Color',g.mix(g.m2('POWER',no.outputs[0],1.3),a,b)); g.set('Roughness',rough); return finish(g)
def pal():
    global WD,WL,WP,TL,TLR,BK,GD,SG_,VR,HI,GLOWW,GLOWS,ST,BM_
    import __main__
    WD=woodmat('wd',(.018,.010,.006),(.085,.048,.028)); WL=woodmat('wl',(.10,.066,.042),(.30,.21,.135)); WP=mat('shikkui',(.78,.75,.69),.75); TL=mat('kawara',(.075,.080,.092),.38); TLR=mat('kawara2',(.115,.122,.138),.34); BK=mat('sumi',(.012,.011,.010),.5)
    GD=mat('kin',(.95,.58,.14),.26,.9); SG_=mat('tuchi',(.36,.26,.155),.8); VR=mat('shu',(.62,.070,.018),.42,coat=.25); HI=woodmat('hiwada',(.045,.032,.024),(.13,.095,.07),.85,(3,3,3))
    GLOWW=led('akari',(1,.60,.24),3.4); GLOWS=led('shoji',(1,.66,.34),3.2); ST=mat('ishi',(.23,.22,.205),.75); BM_=woodmat('take_',(.10,.07,.03),(.24,.17,.08),.55)
    for k in 'WD WL WP TL TLR BK GD SG_ VR HI GLOWW GLOWS ST BM_'.split(): setattr(__main__,k,globals()[k])
def eave(B,a0,b0,z0,a1,b1,z1,up=.8,m=None,mr=None,pitch=.34,th=.16,bark=False,sag=.35,nu=26,nt=6,ridge=True,rw=.07,fl=3.0):
    "四方に流れる反り屋根。a,b=半幅。0=軒 1=上端。返り値は面の式"
    m=m or TL; mr=mr or TLR
    def P(sd,u,t,dz=0):
        k=t-sag*t*(1-t); h0,d0=(a0,b0) if sd%2==0 else (b0,a0); h1,d1=(a1,b1) if sd%2==0 else (b1,a1); h=h0+(h1-h0)*t; d=d0+(d1-d0)*t; q=abs(u)**fl*(1-t)**1.5; h+=q*0; z=z0+(z1-z0)*k+up*q+dz; x,y=u*h,-d; a=sd*math.pi/2; return V((x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z))
    for sd in range(4):
        B.grid(lambda i,j:P(sd,-1+2*i/nu,j/nt),nu,nt,m)
        B.grid(lambda i,j:P(sd,-1+2*i/nu,0,-th*j),nu,1,HI if bark else mr,True) # 軒先
        h0=a0 if sd%2==0 else b0; h1=a1 if sd%2==0 else b1; a=sd*math.pi/2; ux=V((math.cos(a),math.sin(a),0))
        if not bark:
            n=max(4,int(2*h0/pitch))
            for i in range(n+1):
                x=-h0+i*2*h0/n; tm=1 if abs(x)<=h1 else (h0-abs(x))/(h0-h1+1e-6)
                if tm<.05: continue
                K=[]
                for j in range(5): t=tm*j/4; hh=h0+(h1-h0)*t; K.append(P(sd,max(-1,min(1,x/hh)),t))
                c=[]; 
                for p in K: c+=[p-ux*rw,p+V((0,0,rw*1.35))-ux*rw*.55,p+V((0,0,rw*1.35))+ux*rw*.55,p+ux*rw]
                B.add(c,[(4*j+q,4*j+q+1,4*j+5+q,4*j+4+q) for j in range(4) for q in range(3)]+[(3,2,1,0)],mr)
        if ridge:
            R_=[P(sd,1,t/6,.10) for t in range(7)]; B.pipe(R_,.13 if not bark else .1,mr if not bark else m,8)
            if not bark: p=P(sd,1,.0,.2); B.box(p,(.26,.26,.36),mr,a+math.pi/4)
    return P
def rafters(B,P,a0,b0,bi,bj,zi,m,step=.36,w=.10,th=.13,soff=None,dz=-.26,two=True):
    "垂木。軒先から壁際まで。bi,bj=壁の半幅"
    for sd in range(4):
        h0=a0 if sd%2==0 else b0; di=bj if sd%2==0 else bi; hi=bi if sd%2==0 else bj; a=sd*math.pi/2; R=lambda x,y,z:V((x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z)); n=int(2*h0*.97/step)
        for i in range(n+1):
            x=-h0*.97+i*2*h0*.97/n; e=P(sd,x/h0,.02,dz); ex=max(0,abs(x)-hi); d0=(b0 if sd%2==0 else a0); y1=-(di+ex*(d0-di)/(h0-hi+1e-6)); q=R(x,y1,zi+(e.z-zi)*ex/(h0-hi+1e-6)); 
            if (q-e).length>.3: B.beam(q,e,w,th,m)
        if soff: B.grid(lambda i,j:(P(sd,-1+2*i/16,.03,dz+.10) if j==0 else R((-1+2*i/16)*hi,-di,zi+.12)),16,1,soff,True)
def bracket(B,a,b,z,h,out,m,m2,n=3,step=1.1):
    "斗栱を段々の出っ張りで表す"
    for k in range(n):
        q=out*(k+1)/n; zz=z+h*(k+.5)/n; t=h/n
        for sd in range(4):
            hw,d=(a,b) if sd%2==0 else (b,a); an=sd*math.pi/2; R=lambda x,y,zq:(x*math.cos(an)-y*math.sin(an),x*math.sin(an)+y*math.cos(an),zq)
            B.box(R(0,-(d+q-.09),zz+t*.32),(2*(hw+q),.18,t*.30),m,an); c=max(2,round(2*hw/step))
            for i in range(c+1): x=-hw+2*hw*i/c; B.box(R(x*(hw+q*.6)/hw,-(d+q*.55),zz-t*.12),(.26,q*1.1,t*.5),m2,an); 
def rail(B,a,b,z,h,m,post=.9,tip=None):
    for sd in range(4):
        hw,d=(a,b) if sd%2==0 else (b,a); an=sd*math.pi/2; R=lambda x,y,zq:(x*math.cos(an)-y*math.sin(an),x*math.sin(an)+y*math.cos(an),zq)
        for k in(.12,.55,1.): B.box(R(0,-d,z+h*k),(2*hw+(.5 if k==1. else 0),.09,.09),m,an)
        n=max(2,round(2*hw/post)); [B.box(R(-hw+2*hw*i/n,-d,z+h/2),(.09,.09,h),m,an) for i in range(n+1)]
def pagoda(loc,rz=0,w=6.3,e=5.9,H1=5.2,hs=(3.35,3.2,3.05,2.9),shr=.93,eshr=.955,m=None,wall_=None,fin=13.,up=.85,pitch=.34,lat=True,n=5,rz_=2.0):
    "五重塔。w=初層の一辺, e=軒の出の先までの半幅"
    B=MB(place(*loc,rz)); m=m or WD; wall_=wall_ or WP; z=0; a=w/2
    B.box((0,0,.45),(w+4,w+4,.9),ST); z=.9
    for k in range(n):
        body=(H1 if k==0 else hs[k-1])-1.55; eh=e*eshr**k
        B.box((0,0,z+body/2),(2*a-.12,2*a-.12,body),wall_)
        for sd in range(4):
            an=sd*math.pi/2; R=lambda x,y,q:(x*math.cos(an)-y*math.sin(an),x*math.sin(an)+y*math.cos(an),q)
            for i in range(4): B.pole(R(-a+2*a*i/3,-a,z),R(-a+2*a*i/3,-a,z+body),.20-.012*k,m)
            for q in(.08,.42,.96): B.box(R(0,-a-.03,z+body*q),(2*a+.3,.2,.24),m,an)
            B.box(R(0,-a-.02,z+body*.52),(2*a/3-.3,.10,body*.86),m,an) # 中央の扉
            B.box(R(0,-a-.08,z+body*.52),(.04,.06,body*.84),BK,an)
            for s in(-1,1): # 連子窓
                B.box(R(s*2*a/3,-a-.01,z+body*.68),(2*a/3-.55,.08,body*.44),BK,an); c=9
                for i in range(c): B.box(R(s*2*a/3-(a/3-.32)+(2*a/3-.64)*i/(c-1),-a-.06,z+body*.68),(.055,.06,body*.44),m,an)
        zt=z+body; bracket(B,a,a,zt,1.15,.95+.1*(4-k)/4,m,WL if m is WD else m,3,2*a/3); ze=zt+1.0
        nxt=a*shr; P=eave(B,eh,eh,ze,nxt*.96+.25,nxt*.96+.25,ze+(rz_ if k<n-1 else rz_*1.7),up,pitch=pitch,th=.22) if k<n-1 else eave(B,eh,eh,ze,.45,.45,ze+rz_*1.75,up,pitch=pitch,th=.22)
        rafters(B,P,eh,eh,a+.9,a+.9,zt+1.25,m,.34,.11,.14,soff=wall_ if wall_ is WP else m)
        for sd in range(4): p=P(sd,1,0,-.62); B.pole(p,p+V((0,0,-.42)),.05,GD,.17,8) # 風鐸
        z=ze+1.30; a=nxt
        if k<n-1: rail(B,a+.62,a+.62,z-.30,.80,m); B.box((0,0,z-.36),(2*a+1.5,2*a+1.5,.14),m); z-=.1
    zt=ze+rz_*1.75; B.box((0,0,zt+.35),(1.25,1.25,.8),TLR); br=mat('sorin',(.16,.15,.115),.35,.85); B.pole((0,0,zt),(0,0,zt+fin),.10,br,.05); o=B.done('pagoda'); z=zt+.9; T=place(*loc,rz); c=T@V((0,0,z))
    L=[(.62,0),(.70,.25),(.35,.55),(.12,.7)]; lathe('fk',[(r,h) for r,h in L],br,axis='Z',seg=24,center=tuple(c),closed=False)
    for i in range(9): zz=1.35+i*(fin*.66-1.35)/9; r=.80-.034*i; lathe('ring',[(r,zz-.07),(r+.04,zz),(r,zz+.07),(r-.10,zz+.07),(r-.10,zz-.07)],br,axis='Z',seg=24,center=tuple(c)); C=MB(T@Matrix.Translation((0,0,z+zz))); [C.box((0,0,0),(2*r,.06,.06),br,k*math.pi/4) for k in range(4)]; C.done('sp')
    zz=fin*.70; C=MB(T@Matrix.Translation((0,0,z+zz))); [C.add([(.06,0,0),(.62,0,.55),(.42,0,1.3),(.06,0,2.0)],[(0,1,2,3)],br) or None for _ in(0,)]
    for k in range(4): C.T=T@Matrix.Translation((0,0,z+zz))@Matrix.Rotation(k*math.pi/2,4,'Z'); C.add([(.06,-.02,0),(.60,-.02,.5),(.38,-.02,1.25),(.06,-.02,1.9),(.06,.02,0),(.60,.02,.5),(.38,.02,1.25),(.06,.02,1.9)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)],br)
    C.done('sui'); 
    for q,r in((fin*.70+2.1,.22),(fin*.70+2.65,.26)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=16,ring_count=10,location=tuple(c+V((0,0,q)))); bpy.context.object.data.materials.append(br); bpy.context.object.data.shade_smooth()
    return o
def irimoya(B,a0,b0,z0,a1,b1,z1,z2,up=.6,bark=False,pitch=.32,gw=None,wood=None,raft=None,over=.75,sag=.35,ridgeh=.55,gold=False,chr=False,wallm=None,th=.18):
    "入母屋屋根。棟は x 方向。z1で切妻に変わり z2 が棟"
    m=HI if bark else TL; mr=HI if bark else TLR; wood=wood or WD; gw=gw or WP; P=eave(B,a0,b0,z0,a1,b1,z1,up,m,mr,pitch,th,bark,sag)
    sl=lambda t:z1+(z2-z1)*(t-.16*t*(1-t)); A=a1+over
    for s in(-1,1):
        Q=lambda i,j:V((s*(-A+2*A*i),s*(-b1*(1-j/6)),sl(j/6)+.02)); B.grid(Q,1,6,m); B.grid(lambda i,j:V((s*(-A+2*A*i),s*(-b1*(1-j/6)),sl(j/6)-.16)),1,6,wood,True)
        if not bark:
            n=int(2*A/pitch)
            for i in range(n+1):
                x=-A+2*A*i/n; c=[]
                for j in range(6): p=V((x,s*(-b1*(1-j/5)),sl(j/5)+.02)); c+=[p-V((.065,0,0)),p+V((-.036,0,.09)),p+V((.036,0,.09)),p+V((.065,0,0))]
                f=[(4*j+q,4*j+q+1,4*j+5+q,4*j+4+q) for j in range(5) for q in range(3)]; B.add(c,f if s>0 else [k[::-1] for k in f],mr)
        # 妻壁
        x=s*(a1-.35); pt=[(x,-b1*(1-j/6),sl(j/6)-.2) for j in range(7)]+[(x,b1*(1-j/6),sl(j/6)-.2) for j in range(5,-1,-1)]; B.add(pt,[tuple(range(len(pt))) if s>0 else tuple(range(len(pt)-1,-1,-1))],gw)
        k=max(3,int(2*b1/.45)); 
        for i in range(1,k): y=-b1+2*b1*i/k; h=sl(1-abs(y)/b1)-z1-.35; 
        [B.box((x+s*.06,-b1+2*b1*i/k,z1+(sl(1-abs(-b1+2*b1*i/k)/b1)-z1-.35)/2),(.07,.07,max(.05,sl(1-abs(-b1+2*b1*i/k)/b1)-z1-.35)),wood) for i in range(1,k)]
        for u in(-1,1): # 破風板
            K=[V((s*(A+.02),u*b1*(1-j/6)*1.03,sl(j/6)-.20)) for j in range(7)]
            for p,q in zip(K,K[1:]): B.beam(p,q,.12,.42,wood); B.beam(p+V((s*.08,0,.20)),q+V((s*.08,0,.20)),.05,.07,GD if gold else mr)
        B.box((s*(A+.10),0,z2-.55),(.12,.55,.75),GD if gold else wood)
        B.box((s*(A+.12),0,z2+ridgeh*.6),(.35,.62,ridgeh*1.7),mr)
    B.box((0,0,z2+ridgeh/2-.05),(2*A,.42,ridgeh),mr); B.pole((-A-.1,0,z2+ridgeh),(A+.1,0,z2+ridgeh),.17,mr,None,8)
    if raft: rafters(B,P,a0,b0,raft[0],raft[1],raft[2],wood,.38,.11,.13,soff=wallm or wood)
    return P
def karahafu(B,cx,y0,z,hw,h,depth,m=None,wood=None,gold=True):
    "唐破風（むくりと反りのある曲線の庇）。正面は -Y"
    m=m or TL; wood=wood or WD; n=24; prof=[(cx+hw*(-1+2*i/n),z+h*(.5+.5*math.cos(math.pi*min(1,abs(-1+2*i/n)*1.12)))+.28*h*max(0,abs(-1+2*i/n)-.82)/.18) for i in range(n+1)]
    B.grid(lambda i,j:V((prof[i][0],y0+depth*j,prof[i][1])),n,1,m); B.grid(lambda i,j:V((prof[i][0],y0+depth*j,prof[i][1]-.2)),n,1,wood,True)
    for (x,q),(x2,q2) in zip(prof,prof[1:]): B.beam((x,y0-.04,q-.16),(x2,y0-.04,q2-.16),.12,.42,wood); B.beam((x,y0-.13,q+.05),(x2,y0-.13,q2+.05),.06,.08,GD if gold else TLR)
    for i in range(1,n): B.beam((prof[i][0],y0,prof[i][1]+.04),(prof[i][0],y0+depth,prof[i][1]+.04),.10,.09,TLR)
    B.box((cx,y0-.18,z+h-.42),(hw*.42,.12,.5),GD if gold else wood); B.box((cx,y0,z+h+.28),(.6,.4,.55),TLR); B.box((cx,y0+depth/2,z+h+.14),(.32,depth,.28),TLR)
def torii(B,w,h,r,m,kasagi=None,black=True,front=-1):
    "明神鳥居。w=柱の間 h=笠木の下まで"
    k=kasagi or BK
    for s in(-1,1): B.pole((s*(w/2+h*.03),0,0),(s*w/2,0,h),r*1.08,m,r*.92,14); B.pole((s*(w/2+h*.03),0,0),(s*(w/2+h*.026),0,h*.14),r*1.22,BK,r*1.18,14)
    B.box((0,0,h*.80),(w+r*5.4,r*1.0,r*1.9),m); n=10; W=w/2+r*5.2
    for i in range(n):
        x0,x1=-W+2*W*i/n,-W+2*W*(i+1)/n; f=lambda x:h+r*.9+abs(x/W)**2.4*h*.05
        B.beam((x0,0,f(x0)),(x1,0,f(x1)),r*1.7,r*1.5,m); B.beam((x0,0,f(x0)+r*1.05),(x1,0,f(x1)+r*1.05),r*2.4,r*.7,k)
def spot(loc,tgt,p,col=(1,.78,.48),size=1.2,blend=.9,r=.4):
    l=bpy.data.lights.new('s','SPOT'); l.energy=p; l.spot_size=size; l.spot_blend=blend; l.color=col; l.shadow_soft_size=r; o=link(bpy.data.objects.new('s',l)); o.location=loc; o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler(); o.visible_glossy=False; return o
MPL=[(.62,.045,.012),(.75,.13,.015),(.80,.25,.02),(.45,.018,.015)]
def leafmat(c,glow_=.0):
    g=G(f'mpl{c}{glow_}'); at=g.n('ShaderNodeObjectInfo'); ge=g.n('ShaderNodeNewGeometry'); r=ge.outputs['Random Per Island']; g.set('Base Color',g.mix(r,tuple(x*.62 for x in c),tuple(min(1,x*1.35+.02) for x in c))); g.set('Roughness',.55); g.set('Transmission Weight',0.); g.set('Subsurface Weight',0.)
    g.set('Emission Color',g.mix(r,tuple(x*.7 for x in c),c)); g.set('Emission Strength',glow_)
    # 葉の透け
    tr=g.n('ShaderNodeBsdfTranslucent'); g.put(tr.inputs[0],(*[min(1,x*1.25) for x in c],1)); return finish(g)
def maple(loc,h=6,seed=0,col=0,n=9000,leaf=.085,spread=.8,up=1.,glow_=.06,light=None,flat=.55):
    "紅葉。枝先に葉を層状につける"
    R=random.Random(seed); o=tree(loc,h,seed,spread=.78,depth=5,trunk=.10+h*.012); me=o[0].data; hi=[v.co.copy() for v in me.vertices if v.co.z>h*.36]; vs=[];fs=[]; ang=[90,40,140,-10,190]
    for i in range(n):
        q=R.choice(hi)+V((R.gauss(0,.30)*h*.17,R.gauss(0,.30)*h*.17,R.gauss(0,.13)*h*.13)); nz=V((R.gauss(0,flat),R.gauss(0,flat),1)).normalized(); a=nz.orthogonal().normalized(); a=Quaternion(nz,R.uniform(0,6.28))@a; b=nz.cross(a); s=leaf*R.uniform(.7,1.3); k=len(vs); P=[]
        for t in(90,54,30,-4,-40,-90,-140,-176,150,126): rr=(1 if t in(90,30,150,-40,-140) else .42) if t!=-90 else .30; P.append(q+a*(s*rr*math.cos(math.radians(t)))+b*(s*rr*math.sin(math.radians(t))))
        P=P[:1]+P[1:]; vs+=[tuple(p) for p in P]; fs.append(tuple(range(k,k+len(P))))
    c=MPL[col%len(MPL)]; l=meshobj('mpl',vs,fs,leafmat(c,glow_)); l.location=loc
    if light: p=V(loc); spot((p.x+light[0],p.y+light[1],p.z+.25),(p.x,p.y,p.z+h*.75),light[2],(1,.70,.38),1.9,1,.3)
    return l
def leaves_ground(x0,x1,y0,y1,z,n,seed=0,col=(0,1,2),s=.055):
    R=random.Random(seed)
    for c in col:
        vs=[];fs=[]
        for i in range(n//len(col)):
            x,y=R.uniform(x0,x1),R.uniform(y0,y1); a=R.uniform(0,6.28); k=len(vs); r=s*R.uniform(.7,1.3)
            for t in(90,54,30,-10,-40,-90,-140,-170,150,126): q=(1 if t in(90,30,150,-40,-140) else .45); vs.append((x+r*q*math.cos(math.radians(t)+a),y+r*q*math.sin(math.radians(t)+a),z+R.uniform(.002,.012)))
            fs.append(tuple(range(k,k+10)))
        meshobj('lg',vs,fs,leafmat(MPL[c],0.02))
def andon(L,h=.42,w=.20,e=4.5,light=26,every=1):
    "足もとの行灯"
    m=led('andon',(1,.56,.20),e); b=MB()
    for i,(x,y,z) in enumerate(L):
        b.box((x,y,z+h*.5),(w,w,h),m); b.box((x,y,z+h+.02),(w*1.18,w*1.18,.035),WD); b.box((x,y,z+.02),(w*1.18,w*1.18,.04),WD)
        for a,c in((-1,-1),(1,-1),(1,1),(-1,1)): b.box((x+a*w*.53,y+c*w*.53,z+h/2),(.018,.018,h),WD)
        if light and i%every==0: q=point((x,y,z+h+.25),light,(1,.58,.25),.12); q.visible_glossy=False
    b.done('andon')
def lantern(loc,s=1.,txt=None,col=(1,.42,.12),e=3.2,rz=0,tc=(.02,.01,.01),red=False,light=0,txts=None):
    "丸い提灯。txtは縦書き"
    c=(1,.05,.02) if red else col; m=led(f'cho{c}{e}',c,e); k=mat('chk',(.012,.010,.010),.5); r=.20*s; prof=[(r*.52,-r*1.5)]
    for i in range(17): t=-1+2*i/16; rr=r*math.sqrt(max(.12,1-(t*.86)**2))*1.0; prof.append((rr*(1.02 if i%2 else .985),t*r*1.45))
    prof.append((r*.52,r*1.5)); root=empty('lt',loc); root.rotation_euler.z=rz; lathe('lt',prof,m,root,axis='Z',seg=28,closed=False)
    for z in(-1.55,1.55): cyl('lk',(0,0,z*r-.03*s),(0,0,z*r+.03*s),r*.56,k,root)
    if txt:
        z=txts or min(r*.95,2.5*r/len(txt)); tm=mat('sumi_t',(.015,.012,.012),.6) if not red else led('ltw',(1,.9,.8),4); text(txt,z,(0,-r*1.01,0),tm,depth=.003,vertical=len(txt)>1,parent=root,font=SERIF)
    if light: q=point((0,0,0),light,(1,.55,.25) if not red else (1,.25,.12),r); q.parent=root; q.data.use_shadow=False; q.visible_glossy=False
    return root
def machiya(B,w,seed=0,h1=2.75,h2=2.55,d=6,col=None,lit=None,style=None,dark=False,ed2=1.25,ed1=1.05):
    "町家1軒。正面は y=0 で -Y 向き、x 0..w。Bの T で置く"
    R=random.Random(seed); st=R.choice(['sudare','mushiko','lat']) if style is None else style; wm=col or R.choice([SG_,WP,SG_,WD]); lit=R.random()<.82 if lit is None else lit; g=GLOWS if lit else BK; W=WD if (dark or R.random()<.75) else WL
    B.box((w/2,d/2,(h1+h2)/2),(w-.02,d,h1+h2),wm); z2=h1+h2
    # 1階：格子と戸口
    dx=R.choice([.12,.72])*w; dw=1.35; B.box((w/2,-.01,h1/2),(w-.04,.05,h1),W)
    for a,b in((.12,dx),(dx+dw,w-.12)):
        if b-a<.5: continue
        B.box(((a+b)/2,-.05,1.42),(b-a,.03,1.75),g); B.box(((a+b)/2,-.10,.40),(b-a,.12,.32),W); B.box(((a+b)/2,-.10,2.34),(b-a+.1,.14,.12),W); n=int((b-a)/.115)
        for i in range(n+1): B.box((a+(b-a)*i/n,-.095,1.42),(.030,.022,1.78),W)
        for q in(.95,1.9): B.box(((a+b)/2,-.115,q),(b-a,.03,.035),W)
        if R.random()<.7: # 犬矢来
            k=int((b-a)/.06)
            for i in range(k+1):
                x=a+(b-a)*i/k; K=[(x,-.40,.02),(x,-.37,.30),(x,-.28,.55),(x,-.13,.72)]
                for p,q in zip(K,K[1:]): B.beam(p,q,.034,.02,BM_)
            for y,z in((-.39,.20),(-.31,.48)): B.beam((a,y,z),(b,y,z),.04,.03,WD)
    B.box((dx+dw/2,-.04,1.05),(dw-.1,.04,2.1),GLOWS if lit and R.random()<.6 else W); n=8
    for i in range(n+1): B.box((dx+.06+(dw-.12)*i/n,-.075,1.05),(.03,.04,2.1),W)
    c=R.choice([(.32,.035,.02),(.03,.045,.11),(.55,.50,.42),(.12,.05,.09)]); nm=mat(f'noren{c}',c,.85,emit=c,es=.10)
    for i in range(4): B.box((dx+dw*(i+.5)/4,-.16,1.86),(dw/4-.02,.012,.62),nm)
    for x in(.06,w-.06): B.box((x,-.08,z2/2),(.13,.16,z2),W)
    # 庇
    ez=h1; ed=ed1; hh=.42; B.grid(lambda i,j:V((-.03+(w+.06)*i,-ed+ed*j,ez+hh*j)),1,1,TL); B.grid(lambda i,j:V((-.03+(w+.06)*i,-ed+ed*j,ez+hh*j-.09)),1,1,W,True); B.box((w/2,-ed,ez-.03),(w+.06,.05,.13),TLR); n=int(w/.27)
    for i in range(n+1): x=w*i/n; B.beam((x,-ed-.02,ez+.045),(x,0,ez+hh+.045),.11,.08,TLR)
    for i in range(int(w/.45)+1): x=min(w-.05,.05+i*.45); B.beam((x,-ed+.05,ez-.10),(x,0,ez+hh-.12),.06,.07,W)
    # 2階
    zb=h1+hh+.06; zh=z2-zb-.28; 
    if st=='sudare':
        B.box((w/2,-.03,zb+zh/2),(w-.5,.05,zh),GLOWW if lit else BK); sm=mat('sudare',(.42,.27,.11),.75,emit=(1,.55,.2),es=.18 if lit else 0)
        n=max(2,round(w/1.8))
        for i in range(n):
            a=.28+(w-.56)*i/n; q=(w-.56)/n-.08; L=R.uniform(.55,.92)*zh; k=int(L/.045)
            for j in range(k): B.box((a+q/2,-.20,zb+zh-.02-j*.045),(q,.014,.030),sm)
            for x in(a+q*.2,a+q*.8): B.box((x,-.212,zb+zh-L/2),(.015,.012,L),WD)
        rail_h=.62; B.box((w/2,-.36,zb+rail_h),(w-.3,.07,.06),W); B.box((w/2,-.36,zb+.06),(w-.3,.07,.06),W)
        for i in range(int(w/.16)): B.box((.18+i*.16,-.36,zb+rail_h/2),(.03,.03,rail_h),W)
    elif st=='mushiko':
        k=int((w-1.1)/.15)
        B.box((w/2,-.02,zb+zh*.5),(w-1.0,.04,zh*.62),GLOWW if lit else BK)
        for i in range(k+1): B.box((.55+i*.15,-.055,zb+zh*.5),(.07,.07,zh*.62),wm)
    else:
        B.box((w/2,-.02,zb+zh*.5),(w-.6,.04,zh*.8),g); n=int((w-.6)/.10)
        for i in range(n+1): B.box((.3+(w-.6)*i/n,-.07,zb+zh*.5),(.035,.05,zh*.82),W)
        for q in(.1,.5,.9): B.box((w/2,-.075,zb+zh*q),(w-.55,.05,.06),W)
    # 大屋根
    ed=ed2; hh=d*.5*.50; rz=z2-.10; rd=d/2; Q=lambda i,j:V((-.10+(w+.2)*i,-ed+(ed+rd)*j/4,rz+(hh+.6)*(j/4)*(1-.10*(1-j/4)))); B.grid(Q,1,4,TL); B.grid(lambda i,j:Q(i,j)-V((0,0,.12)),1,4,W,True); B.box((w/2,-ed,rz-.05),(w+.2,.06,.16),TLR); n=int(w/.27)
    for i in range(n+1):
        x=(w)*i/n
        for j in range(4): B.beam(V((x,0,.045))+V((0,Q(0,j).y,Q(0,j).z)),V((x,0,.045))+V((0,Q(0,j+1).y,Q(0,j+1).z)),.11,.08,TLR)
    B.box((w/2,rd,rz+hh+.75),(w+.25,.36,.45),TLR); B.grid(lambda i,j:V((-.10+(w+.2)*(1-i),d+.8-(d+.8-rd)*j,rz-.05+(hh+.65)*j)),1,1,TL)
    for i in range(int(w/.42)+1): x=min(w,i*.42); B.beam((x,-ed+.06,rz-.13),(x,.1,rz+.42),.07,.08,W)
    return dict(door=dx+dw/2,lit=lit)
def row(y0,y1,x,side,seed=0,wmin=4.6,wmax=7.2,lan=True,styles=None,dark=False,hv=.35,z=lambda y:0,signs=(),lit=None,ed2=1.25,ed1=1.05):
    "通り沿いの町家の並び。通りは Y 方向、x=壁の線、side=+1 で通りの右側（-X向き）"
    R=random.Random(seed); y=y0; k=0
    while y<y1:
        w=R.uniform(wmin,wmax); rz=-math.pi/2 if side>0 else math.pi/2; T=place(x,y+w if side>0 else y,z(y+w/2),rz); B=MB(T); I=machiya(B,w,seed*97+k,2.7+R.uniform(-.1,.15),2.3+R.uniform(0,hv),style=(styles[k%len(styles)] if styles else None),dark=dark,lit=lit,ed2=ed2,ed1=ed1); B.box((w/2,2.7,-.6),(w,6.6,1.18),ST); B.done('mc')
        if lan and I['lit']:
            p=T@V((I['door']+.95*(1 if I['door']<w/2 else -1),-.62,2.12)); red=R.random()<.45; tx=signs[k%len(signs)] if signs else None; lantern(tuple(p),1.0,None if red else tx,red=red,e=3.0,rz=0,light=22)
            q=T@V((w/2,-1.3,2.3)); a=area(tuple(q),tuple(T@V((w/2,-1.6,0))),1.6,34,(1,.58,.27))
        y+=w+.04; k+=1
def bamboo(L,seed=0,h=(11,16),leafn=130,col=((.16,.24,.045),(.34,.36,.07))):
    "竹。L=(x,y)の並び"
    R=random.Random(seed); g=woodmat('take',(*col[0],),(*col[1],),.30,(1.2,1.2,.35)); nd=mat('fushi',(.42,.42,.28),.5); B=MB(); vs=[];fs=[]
    for x,y in L:
        H=R.uniform(*h); r=R.uniform(.045,.075); lx,ly=R.gauss(0,.03),R.gauss(0,.03); bend=R.uniform(.02,.10); ba=R.uniform(0,6.28); P=[]
        for i in range(13): t=i/12; q=bend*H*t**3; P.append(V((x+lx*H*t+q*math.cos(ba),y+ly*H*t+q*math.sin(ba),H*t)))
        for i in range(12): B.pole(P[i],P[i+1],r*(1-.055*i),g,r*(1-.055*(i+1)),7,False); B.pole(P[i+1]-V((0,0,.018)),P[i+1]+V((0,0,.018)),r*(1-.055*(i+1))*1.13,nd,None,7,False)
        for i in range(leafn):
            t=R.uniform(.52,1); k=min(11,int(t*12)); p=P[k].lerp(P[k+1],t*12-k); a=R.uniform(0,6.28); q=p+V((math.cos(a),math.sin(a),0))*R.uniform(.1,1.35)*(1.25-t*.6)+V((0,0,R.uniform(-.35,.45))); d=V((math.cos(a+R.gauss(0,.8)),math.sin(a+R.gauss(0,.8)),R.uniform(-.9,.1))).normalized()*R.uniform(.12,.20); s=d.cross(V((R.gauss(0,1),R.gauss(0,1),1))).normalized()*.018; n=len(vs); vs+=[tuple(q),tuple(q+d*.4+s),tuple(q+d),tuple(q+d*.4-s)]; fs.append((n,n+1,n+2,n+3))
    B.done('take',smooth=True); meshobj('takel',vs,fs,mat('takeha',(.16,.26,.04),.55))
def mountain(P,m,name='mt',seed=0,rough=1.,back=900):
    "P=[(x,y,z)] の稜線を手前に裾を引く山にする"
    R=random.Random(seed); vs=[];fs=[]; n=len(P); K=14
    for j in range(K+1):
        t=j/K
        for i,(x,y,z) in enumerate(P):
            zz=z*(t**.85)*(1+rough*.05*math.sin(i*1.7+j*2.1)); yy=y-back*(1-t)*(1+.12*math.sin(i*.9+j)); vs.append((x+math.sin(i*2.3+j)*8*rough,yy,zz))
    fs=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(K) for i in range(n-1)]; o=meshobj(name,vs,fs,m,smooth=True); return o
def forest(name,c1,c2,sc=.10,bump=6,es=0,ecol=(1,.4,.1)):
    "山や森の表面。木のこんもりを凹凸で"
    g=G(name); tc=g.n('ShaderNodeTexCoord'); v=g.n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc; g.t.links.new(tc.outputs['Object'],v.inputs['Vector']); n=g.n('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc*.35; n.inputs['Detail'].default_value=6; g.t.links.new(tc.outputs['Object'],n.inputs['Vector']); sp=g.n('ShaderNodeSeparateColor'); g.t.links.new(v.outputs['Color'],sp.inputs[0]); f=g.m2('ADD',g.m2('MULTIPLY',sp.outputs[0],.55),g.m2('MULTIPLY',n.outputs[0],.55)); g.set('Base Color',g.mix(f,c1,c2)); g.set('Roughness',.9); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=bump; bp.inputs['Strength'].default_value=.9; g.put(bp.inputs['Height'],g.m2('SUBTRACT',1,v.outputs[0])); g.t.links.new(bp.outputs[0],g.b.inputs['Normal'])
    if es: g.set('Emission Color',g.mix(f,c1,ecol)); g.set('Emission Strength',es)
    return finish(g)
def water(name='mizu',sc=.6,b=.05,col=(.006,.012,.018),rough=.05):
    g=G('water_'+name); tc=g.n('ShaderNodeTexCoord'); mp=g.n('ShaderNodeMapping'); g.t.links.new(tc.outputs['Object'],mp.inputs[0]); n=g.n('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=3; g.t.links.new(mp.outputs[0],n.inputs['Vector']); bp=g.n('ShaderNodeBump'); bp.inputs['Distance'].default_value=b; bp.inputs['Strength'].default_value=.5; g.put(bp.inputs['Height'],n.outputs[0]); g.t.links.new(bp.outputs[0],g.b.inputs['Normal']); g.set('Base Color',(*col,1)); g.set('Roughness',rough); g.set('Specular IOR Level',.8); return finish(g)
def rocks(L,seed=0,m=None):
    "庭石・護岸の石。L=(x,y,z,s)"
    m=m or mat('iwa',(.10,.095,.085),.85); R=random.Random(seed); B=MB()
    for x,y,z,s in L:
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); sx,sy,sz=s*R.uniform(.7,1.3),s*R.uniform(.7,1.2),s*R.uniform(.45,.85); ph=[R.uniform(0,6) for _ in range(3)]
        for v in bm.verts: c=v.co; k=1+.20*math.sin(c.x*3+ph[0])+.16*math.sin(c.y*4+ph[1])+.14*math.sin(c.z*4+ph[2]); v.co=V((c.x*sx*k,c.y*sy*k,c.z*sz*k))
        bm.verts.index_update(); B.add([V((x,y,z))+v.co for v in bm.verts],[tuple(v.index for v in f.verts) for f in bm.faces],m); bm.free()
    B.done('rock')
def soko(z=-3.): poly_flat('soko',[(-6000,-6000),(6000,-6000),(6000,6000),(-6000,6000)],z,mat('soko',(.012,.012,.014),.9))
def sky_dusk(k=1.): world(top=(.012*k,.030*k,.125*k),hor=(.30*k,.135*k,.17*k))
