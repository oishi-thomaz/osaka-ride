"吹田の各カットの動き"
import anim_ky as K,anim,lib,wa
from anim import *
import random,math
def petals(n=46,seed=3,box=(-3.6,3.6,1.6,13,-1.2,5.2),s=.026):
    "舞う桜の花びら。位置は時刻だけで決まる"
    import su
    n=int(n*1.9); R=random.Random(seed); m=su.blmat('hanam',(.95,.74,.80),.10); P=[(u*s,v*s,s*.25*(u*u)) for u,v in((-1,0),(-.3,-.55),(.6,-.5),(1,-.1),(.8,0),(1,.1),(.6,.5),(-.3,.55))]; O=[]
    for i in range(n): O.append((lib.meshobj('fall',P,[tuple(range(8))],m),[R.random() for _ in range(9)]))
    def f(t,cam,fw):
        fw=V((fw.x,fw.y,0)).normalized(); rt=V((fw.y,-fw.x,0)); a,b,c,d,z0,z1=box
        for o,r in O:
            q=(r[2]-t*(.09+.05*r[3]))%1; sw=.45*math.sin(t*(1.4+r[4])+r[5]*6.28)+.25*t; p=cam+rt*(a+(b-a)*r[0]+sw)+fw*(c+(d-c)*r[1]**.8)+V((0,0,z0+(z1-z0)*q)); o.location=p; o.rotation_euler=(r[6]*6+t*(2+2*r[7]),r[7]*6+t*(1.4+1.6*r[8]),r[8]*6+t*1.6)
    return f
K.leaves=petals
def spin(g,t):
    "観覧車をまわし、光の輪を流し、モノレールを走らせる"
    for W in g.get('WH',[]):
        W['rot'].rotation_euler.y=t*.055; W['t'].outputs[0].default_value=t*.42
        for o in W['gon']: o.rotation_euler.y=-t*.055
    for i,o in enumerate(g.get('MR',[])):
        if 'x0' not in o: o['x0']=o.location.x
        o.location.x=o['x0']+(11 if i%2==0 else -11)*t
def hook(g):
    d=anim.Base.drive
    def drive(s,t,*a,**k): r=d(s,t,*a,**k); spin(g,t); return r
    anim.Base.drive=drive
walker=lambda T,v=1.34,pan=.7,lf=46:K.walker(T,v,pan,lf)
def wheelshot(T):
    f=K.orb(T,13,.20,-6); b=Base(); g=G()
    def h(t): f(t); b.drive(t,T,14.); spin(g,t)
    return h
def stadium(T):
    f=K.orb(T,20,.22,-26); g=G()
    def h(t):
        f(t)
        for o,s0,of,u in g['HW']: x,y,a=g['along_']((s0+u*24*t)%g['KL'],of); o.location=(x,y,.1); o.rotation_euler.z=a+(0 if u>0 else math.pi)
    return h
def esaka(T):
    r=K.ride(T,4.2,lf=30,at=.5,pan=.5,carv=9.); g=G(); tr=[(o,o.location.copy()) for o in g['MT']]
    def h(t):
        r(t)
        for o,l in tr: o.location=l+V((0,15*(t-T*.35),0))
    return h
CL={'s_sakura':(75,lambda T:walker(T,1.34,.75,70)),'s_wheel':(75,wheelshot),'s_stadium':(72,stadium),'s_esaka':(66,esaka),'s_kandai':(63,lambda T:walker(T,1.36,.85,26)),'s_hama':(69,lambda T:walker(T,1.30,.7,46)),'s_beer':(66,lambda T:K.ride(T,3.0,lf=30,at=.5,pan=.75)),'s_take':(66,lambda T:walker(T,1.34,.8,0)),'s_danchi':(69,lambda T:K.ride(T,3.4,lf=70,at=.5,pan=.6)),'s_drone':(150,K.drone)}
