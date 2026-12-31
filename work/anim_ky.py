"京都の各カットの動き"
from anim import *
import wa
def leaves(n=46,seed=3,box=(-3.6,3.6,1.6,13,-1.2,5.2),s=.052):
    "カメラの前を舞い落ちる紅葉。位置は時刻だけで決まる"
    R=random.Random(seed); O=[]; ms=[wa.leafmat(c,.16) for c in wa.MPL[:3]]; P=[]
    for i,t in enumerate((90,54,30,-10,-40,-90,-140,-170,150,126)): r=1 if t in(90,30,150,-40,-140) else .45; P.append((s*r*math.cos(math.radians(t)),s*r*math.sin(math.radians(t)),s*.12*math.sin(i)))
    for i in range(n): o=lib.meshobj('fall',P,[tuple(range(10))],ms[i%3]); O.append((o,[R.random() for _ in range(9)]))
    def f(t,cam,fw):
        fw=V((fw.x,fw.y,0)).normalized(); rt=V((fw.y,-fw.x,0)); a,b,c,d,z0,z1=box
        for o,r in O:
            q=(r[2]-t*(.10+.05*r[3]))%1; sw=.35*math.sin(t*(1.6+r[4])+r[5]*6.28); p=cam+rt*(a+(b-a)*r[0]+sw)+fw*(c+(d-c)*r[1]**.8)+V((0,0,z0+(z1-z0)*q)); o.location=p; o.rotation_euler=(r[6]*6+t*(1.5+2*r[7]),r[7]*6+t*(1+1.6*r[8]),r[8]*6+t*1.2)
    return f
def fixed(L,f): # 舞う葉はカメラの初期位置を基準にする
    b=lib.CAMS[-1]; c=b['loc'].copy(); d=b['target']-c; return lambda t:(f(t),L(t,c,d))
def ride(T,v=3.6,lf=46,**k): return fixed(leaves(lf),rider(T,v,**k)) if lf else rider(T,v,**k)
def walker(T,v=1.32,pan=.4,lf=0):
    g=G(); W=g['WALK']; H=W['H']; b=Base(); X,Zz,y0=W['x'],W['z'],W['y0']; L=leaves(lf) if lf else None; c0=b.cam['loc'].copy(); x00=X(y0)
    def f(t):
        s=(t-T*.5)*v; y=y0+s; dx=(X(y+.2)-X(y-.2))/.4; H.root.location=(X(y)-.12 if y0!=.4 else -.28,y,Zz(y)); H.root.rotation_euler.z=math.pi/2-math.atan(dx); H.up(); H.pose_from('m_walk_neutral',9+t*30*v/1.35)
        b.people(t,T,1.12); off=V((X(y)-x00,s,Zz(y)-Zz(y0))); b.camera(off,b.cam['target']+off*pan+V((0,0,0)),t=t,shake=.012)
        if L: L(t,c0,b.cam['target']-c0)
    return f
def orb(T,deg,zoom,dz,lf=0):
    f=orbit(T,deg,zoom,dz); ppl=Base()
    def g(t): f(t); water(t); ppl.people(t,T)
    return fixed(leaves(lf,box=(-2.6,2.6,2.2,14,-2.5,5.5)),g) if lf else g
def drone(T):
    g=G(); D=g['DRONE']; b=Base(); o=D['o']; me=o.data; A=np.array([(p[0],p[1]) for p in D['A']],float); K=np.array([(p[0],p[1]) for p in D['B']],float); ca=np.array([p[2] for p in D['A']]); ck=np.array([p[2] for p in D['B']]); N=len(A); n=len(me.vertices); co=np.empty(n*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,6,3); rel=co-co.mean(1,keepdims=True)
    rg=np.random.default_rng(3); dl=rg.uniform(0,.45,N); arc=rg.normal(0,15,(N,3)); arc[:,1]*=1.6; rot=common.HERO['rot']; d=V((math.cos(rot),math.sin(rot),0)); far=rg.normal(0,1,(N,2)); far/=np.linalg.norm(far,axis=1,keepdims=True); hi=[bpy.data.materials[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'] for k in('hi1','hi2')]; h0=[q.default_value for q in hi]; L=leaves(34); c0=b.cam['loc'].copy(); fw=b.cam['target']-c0
    def f(t):
        u=np.clip((t-1.75-dl)/1.45,0,1); e=(u*u*(3-2*u))[:,None]; i0=np.clip((t+.55-dl*1.2)/1.0,0,1); i0=(1-(1-i0)**3)[:,None]; tw=.88+.12*np.sin(t*7+np.arange(N)*1.7)
        a=A.copy()*i0+far*300*(1-i0)*.35+A*(1-i0)*.55; k=K.copy(); k[:,1]+=1.8*np.sin(t*1.8+k[:,0]*.022); p=np.empty((N,3)); p[:,[0,2]]=a*(1-e)+k*e; p[:,1]=D['D']; p[:,2]+=D['CZ']; p+=arc*np.sin(np.pi*e)
        me.vertices.foreach_set('co',(p[:,None,:]+rel*1.12*tw[:,None,None]).ravel()); me.polygons.foreach_set('material_index',np.repeat(np.where(u<.5,ca,ck),8)); me.update()
        for q,v,s in zip(hi,h0,(3.1,4.3)): q.default_value=v*(1+.16*math.sin(t*s*3)+.10*math.sin(t*s*7.1+1))
        s=-1.4*(1-ss(-.9,1.4,t)); ride_pose(s,t); water(t); b.people(t,T); b.camera(d*s,b.cam['target']+d*s,t=t,shake=.008); L(t,c0,fw)
    return f
CL={'y_fushimi':(70,lambda T:walker(T,1.36,.8)),'y_yasaka':(66,lambda T:ride(T,3.4,at=.88)),'y_kiyomizu':(72,lambda T:orb(T,8,.10,-3.5,26)),'y_hanami':(63,lambda T:ride(T,3.6,at=.6)),'y_ponto':(60,lambda T:walker(T,1.34,.9)),'y_minami':(66,lambda T:ride(T,3.3,at=.6,lf=0,pan=.12)),
'y_heian':(66,lambda T:ride(T,4.4,at=.5,pan=.15)),'y_nijo':(63,lambda T:ride(T,3.0,at=.6,pan=.15)),'y_kinkaku':(72,lambda T:orb(T,-5,.11,-.2,34)),'y_take':(66,lambda T:walker(T,1.36,.8)),'y_togetsu':(69,lambda T:ride(T,3.4,at=.5,pan=.8,lf=0)),'y_toji':(66,lambda T:ride(T,3.0,at=.5,pan=.35)),'y_drone':(150,drone)}
