from lib import *
S=.000973
def P(px,py): return ((715-px)*S,(1200-py)*S)
def P3(px,py,y=0): x,z=P(px,py); return (x,y,z)
WR=.0
FW=P3(262,1015); RW=P3(1172,1015); CR=P3(735,958); R=.180
TEAL=(.0,.52,.44)
def mats():
    return dict(w=mat('bk_white',(.83,.84,.84),.28,coat=.6),t=mat('bk_teal',TEAL,.3,coat=.6),k=mat('bk_black',(.018,.019,.02),.38),
      kg=mat('bk_gloss',(.012,.012,.014),.18,coat=.5),rub=mat('bk_rubber',(.014,.014,.015),.75),al=mat('bk_alloy',(.045,.047,.05),.35,.8),
      st=mat('bk_steel',(.6,.6,.62),.25,1),red=mat('bk_red',(.5,.01,.01),.25,emit=(1,.02,.01),es=9),
      hl=mat('bk_head',(1,1,1),.2,emit=(1,.97,.9),es=14),amb=mat('bk_amb',(.9,.25,.01),.3),scr=mat('bk_scr',(.02,.02,.02),.1,emit=(.55,.85,1),es=1.2))
def wheel(name,c,parent,M,motor=False):
    e=empty(name,c,parent); n=14
    prof=[(R-.027+.027*math.cos(a),.026*math.sin(a)) for a in [2*math.pi*i/n for i in range(n)]]
    lathe('tire',prof,M['rub'],e,seg=72)
    # トレッド
    vs=[];fs=[]
    for i in range(110):
        a=2*math.pi*i/110
        for s in(-1,1):
            for k,(rr,yy) in enumerate(((R+.0005,.002),(R-.004,.014))):
                aa=a+(.02 if s>0 else 0)+k*.03; b=len(vs)
                for da,dy in((-.013,-.004),(.013,-.004),(.013,.005),(-.013,.005)):
                    vs.append((rr*math.cos(aa+da),s*(yy+dy+.003),rr*math.sin(aa+da)))
                for da,dy in((-.013,-.004),(.013,-.004),(.013,.005),(-.013,.005)):
                    r2=rr+.0009; vs.append((r2*math.cos(aa+da),s*(yy+dy+.003),r2*math.sin(aa+da)))
                fs+=[(b+4,b+5,b+6,b+7),(b,b+1,b+5,b+4),(b+1,b+2,b+6,b+5),(b+2,b+3,b+7,b+6),(b+3,b,b+4,b+7)]
    meshobj('tread',vs,fs,M['rub'],e)
    lathe('rim',[(R-.05,-.02),(R-.044,-.022),(R-.044,.022),(R-.05,.02),(R-.06,.008),(R-.06,-.008)],M['al'],e,seg=72)
    hr=.052 if motor else .034
    lathe('hub',[(0.001,-.034),(hr*.8,-.034),(hr,-.026),(hr,.026),(hr*.8,.034),(.001,.034)],M['al'],e,seg=40,closed=False)
    for i in range(5):
        a=2*math.pi*i/5+math.pi/2
        for s in(-1,1):
            r0,r1=hr*.7,R-.055
            p0=(r0*math.cos(a+s*.18),0,r0*math.sin(a+s*.18)); p1=(r1*math.cos(a+s*.17),0,r1*math.sin(a+s*.17))
            o=box('sp',((p0[0]+p1[0])/2,0,(p0[2]+p1[2])/2),((V(p1)-V(p0)).length,.018,.0125),M['al'],e,.003); o.rotation_euler=(0,-math.atan2(p1[2]-p0[2],p1[0]-p0[0]),0)
    cyl('ax',(0,-.055,0),(0,.055,0),.007,M['st'],e)
    return e
def fender(c,a0,a1,parent,M,r=R+.013,w=.031):
    n=28; vs=[];fs=[]
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n)
        for y,d in((-w,-.012),(-w*.75,0),(0,.006),(w*.75,0),(w,-.012)): vs.append((c[0]+(r+d)*math.cos(a),y,c[2]+(r+d)*math.sin(a)))
    for i in range(n):
        for j in range(4): fs.append((i*5+j,i*5+j+1,i*5+j+6,i*5+j+5))
    o=meshobj('fender',vs,fs,M['k'],parent,True); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.002; return o
def build(name='bike',phone=False):
    M=mats(); root=empty(name); pv=empty(name+'_steer',P3(372,690),root); off=V(P3(372,690))
    st=empty(name+'_st',-off,pv) # 操舵部（元座標のまま置ける）
    fw=wheel('fw',FW,st,M); rw=wheel('rw',RW,root,M,True)
    # フォーク
    for s in(-1,1): tube('fk',[P3(345,790,s*.045),P3(318,850,s*.052),P3(262,1015,s*.05)],.015,M['k'],st,False)
    box('crown',P3(345,785),(.05,.115,.04),M['k'],st,.01,(0,.35,0)); fender(FW,-15,112,st,M)
    # ヘッド
    cyl('head',P3(342,775),P3(388,632),.029,M['w'],root); tube('collar',[P3(384,642),P3(395,605),P3(402,572)],.036,M['t'],st)
    for q in((432,592),(424,632)): cyl('bolt',P3(*q,-.012),P3(*q,.012),.007,M['kg'],st)
    tube('stem',[P3(398,590),P3(412,520),P3(438,350),P3(470,140)],.030,M['k'],st)
    plate('stempack',[P(*p) for p in((402,300),(425,265),(440,275),(415,470),(388,430))],-.026,.026,M['k'],st)
    box('clamp',P3(465,150),(.075,.075,.05),M['k'],st,.012,(0,.12,0))
    # ハンドル
    hb=[P3(448,150,y) for y in(-.27,-.12,0,.12,.27)]
    tube('bar',hb,.0145,M['k'],st)
    for s in(-1,1):
        tube('grip',[P3(449,150,s*.165),P3(452,151,s*.29)],.0185,M['rub'],st,False)
        box('lv',P3(425,165,s*.145),(.035,.03,.03),M['k'],st,.006)
        tube('lever',[P3(420,170,s*.15),P3(395,185,s*.2),P3(392,190,s*.27)],.006,M['k'],st)
        tube('cab',[P3(410,175,s*.13),P3(365,230,s*.08),P3(400,330,s*.03),P3(395,470,s*.025)],.0035,M['k'],st)
    ph=box('holder',P3(432,108,-.085),(.15,.085,.016),M['k'],st,.005,(0,.32,0)); box('scr',P3(434,97,-.085),(.125,.068,.004),M['scr'] if phone else M['kg'],st,.003,(0,.32,0))
    cyl('light',P3(415,215),P3(372,222),.026,M['k'],st); cyl('lightg',P3(373,222),P3(370,222),.022,M['hl'],st)
    # メインフレーム
    cyl('top',P3(368,735),P3(850,735),.028,M['w'],root)
    plate('gus',[P(*p) for p in((385,640),(420,655),(495,712),(495,735),(370,735))],-.02,.02,M['w'],root,.008)
    for q in(533,702): cyl('ring',P3(q-5,735),P3(q+6,735),.0287,M['t'],root)
    box('port',P3(432,752,.024),(.04,.012,.022),M['kg'],root,.004)
    arc=[(800,735),(920,732),(1010,752),(1070,800),(1112,880),(1150,990)]
    for s in(-1,1):
        w=.058
        tube('arc',[P3(p[0],p[1],s*(.012+min(1,i/2.)*(w-.012))) for i,p in enumerate(arc)],.025,M['w'],root)
        tube('cs',[P3(758,955,s*.035),P3(900,972,s*.055),P3(1155,1012,s*.06)],.0165,M['w'],root)
        plate('drop',[P(*p) for p in((1120,975),(1160,960),(1205,985),(1212,1025),(1185,1050),(1125,1035))],s*.058,s*.066,M['w'],root,.003)
    tube('seatt',[P3(850,740),P3(800,800),P3(745,958)],.022,M['w'],root)
    plate('gus2',[P(*p) for p in((735,755),(850,755),(815,810))],-.016,.016,M['w'],root)
    cyl('bb',P3(735,958,-.05),P3(735,958,.05),.026,M['k'],root)
    plate('case',[P(*p) for p in((838,762),(960,758),(1062,822),(1030,885),(955,962),(775,938))],-.053,.053,M['kg'],root,.012)
    plate('cover',[P(*p) for p in((888,570),(960,590),(1052,640),(1148,725),(1105,792),(1040,735),(950,707),(835,706))],-.066,.066,M['t'],root,.014)
    for s in(-1,1): cyl('scw',P3(898,663,s*.064),P3(898,663,s*.069),.007,M['kg'],root)
    plate('batt',[P(*p) for p in((945,600),(1020,537),(1062,527),(1148,590),(1100,685))],-.048,.048,M['k'],root,.01)
    tube('bh',[P3(1045,545),P3(1060,515),P3(1150,575),P3(1140,615)],.008,M['k'],root,False)
    # サドル
    tube('post',[P3(895,600),P3(912,560),P3(948,430)],.0165,M['k'],root,False)
    prof=[(800,435,.012,.015),(812,425,.022,.022),(850,425,.03,.024),(900,430,.042,.026),(950,432,.068,.028),(1000,428,.088,.03),(1040,430,.09,.03),(1060,440,.07,.022)]
    vs=[];fs=[];n=16
    for px,py,w,h in prof:
        x,z=P(px,py)
        for i in range(n):
            a=2*math.pi*i/n; c,s=math.cos(a),math.sin(a); zz=(h*.55 if s>0 else h*1.1*(1-.4*abs(c)))*s
            vs.append((x,w*math.copysign(abs(c)**.8,c),z+zz))
    for k in range(len(prof)-1):
        for i in range(n): fs.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    fs+=[tuple(range(n)),tuple(range(len(vs)-1,len(vs)-n-1,-1))]
    o=meshobj('saddle',vs,fs,mat('bk_sad',(.02,.02,.022),.5),root,True); o.modifiers.new('ss','SUBSURF').render_levels=2
    # リア
    fender(RW,20,140,root,M); plate('lock',[P(*p) for p in((1150,728),(1205,735),(1198,860),(1185,920),(1165,915),(1155,820))],-.05,.05,M['k'],root,.01)
    tl=V(P3(1340,862)); box('tl',tl,(.032,.05,.055),M['k'],root,.01); box('tlr',tl+V((-.015,0,0)),(.012,.046,.05),M['red'],root,.006)
    for s in(-1,1):
        tube('stay',[P3(1195,985,s*.05),P3(1345,872,s*.03)],.0025,M['st'],root); tube('stayf',[P3(290,1005,s*.05),P3(468,968,s*.03)],.0025,M['st'],st)
    # クランク
    ck=empty(name+'_crank',CR,root)
    lathe('ring',[(.05,-.043),(.082,-.043),(.082,-.049),(.05,-.049)],M['al'],ck,seg=60)
    for i in range(5):
        a=i*2*math.pi/5; box('rs',(.03*math.cos(a),-.046,.03*math.sin(a)),(.06,.006,.012),M['al'],ck,rot=(0,-a,0))
    peds=[]
    for s,a in((1,0),(-1,math.pi)):
        x=.155*math.cos(a); tube('arm',[(0,s*.06,0),(x,s*.075,0)],.0105,M['k'],ck,False)
        pd=empty(name+('_pedL' if s>0 else '_pedR'),(x,s*.125,0),ck); box('pd',(0,0,0),(.095,.09,.022),M['k'],pd,.004)
        for d in(-1,1): box('rf',(d*.048,0,0),(.004,.06,.013),M['amb'],pd)
        peds.append(pd)
    # チェーンカバー（右側・涙滴形）
    cc=[]; c0=P(735,958); c1=P(1172,1015); r0,r1=.112,.045
    for i in range(20): a=-math.pi/2+math.pi*i/19-.0; cc.append((c0[0]+r0*math.cos(a),c0[1]+r0*math.sin(a)))
    for i in range(12): a=math.pi/2+math.pi*i/11; cc.append((c1[0]+r1*math.cos(a),c1[1]+r1*math.sin(a)))
    plate('chaincover',cc,-.056,-.05,M['k'],root,.002)
    lathe('cc2',[(.03,-.0575),(.1,-.0575),(.1,-.0555),(.03,-.0555)],M['kg'],root,center=(CR[0],0,CR[2]),seg=48)
    # スタンド
    kn=empty(name+'_stand',P3(1000,1000,.05),root); tube('ks',[(0,0,0),(-.015,.045,-.09),(-.02,.075,-.175)],.0085,M['k'],kn,False); box('ksf',(-.02,.08,-.18),(.05,.03,.012),M['k'],kn,.004)
    # カゴ
    def ring(zf,rr,m=M['k']):
        t=[P(80,583),P(340,553)]; b=[P(108,762),P(298,768)]; f=lambda A,B:(A[0]+(B[0]-A[0])*zf,A[1]+(B[1]-A[1])*zf)
        a,c=f(b[0],t[0]),f(b[1],t[1]); w=.135+.04*zf; k=.03
        pts=[]
        for (x,z,sx),sg in(((a[0],a[1],-1),1),((c[0],c[1],1),1),((c[0],c[1],1),-1),((a[0],a[1],-1),-1)):
            q=[(x+sx*k,sg*w,z),(x+sx*.008,sg*(w-.008),z),(x,sg*(w-k),z)]
            pts+= q if (sx>0)==(sg<0) else q[::-1]
        return pts
    # 並び順を角度でそろえる
    def rs(zf):
        p=ring(zf,0); c=sum((V(q) for q in p),V())/len(p); return sorted(p,key=lambda q:math.atan2(q[1]-c.y,q[0]-c.x))
    for zf,rr in((1,.0055),(.75,.0032),(.5,.0032),(.25,.0032),(0,.006)): tube('bk',rs(zf),rr,M['k'],st,False,cyc=True)
    A,B=rs(1),rs(0)
    def lerpring(p,t):
        L=[(V(p[(i+1)%len(p)])-V(p[i])).length for i in range(len(p))]; d=t*sum(L)
        for i,l in enumerate(L):
            if d<=l: return V(p[i]).lerp(V(p[(i+1)%len(p)]),d/l)
            d-=l
        return V(p[0])
    for i in range(18): tube('bv',[lerpring(A,i/18),lerpring(B,i/18)],.0032,M['k'],st,False)
    ba=rs(.06); me=meshobj('bbot',ba,[tuple(range(len(ba)))],M['k'],st); me.modifiers.new('s','SOLIDIFY').thickness=.02
    box('bback',P3(335,655),(.012,.09,.17),M['k'],st,.004,(0,.12,0)); box('bbr',P3(352,690),(.05,.05,.05),M['k'],root,.008)
    return dict(root=root,steer=pv,crank=ck,peds=peds,fw=fw,rw=rw,stand=kn)
if __name__=='__main__':
    import sys
    s=reset(); b=build(); b['crank'].rotation_euler=(0,.0,0)
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.85,1)
    box('g',(0,0,-.05),(30,30,.1),mat('g',(.5,.5,.5),.6)); area((2,4,4),(0,0,.5),3,250); area((-3,-3,3),(0,0,.5),3,120)
    camera((0,5.2,.62),(0,0,.52),105); s.render.resolution_x=1000; s.render.resolution_y=860; render('out/bike_side.png',24)
    camera((-2.2,-2.0,1.25),(0,0,.48),62); render('out/bike_back.png',24)
