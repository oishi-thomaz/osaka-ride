"各カットの動き。F0..F1 のコマだけを書き出す（分割書き出し用）"
import bpy,os,math,random,sys,json
import numpy as np
from mathutils import Vector as V, Matrix
import lib,city,common,human,bike
FPS=30
def ss(a,b,x): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def lerp(a,b,t): return a+(b-a)*t
G=lambda: sys.modules['__main__'].__dict__
class Base:
    def __init__(s):
        s.cam=lib.CAMS[-1] if lib.CAMS else None; s.fol=[(o,o.location.copy()) for o in lib.FOLLOW]; s.cars=[(r,r.location.copy(),r.rotation_euler.z) for r in lib.CARS]; s.ppl=city.PEOPLE
    def people(s,t,T,v=1.22):
        for p in s.ppl:
            h=p['h']; d=V((math.cos(p['rot']),math.sin(p['rot']),0)); h.root.location=p['loc']+(d*v*(t-T/2) if p['walk'] else V((0,0,0))); PZ=G().get('PZ')
            if PZ and p['walk']: q=h.root.location; q.z=p['loc'].z+PZ(q.y)-PZ(p['loc'].y)
            h.up(); h.pose_from(p['an'],p['fr']+t*FPS)
    def drive(s,t,T,v=7.):
        for i,(r,l,a) in enumerate(s.cars): r.location=l+V((math.cos(a),math.sin(a),0))*v*(1+.12*math.sin(i*2.3))*(t-T/2)
    def camera(s,off,tgt=None,shake=.012,t=0,roll=0,lens=None):
        c=s.cam; L=c['loc']+off+V((math.sin(t*5.1),math.sin(t*4.3+1),math.sin(t*6.7+2)))*shake; Tt=(tgt if tgt is not None else c['target']+off)+V((math.sin(t*1.7),0,math.sin(t*1.3+.5)))*shake*3
        c['o'].location=L; q=(Tt-L).to_track_quat('-Z','Y'); c['o'].rotation_mode='QUATERNION'; c['o'].rotation_quaternion=q@V((0,0,1)).to_track_quat('Z','Y') if False else q
        if lens: c['o'].data.lens=lens
        for o,l in s.fol: o.location=l+off
def ride_pose(dist,t,extra=None,loc=None,rot=None,pitch=0.,crank=None,wheel=None,**kk):
    h=common.HERO; B,H=h['B'],h['H']; rot=h['rot'] if rot is None else rot; d=V((math.cos(rot),math.sin(rot),0))
    B['root'].location=(h['loc'] if loc is None else V(loc))+d*dist; sw=math.sin(dist*1.55); B['root'].rotation_euler=(h['tilt']*.4+.018*sw,-pitch,rot+.008*math.sin(dist*.8)); B['steer'].rotation_euler.z=h['steer']*.5+.03*math.sin(dist*1.1)
    w=(dist if wheel is None else wheel)/bike.R; B['fw'].rotation_euler.y=w; B['rw'].rotation_euler.y=w
    k=dict(h['k']); k.update(kk); bpy.context.view_layer.update(); human.ride(H,B,crank=h['crank']+(dist/bike.R*.36 if crank is None else crank),**k)
def water(t):
    for m in bpy.data.materials:
        if m.name.startswith('water'):
            for n in m.node_tree.nodes:
                if n.type=='MAPPING':
                    if 'b0' not in n: n['b0']=list(n.inputs['Location'].default_value)
                    b=n['b0']; n.inputs['Location'].default_value=(b[0]+t*.35,b[1]+t*.22,b[2]+t*.12)
# ---- 走るカット共通 ----
def rider(T,v=3.7,at=.55,push=0.,rise=0.,pan=None,carv=7.):
    b=Base(); rot=common.HERO['rot']; d=V((math.cos(rot),math.sin(rot),0))
    def f(t):
        s=(t-T*at)*v; ride_pose(s,t); b.people(t,T); b.drive(t,T,carv); water(t); u=(t/T-.5)
        tgt=b.cam['target']+d*s*(.35 if pan is None else pan); b.camera(d*(s+push*u)+V((0,0,rise*u)),tgt,t=t)
    return f
def castle(T):
    b=Base(); h=common.HERO; Yr=G()['Yr']
    def f(t):
        x=-.55+3.3*(t-T*.52); up=ss(.35,1.0,t); deg=38*up*(1+.05*math.sin(t*5))+0; a=math.radians(deg); r=V((bike.RW[0],0,0)); R=Matrix.Rotation(-a,3,'Y'); c=V((bike.RW[0],0,bike.R)); loc=V((x,Yr,bike.R))-R@c
        ride_pose(0,t,loc=loc,rot=0.,pitch=a,crank=(x*.36/bike.R if t<.9 else (.9-T*.52)*3.3*.36/bike.R-(t-.9)*.6),wheel=x,lean=lerp(15,4,up),head=lerp(6,30,up)); b.people(t,T); off=V((x+.55,0,0)); b.camera(off,b.cam['target']+off,t=t)
    return f
def orbit(T,deg,zoom=.06,dz=-4,extra=None):
    b=Base(); c=b.cam; piv=V((c['target'].x,c['target'].y,0))
    def f(t):
        u=t/T-.5; R=Matrix.Rotation(math.radians(deg*u),3,'Z'); p=piv+R@(c['loc']-piv); p=p.lerp(c['target'],zoom*u); p.z+=dz*u; b.camera(p-c['loc'],piv+R@(c['target']-piv),shake=0,t=t)
        if extra: extra(t)
    return f
def usj_extra(T):
    g=G(); fk=[o for o in bpy.data.objects if o.name.split('.')[0]=='fk']; ob=sorted(fk,key=lambda o:o.name); n=190; B=[]
    ctr=[(-95,-150,170),(-10,-235,205),(70,-175,150)]
    grp={0:[],1:[],2:[]}
    for o in ob:
        p=V(o.data.splines[0].points[-1].co[:3]); k=min(range(3),key=lambda i:(p-V(ctr[i])).length); grp[k].append(o)
    mats={}
    for k,L in grp.items():
        for o in L:
            m=o.data.materials[0]; q=(k,m.name)
            if q not in mats: mats[q]=m.copy(); mats[q]['e']=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value
            o.data.materials[0]=mats[q]
    jets=[o for o in bpy.data.objects if o.name.split('.')[0]=='jt']; tr=g['TRAIN']; fwh=[o for o in bpy.data.objects if o.name=='fw']; t0=[-.75,.35,1.35]
    def f(t):
        for k,L in grp.items():
            u=(t-t0[k])/2.1; vis=0<u<1; s=1-(1-min(1,max(0,u)))**3.2; c=V(ctr[k]); s=max(.02,s*1.06)
            for o in L: o.hide_render=not vis; o.location=c*(1-s)+V((0,0,-10*max(0,u)**2)); o.scale=(s,)*3
            for (kk,_),m in mats.items():
                if kk==k: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=m['e']*(1.25 if u<.35 else 1.25*max(0,1-(u-.35)/.65)**1.3)
        for i,o in enumerate(jets): o.scale.z=.62+.38*math.sin(t*2.4+i*.45)
        for o,Q,i in tr:
            q=(i+t*13)%(len(Q)-2); a=V(Q[int(q)]); b=V(Q[int(q)+1]); p=a.lerp(b,q-int(q)); o.location=p+V((0,0,.9)); o.rotation_euler=(0,-math.asin(max(-1,min(1,(b-a).normalized().z))),math.atan2(b.y-a.y,b.x-a.x))
        for o in fwh: o.rotation_euler.y=t*.12
    return f
def drone(T):
    b=Base(); o=bpy.data.objects['drones']; me=o.data; n=len(me.vertices); co=np.empty(n*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,6,3); C=co.mean(1,keepdims=True); rel=co-C; N=len(C); rg=np.random.default_rng(3); D=C[:,0,1].mean(); cz=300.
    # 出発の形：大きな雪の結晶
    P=[]
    for k in range(6):
        a=k*np.pi/3+np.pi/6; e=np.array([np.cos(a),np.sin(a)])
        for r in np.linspace(6,128,34): P.append(e*r)
        for rr in(38,66,94):
            for sg in(-1,1):
                a2=a+sg*.95
                for q in np.linspace(5,34*(1-rr/190),8): P.append(e*rr+q*np.array([np.cos(a2),np.sin(a2)]))
    for q in np.linspace(0,2*np.pi,42,endpoint=False): P.append(22*np.array([np.cos(q),np.sin(q)]))
    P=np.array(P); idx=np.arange(N)%len(P); S=np.zeros((N,3)); S[:,0]=P[idx,0]; S[:,1]=D; S[:,2]=cz+P[idx,1]
    far=np.arange(N)>=len(P); ang=rg.uniform(0,2*np.pi,N); rad=rg.uniform(140,260,N); S[far,0]=(rad*np.cos(ang))[far]; S[far,2]=(cz+rad*.55*np.sin(ang))[far]
    order=np.argsort(C[:,0,0]); so=np.argsort(S[:,0]); S2=np.empty_like(S); S2[order]=S[so]; S=S2; dl=rg.uniform(0,.55,N); rot=common.HERO['rot']; d=V((math.cos(rot),math.sin(rot),0))
    arc=rg.normal(0,14,(N,3)); arc[:,1]*=1.5
    def f(t):
        u=np.clip((t-1.15-dl)/1.55,0,1); e=(u*u*(3-2*u))[:,None]; tw=.86+.14*np.sin(t*7+np.arange(N)*1.7)
        rotS=S.copy(); a=.25*t*(1-e[:,0]); x=S[:,0]; z=S[:,2]-cz; rotS[:,0]=x*np.cos(a)-z*np.sin(a); rotS[:,2]=cz+x*np.sin(a)+z*np.cos(a)
        T_=C[:,0].copy(); w=ss(3.2,5.4,t); T_[:,2]+=1.6*np.sin(t*1.8+T_[:,0]*.022); T_[:,1]+=w*18*np.sin(T_[:,0]*.012)
        p=rotS*(1-e)+T_*e+arc*np.sin(np.pi*e); me.vertices.foreach_set('co',(p[:,None,:]+rel*1.45*tw[:,None,None]).ravel()); me.update()
        s=-1.5*(1-ss(-.9,1.5,t))*1.0; ride_pose(s,t); water(t); b.camera(d*s,b.cam['target']+d*s,t=t,shake=.008)
    return f
CL={'b_kokaido':(84,lambda T:rider(T,3.8,push=1.)),'c_dotonbori':(96,lambda T:rider(T,3.6,pan=.8)),'d_castle':(96,castle),'l_shinsekai':(96,lambda T:rider(T,3.6,pan=.25)),'k_amemura':(84,lambda T:rider(T,3.0,pan=.2)),'e_midosuji':(90,lambda T:rider(T,4.2,pan=.6,carv=9.)),'f_sky':(84,lambda T:rider(T,3.7,pan=.1)),'g_tsutenkaku':(78,lambda T:orbit(T,13,.10,-6)),'j_usj':(108,lambda T:orbit(T,12,.16,-10,usj_extra(T))),'h_drone':(165,drone)}
def run(name,smp,pct,func=None,nf=None):
    clip=os.environ.get('CLIP',name)
    from clips import NF as n_
    if name.startswith('y_') and func is None: import anim_ky; CL.update(anim_ky.CL)
    if name.startswith('n_') and func is None: import anim_na; CL.update(anim_na.CL)
    if name.startswith('s_') and func is None: import anim_su; CL.update(anim_su.CL)
    if name.startswith('ko_') and func is None: import anim_ko; CL.update(anim_ko.CL)
    if name.startswith('h_') and name!='h_drone' and func is None: import anim_hi; CL.update(anim_hi.CL)
    if func is None: nf,mk=CL[name]; nf=n_.get(name,nf); func=mk(nf/FPS)
    a,b=int(os.environ['F0']),min(nf,int(os.environ.get('F1',nf))); st=int(os.environ.get('STEP','1')); o=f'{lib.ROOT}/out/fr/{clip}'; os.makedirs(o,exist_ok=True); import time
    for i in range(a,b,st):
        p=f'{o}/{i:04d}'
        if os.path.exists(p+'.jpg'): continue
        t0=time.time(); func(i/FPS); bpy.context.view_layer.update(); lib.render(p+'.png',smp,pct); city.glow(p+'.png',p+'.jpg'); os.remove(p+'.png'); print('OK',clip,i,round(time.time()-t0,1),flush=True)
