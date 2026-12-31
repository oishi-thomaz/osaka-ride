"長崎の各カットの動き"
import anim_ky as K
from anim import *
K.leaves=lambda *a,**k:(lambda *b:None)
walker=lambda T,v=1.32,pan=.6:K.walker(T,v,pan,0)
def slope(T,v=2.6,pan=.8):
    b=Base(); g=G(); R=g['RIDE']; h=common.HERO; l0=h['loc'].copy(); d=V((0,1,0))
    def f(t):
        s=(t-T*.5)*v; y=l0.y+s; ride_pose(s,t,loc=(l0.x,y-s,R['z'](y)),pitch=R['sl']); b.people(t,T); off=V((0,s,R['z'](y)-R['z'](l0.y))); b.camera(off,b.cam['target']+off*pan,t=t)
    return f
def tramride(T,v=4.3):
    b=Base(); r=rider(T,v,at=.45,pan=.45,carv=8.); tr=[(o,o.location.copy()) for o in G()['TR']]; vs=(5.6,-6.5,-6.5)
    def f(t):
        r(t)
        for (o,l),u in zip(tr,vs): o.location=l+V((0,u*(t-T*.45),0))
    return f
def bridge(T):
    f=K.orb(T,15,.20,-26); S=G()['SHIP']; l=S.location.copy(); a=S.rotation_euler.z; d=V((math.cos(a),math.sin(a),0))
    def g(t): f(t); S.location=l+d*9*(t-T/2)
    return g
CL={'n_inasa':(72,lambda T:walker(T,.95,.35)),'n_shinchi':(69,lambda T:walker(T,1.38,.8)),'n_megane':(69,lambda T:K.orb(T,9,.16,.5)),'n_oura':(69,lambda T:walker(T,1.1,.35)),'n_glover':(66,lambda T:walker(T,1.25,.6)),'n_oranda':(63,slope),'n_dejima':(60,lambda T:walker(T,1.36,.75)),'n_tram':(69,tramride),'n_megami':(69,bridge),'n_gunkan':(75,lambda T:K.orb(T,20,.20,-34)),'n_drone':(150,K.drone)}
