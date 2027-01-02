"神戸版の効果音（音楽なし）"
import re
src=open('sound.py').read(); head=src[:src.index('# --- 急降下')].replace('from clips import L','from edit_ko import E as L_').replace("N=60*SR","N=int(sum(b-a for _,a,b in L_)/30*SR)").replace("for c,_,_,n in L: ST[c]=(a/30,(a+n)/30); a+=n","H0=[]\nfor c,p_,q_ in L_:\n    n=q_-p_\n    if len(H0)<3: H0.append((a/30,(a+n)/30))\n    else: ST[c]=(a/30,(a+n)/30)\n    a+=n")
exec(head)
TT=N/SR
def bell(t,g=.3,f=98.,dec=3.2,T=6.,pan=0): # 梵鐘：低いうなり
    s=tt(min(T,max(.2,TT-t))); x=0
    for r,a,d in((1,1,1),(1.009,.7,1),(2.03,.6,.6),(2.74,.42,.42),(3.02,.30,.36),(4.18,.22,.22),(5.4,.14,.15),(6.8,.08,.1)): x=x+a*np.sin(2*np.pi*f*r*s+r)*np.exp(-s/(dec*d))
    k=flt(wn(len(s)/SR+.001)[:len(s)],80,900)*np.exp(-s/.018); put((x+k*1.4)*np.minimum(1,s/.003),t,g*.42,pan,.55)
def suzu(t,g=.05,pan=0): # 鈴
    for i in range(5): tone([R.uniform(3100,3500),R.uniform(4700,5300),R.uniform(6900,7600)],.35,.055,g*R.uniform(.5,1),t+i*.062+R.random()*.015,.5,(1,.1),pan)
def mushi(a,b,g=.02): # 鈴虫
    for f,p,q in((4150,-.5,0.),(4480,.55,.37),(3920,.1,.7)):
        s=tt(b-a); am=np.clip(np.sin(2*np.pi*13.5*s+q),0,1)**1.5*np.clip(np.sin(2*np.pi*.62*(s+q)*1.3)+.55,0,1); put(np.sin(2*np.pi*f*s+.6*np.sin(2*np.pi*27*s))*am*env(b-a,.15,.12)[:len(s)],a,g*2.2,p,.35)
def odoshi(t,g=.5): # ししおどし
    for d,f,a in((0,620,1),(.0,1130,.5),(.13,560,.18)): s=tt(.22); put(np.sin(2*np.pi*f*s)*np.exp(-s/.022)*a+flt(wn(.22),500,3500)*np.exp(-s/.006)*a*.5,t+d,g,.25,.6)
sasa=lambda T:nm(flt(wn(T),2200,9000))*(.25+1.0*slow(T,2.4)**1.6)
def fire(a,b,g=.05):
    bed(lambda T:nm(flt(pink(T),60,300))*(.5+.6*slow(T,6)),a,b,g*.8,.3,.2); t=a
    while t<b: t+=R.exponential(.07); n=int(.006*SR); put(flt(R.standard_normal(n),1200,8000)*np.exp(-np.arange(n)/(.0009*SR)),t,g*R.uniform(.4,2.4),R.uniform(.0,.5),.2)
def walk(c,off=.12,cad=.535,g=.30):
    t=S(c)+off
    while t<E(c)-.05: step(t,g); t+=cad
def ride(c,g=.055,sp=1.,ped=.036): a,b=ST[c]; bed(tyre,a,b,g*sp); bed(wind,a,b,.028*sp); pedal(a,b,ped,16*sp)
def swish(t,g=.075,T=.20): # 切り替わり：紙をめくるような軽い音
    n=int(T*SR); u=np.linspace(0,1,n); x=flt(R.standard_normal(n),2600,11000,3)*np.sin(np.pi*u**.75)**2; p=-.45+.9*u; put(np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1),t-T*.45,g*1.6,rv=.12)
wind=lambda T:nm(flt(pink(T),260,1600))*(.45+.8*slow(T,2.2))
city=lambda T:nm(flt(pink(T),150,700))*(.8+.3*slow(T,1))*.75+.16*nm(flt(wn(T),900,4200))*slow(T,1.5)
S=lambda c:ST[c][0]; E=lambda c:ST[c][1]; o=S('kb_open')
# --- 長崎の音
def denrin(t,g=.16,pan=0): # 路面電車の足踏みの鈴（チンチン）
    for d in(0,.21): tone([1180,1985,3120,4360],.9,.16,g*(1 if d==0 else .8),t+d,.25,(1,.12),pan)
def rail_(a,b,g=.05,pan=.3): # 線路の音
    bed(lambda T:nm(flt(pink(T),140,900))*(.75+.3*slow(T,4)),a,b,g,pan if False else .1,.1); t=a+.12
    while t<b-.1:
        for d in(0,.085): n=int(.05*SR); put(flt(R.standard_normal(n),500,2600)*np.exp(-np.arange(n)/(.007*SR)),t+d,g*1.7,pan,.12)
        t+=.62
def kiteki(t,g=.05,pan=0,f=233.,T=1.5): # 遠くの汽笛（低すぎない高さで小さく）
    T=min(T,max(.3,TT-t)); s=tt(T); x=sum(a*np.sin(2*np.pi*f*r*s+.4*np.sin(2*np.pi*3*s)) for r,a in((1,1),(1.26,.7),(2,.35),(3,.18))); put(x*np.interp(s,[0,.18,T-.5,T],[0,1,.8,0]),t,g,pan,.8)
def dora(t,g=.05,pan=0): # 小さな銅鑼
    s=tt(1.8); x=sum(a*np.sin(2*np.pi*f*s*(1+.01*np.exp(-s/.2))+f)*np.exp(-s/d) for f,a,d in((410,1,.7),(655,.8,.6),(932,.6,.45),(1410,.45,.3),(2230,.3,.2),(3320,.2,.12))); put(x*np.minimum(1,s/.012),t,g,pan,.5)
def bakuchiku(a,b,g=.03,pan=.4): # 遠くの爆竹
    t=a
    while t<b: n=int(.012*SR); put(flt(R.standard_normal(n),900,7000)*np.exp(-np.arange(n)/(.0016*SR)),t,g*R.uniform(.4,1.6),pan+R.uniform(-.2,.2),.5); t+=R.exponential(.045)
def nami(a,b,g=.05): bed(lambda T:nm(flt(wn(T),350,4200))*(.2+1.1*slow(T,1.1)**2),a,b,g,.1,.15)
def kane(t,g=.10,f=523.,pan=0): # 教会の鐘
    s=tt(min(2.6,TT-t)); x=sum(a*np.sin(2*np.pi*f*r*s)*np.exp(-s/d) for r,a,d in((.5,.45,1.5),(1,1,1.),(1.19,.6,.8),(1.5,.35,.6),(2,.5,.5),(2.52,.25,.3),(3.01,.18,.2))); put(x*np.minimum(1,s/.004),t,g,pan,.6)
# --- 吹田の音
def train(a,b,g=.05,pan=.3,gap=.52,f=(140,900)): # 走行音と継ぎ目
    bed(lambda T:nm(flt(pink(T),*f))*(.8+.25*slow(T,3)),a,b,g,.12,.12); t=a+.1
    while t<b-.1:
        for d in(0,.07): n=int(.04*SR); put(flt(R.standard_normal(n),700,3200)*np.exp(-np.arange(n)/(.006*SR)),t+d,g*1.3,pan,.12)
        t+=gap
def mono(a,b,g=.03,pan=.2): # モノレール：ゴムタイヤとモーターの高い唸り
    s=tt(b-a); f=420+150*(s/(b-a)); put((np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(2*np.pi*np.cumsum(f*2.01)/SR))*env(b-a,.25,.25)[:len(s)],a,g*.32,pan,.4); bed(lambda T:nm(flt(pink(T),300,1800)),a,b,g,.25,.25)
def kansei(a,b,g=.07,at=.9): # スタジアムの歓声。点が入ってふくらむ
    bed(lambda T:nm(flt(pink(T),350,2600))*(.45+.55*slow(T,3)+1.1*np.exp(-((np.arange(len(slow(T,3)))/SR-at)/.55)**2)),a,b,g,.06,.1,.3)
def fue(t,g=.03,pan=0): # 笛
    T=.42; s=tt(T); put((np.sin(2*np.pi*(2750+55*np.sign(np.sin(2*np.pi*38*s)))*s))*np.interp(s,[0,.02,.34,T],[0,1,1,0]),t,g,pan,.6)
def taiko(t,g=.06,pan=0): # 応援の手拍子
    for q in range(3): n=int(.02*SR); put(flt(R.standard_normal(n),900,5000)*np.exp(-np.arange(n)/(.003*SR)),t+R.random()*.012,g*R.uniform(.5,1),pan+R.uniform(-.5,.5),.5)
def glass(t,g=.10,pan=0): # 乾杯のジョッキ
    for f,a,d in((2090,1,.34),(3170,.8,.26),(4620,.6,.20),(6150,.4,.14),(7900,.25,.09)): tone([f],.9,d,g*a*.5,t,.45,(1,.05),pan)
    n=int(.02*SR); put(flt(R.standard_normal(n),2500,10000)*np.exp(-np.arange(n)/(.002*SR)),t,g*.7,pan,.2)
def shuwa(a,b,g=.03): bed(lambda T:nm(flt(wn(T),5000,13000))*np.exp(-np.linspace(0,2.2,len(tt(T)))),a,b,g,.05,.3)
def kaeru(a,b,g=.02): # 池のカエル（遠くで）
    t=a
    while t<b-.1: s=tt(.13); put(np.sin(2*np.pi*R.uniform(900,1250)*s)*np.clip(np.sin(2*np.pi*46*s),0,1)*np.sin(np.pi*s/.13),t,g*R.uniform(.4,1),R.uniform(-.7,.7),.5); t+=R.uniform(.12,.34)
def jyu(a,b,g=.03,pan=.5): bed(lambda T:nm(flt(wn(T),2600,9000))*(.6+.5*slow(T,7)),a,b,g,.15,.15) # 屋台の鉄板
def semi(a,b,g=.012): # ヒグラシ（遠くで、夕暮れのカナカナ）
    t=a
    while t<b-.25:
        n=R.integers(7,11); p=R.uniform(-.7,.7); f=R.uniform(3650,4050); q=g*R.uniform(.5,1)
        for i in range(n):
            if t+i*.105>b-.1: break
            z=tt(.085); put(np.sin(2*np.pi*(f-28*i)*z+.8*np.sin(2*np.pi*95*z))*np.sin(np.pi*z/.085)**1.5,t+i*.105,q*(1-.07*i),p,.6)
        t+=R.uniform(.55,1.1)
def neon(a,b,g=.006): z=tt(b-a); put((np.sin(2*np.pi*120*z)+.6*np.sin(2*np.pi*240*z)+.35*np.sin(2*np.pi*480*z))*env(b-a,.12,.12)[:len(z)],a,g,.2,.2)
# --- 冒頭：見せ場
def honoo(t,T=.9,g=.10): n=int(T*SR); u=np.linspace(0,1,n); put(flt(pink(T+.01)[:n],200,2200)*np.interp(u,[0,.10,.35,1],[0,1,.6,0]),t,g,0,.15) # フランベの炎
for i,(a,b) in enumerate(H0): swish(a+.01,.085); bed(wind,a,b,.03)
jyu(*H0[0],.075,.1); honoo(H0[0][0]+.05,.55,.16); bed(crowd,*H0[1],.05); dora(H0[1][0]+.06,.05,.2); bed(city,*H0[2],.05); nami(*H0[2],.05)
# --- 急降下〜出発
T=S('kb_walk')-o+.35; s=tt(T); u=s/(S('kb_walk')-o); w=nm(flt(pink(T),70,700)); w2=nm(flt(wn(T),700,6000)); e=np.interp(u,[0,.08,.5,.72,.88,1.12],[.5,.7,1.1,1.2,.35,0]); x=(w*(.8+.3*slow(T,5))+w2*.55*u**1.2)*e; put(np.stack([x,np.roll(x,300)],1),o,.15)
s=tt(1.7); put(np.sin(2*np.pi*np.cumsum(120-70*(s/1.7)**.6)/SR)*np.interp(s,[0,.15,1.4,1.7],[0,1,1,0]),o,.07); whoosh(o+1.25,.9,.13,500,5000)
bed(city,o+1.3,S('ko_kitano'),.075,.7,.1); bed(crowd,o+1.6,S('ko_kitano'),.022,.4,.1)
swish(S('kb_walk'),.05); walk('kb_walk',.10); u0=S('kb_unlock'); swish(u0,.06); k0=1.15-.95
tone([1760],.35,.09,.17,u0+k0); tone([2637],.6,.16,.17,u0+k0+.1)
for d,g in((.04,.5),(.09,.32)): n=int(.05*SR); put(flt(R.standard_normal(n),700,5200)*np.exp(-np.arange(n)/(.005*SR)),u0+k0+d,g,.1,.15)
whoosh(u0+k0+.35,.8,.12,500,4500); a,b=ST['kb_go']; swish(a); bed(tyre,a,b,.06); pedal(a,b,.036,15); s=tt(b-a); put(np.sin(2*np.pi*np.cumsum(190+120*(s/(b-a)))/SR)*env(b-a,.1,.06)[:len(s)],a,.020); car(a+.6,1.8,0.060,-1)
# --- 名所
AL=('ko_kitano','ko_ikuta','ko_kyoryu','ko_motomachi','ko_nankin','ko_steak','ko_harbor','ko_ohashi','ko_rokko','ko_arima','ko_maya','ko_akashi')
for c in AL: swish(S(c),.07)
for c in('ko_kitano','ko_kyoryu','ko_harbor','ko_ohashi','ko_akashi'): ride(c)
c='ko_kitano'; bed(city,*ST[c],.035); kane(S(c)+.45,.050,523.,.3); bed(wind,*ST[c],.02)
c='ko_ikuta'; walk(c,g=.24); suzu(S(c)+.5,.050,.2); bed(wind,*ST[c],.026); [tone([2100,3400],.10,.018,.030,S(c)+1.05+k*.30,.4,(1,.05),.2) for k in range(2)]
c='ko_kyoryu'; bed(city,*ST[c],.060); car(S(c)+.7,1.5,.050,.6); [tone([f],.5,.16,.010,S(c)+.3+k*.17,.6,(1,.12),-.5+.25*k) for k,f in enumerate((1568,1976,2349,2637,3136))]
c='ko_motomachi'; walk(c,g=.34); bed(crowd,*ST[c],.080,rv=.35); [tone([f],.5,.16,.012,S(c)+.35+k*.16,.6,(1,.12),-.5+.3*k) for k,f in enumerate((1319,1568,2093,2637))]
c='ko_nankin'; walk(c); bed(crowd,*ST[c],.085,rv=.2); dora(S(c)+.35,.045,.3); jyu(*ST[c],.022,-.5)
c='ko_steak'; jyu(*ST[c],.070,.1); honoo(S(c)+.10,1.3,.13); bed(lambda T:nm(flt(pink(T),90,500))*(.6+.5*slow(T,8)),S(c)+.1,E(c),.045,.2,.3); bed(crowd,*ST[c],.018)
for t_ in(.55,.67,1.25,1.37): tone([2950,4870,6700],.22,.035,.022,S(c)+t_,.2,(1,.05),.25)
c='ko_harbor'; nami(*ST[c],.045); bed(crowd,*ST[c],.035); bed(city,*ST[c],.03); [tone([f],.6,.20,.011,S(c)+.3+k*.2,.7,(1,.12),.4-.2*k) for k,f in enumerate((1047,1319,1568,2093,2637))]
c='ko_ohashi'; nami(*ST[c],.040); bed(city,*ST[c],.050); kiteki(S(c)+.5,.020,-.5,233.,1.4)
c='ko_rokko'; train(*ST[c],.050,.25,.46,(160,1100)); mono(*ST[c],.014,.2); bed(wind,*ST[c],.045); [tone([1760,2640],.5,.16,.030,S(c)+.35+k*.20,.3,(1,.1),.3) for k in range(2)]
c='ko_arima'; bed(water,*ST[c],.050); bed(wind,*ST[c],.016); odoshi(S(c)+.9,.13); [tone([2350,3900],.12,.02,.020,S(c)+.5+k*.27,.5,(1,.06),-.3) for k in range(4)]
c='ko_maya'; walk(c,g=.24,cad=.62); bed(wind,*ST[c],.055); bed(city,*ST[c],.022)
c='ko_akashi'; nami(*ST[c],.062); bed(wind,*ST[c],.030); kiteki(S(c)+1.0,.014,-.5,262.,1.3)
# --- ドローンショー
h=S('ko_ship'); e_=E('ko_ship'); swish(h,.075,.3); bed(water,h,e_,.022); bed(wind,h,e_,.024,.4,.2); nami(h,e_,.022); T=e_-h+.1; s=tt(T); x=0
for k in range(26): f=R.uniform(190,270)*(1+.012*np.sin(2*np.pi*R.uniform(.2,.9)*s+R.uniform(0,6))); ph=2*np.pi*np.cumsum(f)/SR+R.uniform(0,6); x=x+np.sin(ph)+.5*np.sin(2*ph)+.28*np.sin(3*ph)
put(nm(x)*np.interp(s,[0,.5,1.4,2.4,3.4,T-.4,T],[0,.7,.7,1.2,.7,.6,0]),h,.020,0,.4); whoosh(h+.35,1.0,.12,700,6500); suzu(h+.95,.06,0); whoosh(h+2.5,1.5,.09,900,7000,.6)
for k in range(24): tone([R.choice([1568,1760,2349,2637,3136,3520])],.9,.25,.010,h+[.25,2.2][k%2]+k*.045+R.random()*.04,.8,(1,.12),R.uniform(-.8,.8))
suzu(h+3.3,.05,0); bed(crowd,h+3.2,e_,.036,.5,.2,.4)
# --- 返却
a,b=ST['kb_arrive']; T=b-a; bed(city,a,E('kb_photo'),.070,.1,.3); bed(crowd,a,E('kb_photo'),.016,.1,.3); m=int(T*SR); x=np.interp(tt(T),[0,T-1.4,T-.35,T],[1,.95,.05,0])[:m]; put(np.stack([tyre(T+.01)[:m]*x,tyre(T+.01)[:m]*x],1),a,.062); pedal(a,b-.35,.040,16,1.); s=tt(.75); put((np.sin(2*np.pi*np.cumsum(1450-260*s)/SR)+.4*np.sin(2*np.pi*np.cumsum(2900-520*s)/SR))*np.sin(np.pi*s/.75)**2,b-1.15,.010,0,.2); swish(a); car(a+1.1,2.,0.075,1)
p=S('kb_photo'); n=int(.12*SR); swish(p); put(flt(R.standard_normal(n),700,4000)*np.exp(-np.arange(n)/(.008*SR)),p+.06,.25,.15,.15)
for d,g in((1.48,.9),(1.55,.7)): n=int(.05*SR); put(flt(R.standard_normal(n),1100,8500)*np.exp(-np.arange(n)/(.0045*SR)),p+d,g,0,.1)
tone([1047],.9,.22,.13,p+1.95); tone([1319],.9,.22,.13,p+2.07); tone([1568,2093],1.6,.42,.12,p+2.19); car(p+2.9,2.,0.060,1)
q=S('kb_up'); T=TT-q; s=tt(T); u=s/T; x=lambda:(nm(flt(pink(T),70,800))*(.8+.3*slow(T,4))+nm(flt(wn(T),900,6000))*.35*np.exp(-((u-.25)/.2)**2))*np.interp(u,[0,.06,.18,.45,.8,1],[0,.15,1.,.8,.45,0]); put(np.stack([x(),x()],1),q,.105); swish(q); whoosh(q+.45,1.1,.16,400,4500); bed(city,q,q+1.9,.07,.05,1.5); put(np.sin(2*np.pi*np.cumsum(110-50*u)/SR)*np.interp(u,[0,.12,.3,1],[0,1,.7,0]),q,.045); 
tail=src[src.index('# --- 響き・整音'):].replace("'../out/se.wav'","'../out/se_ko.wav'").replace('print({','0 and print({'); exec(tail)
