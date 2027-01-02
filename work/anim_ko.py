"神戸の各カットの動き"
import anim_ky as K,anim,anim_na as NA,anim_su as SU
from anim import *
K.leaves=lambda *a,**k:(lambda *b:None)
walker=lambda T,v=1.32,pan=.7:K.walker(T,v,pan,0)
def steak(T):
    f=K.orb(T,15,.16,.05); g=G(); H=[(o,p,o.location.copy()) for o,p in g['HN']]; L=g['FL']; p0=L.data.energy; mp=bpy.data.materials['honoo'].node_tree.nodes['fl'].inputs['Location']
    def h(t):
        f(t); e=.35+.65*ss(.05,.55,t)*(1-.35*ss(T-.5,T,t))
        mp.default_value=(0,0,-1.15*t)
        for i,(o,p,l) in enumerate(H): o.scale=(.92+.07*math.sin(t*9+p),1,max(.2,e*(1+.16*math.sin(t*12+p)+.08*math.sin(t*21+p*2))))
        L.data.energy=p0*e*(1+.16*math.sin(t*17)+.10*math.sin(t*31))
    return h
def harbor(T):
    r=K.ride(T,3.5,at=.5,lf=0,pan=.45); g=G(); return lambda t:(r(t),SU.spin(g,t))
def ship_(g,v): S=g['SHIP']; l=S.location.copy(); a=S.rotation_euler.z; d=V((math.cos(a),math.sin(a),0)); return lambda t,T:setattr(S,'location',l+d*v*(t-T/2))
def ohashi(T):
    r=K.ride(T,2.9,at=.5,lf=0,pan=.35); g=G(); S=ship_(g,4.); return lambda t:(r(t),g['cars_at'](t),S(t,T))
def akashi(T):
    r=K.ride(T,2.6,at=.5,lf=0,pan=.3); S=ship_(G(),9.); return lambda t:(r(t),S(t,T))
def rokko(T):
    b=Base(); g=G(); C=g['CAB']; sl=g['SL']
    def f(t):
        s=3.3*(t-T*.5)
        for o,l in C: o.location=l+V((0,-s,sl*s))
        g['snow_at'](t); q=t/T-.5; b.camera(V((.5*q,-.9*q,.55*q)),b.cam['target']+V((0,-3.2*q,1.2*q)),t=t,shake=.006)
    return f
def arima(T):
    f=K.orb(T,9,.17,.45); mp=bpy.data.materials['yugeA'].node_tree.nodes['yuge'].inputs['Location']
    def h(t): f(t); mp.default_value=(.10*t,0,-.55*t)
    return h
CL={'ko_kitano':(60,lambda T:NA.slope(T,2.7,.8)),'ko_ikuta':(60,lambda T:walker(T,1.3,.45)),'ko_kyoryu':(60,lambda T:K.ride(T,3.6,at=.5,lf=0,pan=.7)),'ko_motomachi':(57,lambda T:walker(T,1.4,.75)),'ko_nankin':(63,lambda T:walker(T,1.34,.75)),'ko_steak':(57,steak),'ko_harbor':(63,harbor),'ko_ohashi':(60,ohashi),'ko_rokko':(63,rokko),'ko_maya':(60,lambda T:walker(T,.85,.35)),'ko_arima':(60,arima),'ko_akashi':(72,akashi),'ko_ship':(150,K.drone)}
