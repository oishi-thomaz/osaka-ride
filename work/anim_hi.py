"広島の各カットの動き"
import anim_ky as K,anim
from anim import *
K.leaves=lambda *a,**k:(lambda *b:None)
walker=lambda T,v=1.32,pan=.7:K.walker(T,v,pan,0)
def flame(g,t):
    for o,p in g.get('FLM',[]): o.scale=(1+.14*math.sin(t*9+p),1+.14*math.cos(t*8+p),.82+.30*math.sin(t*11+p)+.12*math.sin(t*23+p*2)); o.location.x+=0
def peace(T):
    f=walker(T,1.26,.5); g=G(); return lambda t:(f(t),flame(g,t))
def hotaru(T):
    f=K.orb(T,11,.20,-.5); o=next((o for o in bpy.data.objects if o.name=='hotaru'),None); me=o.data; n=len(me.vertices); co=np.empty(n*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,6,3); c=co.mean(1,keepdims=True); rel=co-c; k=np.arange(len(c))[:,None]
    KO=G().get('KOI',[])
    def h(t):
        for i,(o,x,y,a) in enumerate(KO): u=t*.32+.1*math.sin(t*2+i); o.location.x=x+math.cos(a)*u; o.location.y=y+math.sin(a)*u; o.rotation_euler.z=a+.10*math.sin(t*4.2+i*1.3)
        f(t); d=np.concatenate([.5*np.sin(t*.9+k*1.7),.3*np.cos(t*.7+k*2.1),.25*np.sin(t*1.1+k*.9)],1); w=(.25+.75*np.clip(np.sin(t*2.2+k*2.4)+.35,0,1))[:,:,None]; me.vertices.foreach_set('co',(c+d[:,None,:]+rel*w).ravel()); me.update()
    return h
def tramride(T,v=4.3):
    b=Base(); r=rider(T,v,at=.45,pan=.45,carv=8.); tr=[(o,o.location.copy()) for o in G()['TR']]; vs=(5.5,-6.5,-6.5)
    def f(t):
        r(t)
        for (o,l),u in zip(tr,vs): o.location=l+V((0,u*(t-T*.45),0))
    return f
def kyujo(T):
    f=K.orb(T,20,.20,-22); g=G()
    def h(t): f(t); g['train'](t,46.)
    return h
def torii(T):
    f=K.orb(T,-15,.20,1.2); S=G()['SHIP']; l=S.location.copy()
    L=[o for o in bpy.data.objects if o.name.startswith('lamps') and all(abs(v.co.z-2.45)<1.2 for v in o.data.vertices)]
    for o in L: o.parent=S
    def h(t): f(t); S.location=l+V((1.3*(t-T/2),.16*(t-T/2),.05*math.sin(t*1.6))); S.rotation_euler.x=.012*math.sin(t*1.9)
    return h
CL={'h_peace':(69,peace),'h_castle':(66,lambda T:K.ride(T,2.5,at=.5,lf=0,pan=.35)),'h_shukkei':(66,hotaru),'h_hondori':(60,lambda T:walker(T,1.38,.85)),'h_okonomi':(66,lambda T:walker(T,1.36,.8)),'h_nagare':(69,lambda T:K.ride(T,3.5,at=.5,lf=0,pan=.6)),'h_tram':(69,tramride),'h_mazda':(72,kyujo),'h_ogon':(69,lambda T:walker(T,.80,.35)),'h_torii':(81,torii),'h_momiji':(150,K.drone)}
