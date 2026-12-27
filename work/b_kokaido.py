from common import *
s=reset(); world(); haze(1500)
# 大阪市中央公会堂 正面（公式の立面図から寸法を起こす）。正面は東向き→ここでは -Y を正面にする
M=OSM('chuokokaido',34.69345,135.50395,90)
def cen(p): return sum(q[0] for q in p)/len(p),sum(q[1] for q in p)/len(p)
P=list(M.polys('building'))
kk=[(t.get('name'),i,p) for t,p,i in P if '公会堂' in str(t.get('name',''))]; print([(n,i,[round(c) for c in cen(p)],round(abs(area2(p)))) for n,i,p in kk])
if kk:
    kp=max(kk,key=lambda q:abs(area2(q[2])))[2]; kc=cen(kp)
else: kc=(0,30)
fr=min(q[1] for q in kp); print('front',fr,kc)
ox=kc[0]; 
F=[facade('f1',lit=.5),facade('f2',lit=.5,cell=(3.2,3.8),glassy=.6,pal=[(.12,.13,.15),(.3,.3,.3),(.2,.21,.23),(.45,.44,.42)])]; RF=mat('roof',(.12,.12,.125),.8)
ids=[q[1] for q in kk]; buildings(P,F,RF,skip=lambda t,p,i:i in ids or any(ox-32<x<ox+26 and fr-90<y<fr+10 for x,y in p))
K=empty('K',(ox,fr,.25)); U=.0545 # 立面図 1px → m（幅940px≒約51m→公式平面に合わせ0.0425）
W0=39.; U=W0/915.
def X(px): return (px-470)*U
def ZZ(py): return (621-py)*U
br=mat('kbr',(.20,.042,.03),.8); 
stn=mat('kst',(.44,.39,.32),.7); std=mat('kst2',(.40,.355,.29),.75); cu=mat('kcu',(.16,.33,.27),.55); gl=mat('kgl',(.02,.02,.025),.1,emit=(1,.56,.2),es=.42); gl.cycles.emission_sampling='NONE'; fr_=mat('kfr',(.07,.05,.04),.5); dk=mat('kdk',(.03,.028,.025),.7)
def B(px0,px1,py0,py1,y0,y1,m,bev=.03): return box('b',((X(px0)+X(px1))/2,(y0+y1)/2,(ZZ(py0)+ZZ(py1))/2),(abs(X(px1)-X(px0)),abs(y1-y0),abs(ZZ(py0)-ZZ(py1))),m,K,bev)
def win(px,py0,py1,w,y,arch=False,ped=False):
    B(px-w/2-5,px+w/2+5,py0-6,py1+5,y-.12,y+.1,stn); B(px-w/2,px+w/2,py0,py1,y-.16,y,gl,0)
    for k in(-.17,.17): B(px+w*k-1,px+w*k+1,py0,py1,y-.2,y,fr_,0)
    for k in(.33,.66): B(px-w/2,px+w/2,py0+(py1-py0)*k-1,py0+(py1-py0)*k+1,y-.2,y,fr_,0)
    B(px-w/2-9,px+w/2+9,py1+2,py1+8,y-.34,y,stn)
    if ped: 
        o=plate('pd',[(X(px-w/2-10),ZZ(py0-6)),(X(px+w/2+10),ZZ(py0-6)),(X(px),ZZ(py0-24))],y-.36,y,stn,K,.02)
    else: B(px-w/2-9,px+w/2+9,py0-12,py0-5,y-.34,y,stn)
D=[p for p in kp]; dp=max(q[1] for q in kp)-fr
# 本体（両翼は少し奥、塔部は前）
B(14,930,300,621,1.0,dp,br,0); B(134,275,190,621,-.6,8,br,0); B(667,808,190,621,-.6,8,br,0); B(275,667,350,621,.9,3,br,0)
for a,b in((14,134),(808,930)): 
    B(a,b,596,621,.7,1.4,stn); 
    for k in range(4): B(a,b,528+k*17,540+k*17,.86,1.2,stn,.02)
for a,b in((134,275),(667,808)):
    B(a-2,b+2,596,621,-1.0,.5,stn)
    for k in range(4): B(a,b,528+k*17,540+k*17,-.78,0,stn,.02)
    for x in(a+13,b-13): B(x-12,x+12,355,526,-.85,0,stn)
# コーニス2段
for y0,y1,o in((282,297,.75),(297,302,.45),(338,346,.7),(346,354,.4)):
    B(8,936,y0,y1,1-o,1.6,stn); B(122,286,y0,y1,-.6-o,0,stn); B(656,820,y0,y1,-.6-o,0,stn); B(275,667,y0,y1,.2-o,1.5,stn)
B(275,667,302,338,.15,2,stn); B(134,275,302,338,-.75,1,stn); B(667,808,302,338,-.75,1,stn); B(14,134,302,338,.85,2,stn); B(808,930,302,338,.85,2,stn)
for i in range(60): B(12+i*15.5,18+i*15.5,297,302,-1.0 if (122<12+i*15.5<286 or 656<12+i*15.5<820) else (-.25 if 275<12+i*15.5<667 else .4),1.4,stn,0)
# 円柱とアーケード
for x in(313,417,521,626):
    B(x-23,x+23,558,614,-1.35,.9,stn); B(x-18,x+18,548,560,-1.2,.9,stn)
    c=V((X(x),-.35,0)); r=12.5*U; cyl('col',(c.x,c.y,ZZ(550)),(c.x,c.y,ZZ(376)),r,stn,K,32,r2=r*.86); lathe('cap',[(r*.86,ZZ(378)),(r*1.0,ZZ(374)),(r*1.35,ZZ(362)),(r*1.6,ZZ(357)),(r*1.6,ZZ(354)),(.01,ZZ(354))],stn,K,'Z',24,(c.x,c.y,0),False)
B(275,667,446,456,.2,1.2,stn)
for x in(365,469,574):
    win(x,362,436,46,.88); 
    pts=[(X(x+35*math.cos(a)),ZZ(506-35*math.sin(a))) for a in[math.pi*i/20 for i in range(21)]]+[(X(x-35),ZZ(621)),(X(x+35),ZZ(621))]; plate('do',pts,.55,.95,dk,K,0)
    pi=[(X(x+27*math.cos(a)),ZZ(506-27*math.sin(a))) for a in[math.pi*i/20 for i in range(21)]]+[(X(x-27),ZZ(612)),(X(x+27),ZZ(612))]; plate('dg',pi,.48,.6,gl,K,0); B(x-27,x+27,520,526,.4,.6,fr_,0); B(x-1.5,x+1.5,480,612,.4,.6,fr_,0)
    for k in range(13):
        a=math.pi*k/12; o=B(x-4,x+4,-4,8,.35,.95,stn,.01); o.location=(X(x+41*math.cos(a)),.62,ZZ(506-41*math.sin(a))); o.rotation_euler.y=-(a-math.pi/2)
for x,y in((84,.98),(858,.98),(204,-.62),(738,-.62)): win(x,362,436,46,y); win(x,518,586,46,y,ped=True)
# 大アーチ（正面の主役）
cx,cy=473,290; R0,R1=133,172
def arc(r,n=64,a0=0,a1=math.pi): return [(X(cx+r*math.cos(a0+(a1-a0)*i/n)),ZZ(cy-r*math.sin(a0+(a1-a0)*i/n)*1.02)) for i in range(n+1)]
def arcplate(r0,r1,y0,y1,m,a0=0,a1=math.pi,bev=.02,n=48):
    A,Bq=arc(r0,n,a0,a1),arc(r1,n,a0,a1); vs=[];fs=[]
    for i in range(n+1): vs+=[(A[i][0],y0,A[i][1]),(Bq[i][0],y0,Bq[i][1]),(Bq[i][0],y1,Bq[i][1]),(A[i][0],y1,A[i][1])]
    for i in range(n): fs+=[(4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j) for j in range(4)]
    fs+=[(0,1,2,3),(4*n+3,4*n+2,4*n+1,4*n)]; o=meshobj('arc',vs,fs,m,K); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
arcplate(0.1,R0+2,.6,.9,gl)
for i in range(-9,10): 
    x=cx+i*14; h=math.sqrt(max(0,R0**2-(i*14)**2)); 
    if h>4: B(x-1,x+1,cy-h,cy,.45,.7,fr_,0)
for k in range(1,9):
    h=k*15; w=math.sqrt(max(0,R0**2-h*h)); B(cx-w,cx+w,cy-h-1,cy-h+1,.45,.7,fr_,0)
for x in(427,519): r=6*U; cyl('c2',(X(x),.25,ZZ(288)),(X(x),.25,ZZ(182)),r,stn,K,20); B(x-10,x+10,172,184,-.05,.6,stn)
n=19
for i in range(n): arcplate(R0,R1,.05 if i%2==0 else .16,1.6,stn if i%2==0 else br,math.pi*i/n,math.pi*(i+1)/n,n=6)
arcplate(R1,R1+9,-.45,8,stn); arcplate(R1+9,R1+17,-.7,dp*.8,cu); arcplate(R0-5,R0,-.05,.9,stn)
# 塔
for tx in(204,738):
    B(tx-70,tx+70,196,204,-1.0,8.6,stn); B(tx-84,tx+84,182,192,-1.5,9,stn); B(tx-76,tx+76,192,198,-1.2,8.8,stn)
    for x in(tx-52,tx+52): B(x-12,x+12,204,282,-.8,0,stn)
    lathe('ro',[(17*U,-.95),(27*U,-.95),(27*U,-.5),(17*U,-.5)],stn,K,'Y',40,(X(tx),0,ZZ(251))); o=lathe('rg',[(.01,-.7),(17*U,-.7)],gl,K,'Y',40,(X(tx),0,ZZ(251)),False)
    for a,b in((0,1),(1,0),(0,-1),(-1,0)): B(tx+a*32-6,tx+a*32+6,251+b*32-6,251+b*32+6,-1.0,-.4,stn)
    # 八角の頂塔
    r=52*U; c=(X(tx),3.6); 
    def ring8(r0,r1,p0,p1,m,sg=8,rot=math.pi/8): 
        q=cyl('o8',(c[0],c[1],ZZ(p0)),(c[0],c[1],ZZ(p1)),r0,m,K,sg,r2=r1); return q
    ring8(r,r,184,116,std); ring8(r*1.07,r*1.07,184,176,stn); ring8(r*1.1,r*1.12,122,113,stn)
    for k in range(8):
        a=math.pi*2*k/8+math.pi/8; rr=r*.935; o=box('tw',(c[0]+rr*math.cos(a),c[1]+rr*math.sin(a),ZZ(152)),(.12,20*U,44*U),gl,K,.0,(0,0,a)); 
        a2=math.pi*2*k/8; cyl('tc',(c[0]+r*1.0*math.cos(a2),c[1]+r*1.0*math.sin(a2),ZZ(178)),(c[0]+r*1.0*math.cos(a2),c[1]+r*1.0*math.sin(a2),ZZ(120)),5*U,stn,K,12)
    lathe('dome',[(r*.92*math.cos(t)**.9 if t<1.5 else .3*U,ZZ(113)+46*U*math.sin(t)) for t in[i*1.5/16 for i in range(17)]],cu,K,'Z',40,(c[0],c[1],0),False); lathe('sp',[(8*U,ZZ(68)),(5*U,ZZ(60)),(3*U,ZZ(45)),(.5*U,ZZ(4)),(.01,ZZ(2))],cu,K,'Z',12,(c[0],c[1],0),False)
# 銅板の丸屋根（左右と奥）
for x0,x1 in((14,134),(808,930)):
    pts=[]
    for i in range(13):
        t=i/12*math.pi/2; q=(x0+(x1-x0)*(1-math.cos(t))) if x0<400 else (x1-(x1-x0)*(1-math.cos(t))); pts.append((X(q),ZZ(248-60*math.sin(t))))
    e=[(X(x1 if x0<400 else x0),ZZ(284)),(X(x0 if x0<400 else x1),ZZ(284))]; plate('rf',pts+e,1.5,dp,cu,K,0)
    B(x0,x1,248,284,1.2,dp,std)
B(275,667,196,284,3,dp,cu,0)
# 階段・ライトアップ
for i in range(6): B(290-i*3,652+i*3,612+i*2-2,623,-2.4-i*.42,1,stn,.01)
for x in(100,204,313,365,417,469,521,574,626,738,840): area((ox+X(x),fr-4.2,.4),(ox+X(x),fr,ZZ(330)),.8,330 if 280<x<660 else 260,(1,.68,.34))
for x in(300,380,470,560,640): area((ox+X(x),fr-1.4,ZZ(280)),(ox+X(x),fr+.4,ZZ(150)),.6,120,(1,.72,.38))
for tx in(204,738): area((ox+X(tx),fr-4,ZZ(250)),(ox+X(tx),fr+3,ZZ(110)),.8,420,(1,.75,.45)); area((ox+X(tx),fr-6,ZZ(330)),(ox+X(tx),fr,ZZ(230)),.8,360,(1,.7,.38))
KB=[]; q=lambda x,y,z:(X(x),y,ZZ(z))
def kpt(P,st,m,cyc=False): KB.extend(along(P,st,m,cyc))
kpt([(x,-.62,z) for x,z in arc(R1+4)],.26,[4,0]); kpt([(x,-.08,z) for x,z in arc(R0-2)],.24,0); kpt([(x,-.55,z) for x,z in arc(R1-19)],.3,4)
for x0,x1,y,z in((122,286,-1.42,281),(656,820,-1.42,281),(286,656,-.62,281),(8,122,.2,281),(820,936,.2,281),(122,286,-1.35,337),(656,820,-1.35,337),(275,667,-.55,337),(120,288,-1.56,181),(654,822,-1.56,181)): kpt([q(x0,y,z),q(x1,y,z)],.28,[4,0])
for tx in(204,738):
    for s_ in(-1,1): kpt([q(tx+s_*70,-1.05,620),q(tx+s_*70,-1.05,204)],.32,[4,0])
    for k in range(8):
        a=2*math.pi*k/8; r=52*U; kpt([(X(tx)+r*1.02*math.cos(a),3.6+r*1.02*math.sin(a),ZZ(178)),(X(tx)+r*1.02*math.cos(a),3.6+r*1.02*math.sin(a),ZZ(114))],.26,4); kpt([(X(tx)+r*.95*math.cos(t)**.9*math.cos(a),3.6+r*.95*math.cos(t)**.9*math.sin(a),ZZ(113)+47*U*math.sin(t)) for t in[i*1.45/8 for i in range(9)]],.26,0)
for x in(313,417,521,626):
    for s_ in(-1,1): kpt([q(x+s_*13,-.95,548),q(x+s_*12,-.95,372)],.3,4)
for x in(365,469,574): kpt([(X(x+46*math.cos(a)),.3,ZZ(506-46*math.sin(a))) for a in[math.pi*i/14 for i in range(15)]],.24,0)
for x,y in((365,.62),(469,.62),(574,.62),(84,.72),(858,.72),(204,-.9),(738,-.9)): kpt([q(x-31,y,358),q(x+31,y,358),q(x+31,y,440),q(x-31,y,440)],.26,4,True)
o=bulbs('kb',KB,bmats(.95),.058); o.parent=K
GB=[]
for i in range(0): GB+=swag((ox-13,fr-7-i*5.2,5.2),(ox+13,fr-7-i*5.2,5.2),1.3,.34,[4,0,4])

# 広場
pl=ptex('pl','rectangular_paving',3.0,wet=1,puddle=.46,tint=(.85,.8,.78)); poly_flat('gnd',[(ox-900,fr-900),(ox+900,fr-900),(ox+900,fr+900),(ox-900,fr+900)],0,pl)
asp=ptex('asp','clean_asphalt',3.2,wet=1,puddle=.42,tint=(.75,.78,.82)); 
for x,k in((ox-23,1),(ox+23,2),(ox-24,3),(ox+24.5,4)):
    y=fr-9-(k>2)*13; q=tree((x,y,0),8.5+k*.4,20+k,leds=[led('lw',(1,.55,.18),13)],ledn=6500,leds_r=.016,trunkled=1)
def klamp(x,y):
    m=mat('pole',(.05,.055,.06),.4,.6); e=led('lampglow2',(1,.8,.5),16); box('ba',(x,y,.35),(.5,.5,.7),stn,None,.05); cyl('kp',(x,y,.6),(x,y,3.6),.06,m)
    for a in range(4):
        q=(x+.45*math.cos(a*math.pi/2+.4),y+.45*math.sin(a*math.pi/2+.4),3.55); tube('ka',[(x,y,3.2),(q[0],q[1],3.2),q],.02,m)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=(q[0],q[1],3.72),segments=20,ring_count=12); o=bpy.context.object; o.data.materials.append(e); o.visible_shadow=False
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.19,location=(x,y,4.0),segments=20,ring_count=12); o=bpy.context.object; o.data.materials.append(e); o.visible_shadow=False
    p=point((x,y,3.7),260,(1,.78,.5),.4); p.visible_glossy=False
for x,y in((-11,-6),(11,-6),(-13,-17),(13,-17),(-12.5,-30),(12.5,-30)): klamp(ox+x,fr+y)
people([('Female_Adult_05',(ox-6,fr-9,0),.4,5),('Male_Adult_02',(ox-5.2,fr-9.4,0),.4,14),('Business_Female_02',(ox+8,fr-12,0),math.pi-.3,8),('Male_Adult_07',(ox+4.5,fr-6,0),-1.4,-20),('Female_Adult_15',(ox-10,fr-14,0),0,20)])
by=fr-41; hero_ride((ox+1.6,by,.0),math.pi/2+.12,crank=.9,tilt=-.03,steer=.05); H=None
cam=(ox+2.6,by-5.2,1.75); camera(cam,(ox+.2,fr,8.6),30); area((ox+4,by-4,4),(ox+1.6,by,1.1),2.2,90,(.8,.86,1))
import sys; save('b_kokaido',int(sys.argv[1]),int(sys.argv[2]))
