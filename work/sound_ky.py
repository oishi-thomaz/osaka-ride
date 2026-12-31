"京都版の効果音（音楽なし）"
import re
src=open('sound.py').read(); head=src[:src.index('# --- 急降下')].replace('from clips import L','from edit_ky import E as L_').replace("N=60*SR","N=int(sum(b-a for _,a,b in L_)/30*SR)").replace("for c,_,_,n in L: ST[c]=(a/30,(a+n)/30); a+=n","H0=[]\nfor c,p_,q_ in L_:\n    n=q_-p_\n    if len(H0)<3: H0.append((a/30,(a+n)/30))\n    else: ST[c]=(a/30,(a+n)/30)\n    a+=n")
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
S=lambda c:ST[c][0]; E=lambda c:ST[c][1]; o=S('k_open')
# --- 冒頭：鐘とともに見せ場
bell(.0,.26,196,2.0); 
for i,(a,b) in enumerate(H0): swish(a+.01,.085); bed(wind,a,b,.05); bed(crowd,a,b,.035)
suzu(H0[1][0]+.12,.06,.2)
# --- 急降下〜出発
T=S('k_walk')-o+.35; s=tt(T); u=s/(S('k_walk')-o); w=nm(flt(pink(T),70,700)); w2=nm(flt(wn(T),700,6000)); e=np.interp(u,[0,.08,.5,.72,.88,1.12],[.5,.7,1.1,1.2,.35,0]); x=(w*(.8+.3*slow(T,5))+w2*.55*u**1.2)*e; put(np.stack([x,np.roll(x,300)],1),o,.15)
s=tt(1.7); put(np.sin(2*np.pi*np.cumsum(120-70*(s/1.7)**.6)/SR)*np.interp(s,[0,.15,1.4,1.7],[0,1,1,0]),o,.07); whoosh(o+1.25,.9,.13,500,5000)
bed(city,o+1.3,S('y_fushimi'),.075,.7,.1); bed(crowd,o+1.6,S('y_fushimi'),.022,.4,.1)
swish(S('k_walk'),.05); walk('k_walk',.10); u0=S('k_unlock'); swish(u0,.06); k0=1.15-.95
tone([1760],.35,.09,.17,u0+k0); tone([2637],.6,.16,.17,u0+k0+.1)
for d,g in((.04,.5),(.09,.32)): n=int(.05*SR); put(flt(R.standard_normal(n),700,5200)*np.exp(-np.arange(n)/(.005*SR)),u0+k0+d,g,.1,.15)
whoosh(u0+k0+.35,.8,.12,500,4500); a,b=ST['k_go']; swish(a); bed(tyre,a,b,.06); pedal(a,b,.036,15); s=tt(b-a); put(np.sin(2*np.pi*np.cumsum(190+120*(s/(b-a)))/SR)*env(b-a,.1,.06)[:len(s)],a,.020); car(a+.6,1.8,0.060,-1)
# --- 名所
for c in('y_fushimi','y_yasaka','y_hanami','y_ponto','y_minami','y_heian','y_nijo','y_take','y_togetsu','y_toji'): swish(S(c))
for c in('y_kiyomizu','y_kinkaku'): swish(S(c),.075,.26)
for c in('y_yasaka','y_hanami','y_minami','y_heian','y_nijo','y_togetsu','y_toji'): ride(c)
c='y_fushimi'; walk(c); suzu(S(c)+.35,.10,-.2); suzu(S(c)+1.45,.07,.3); bed(wind,*ST[c],.035); mushi(S(c),E(c),.010)
c='y_yasaka'; bed(crowd,*ST[c],.040,rv=.15); tone([2350],.8,.22,.020,S(c)+.9,.6,(1,.2),.5); mushi(S(c),E(c),.008)
c='y_kiyomizu'; bed(wind,*ST[c],.085); bed(sasa,*ST[c],.020); bed(crowd,*ST[c],.020,rv=.4); bell(S(c)+.45,.17,208,1.9,3.6,-.2)
c='y_hanami'; bed(crowd,*ST[c],.056,rv=.15)
for k in range(8): t=S(c)+.15+k*.24; n=int(.05*SR); put(flt(R.standard_normal(n),700,3200)*np.exp(-np.arange(n)/(.004*SR))+.6*np.sin(2*np.pi*R.uniform(820,960)*np.arange(n)/SR)*np.exp(-np.arange(n)/(.007*SR)),t,.15,.45-.05*k,.3) # 下駄
c='y_ponto'; walk(c); bed(crowd,*ST[c],.072,rv=.25)
for k,f in enumerate((1568,2093)): tone([f],.25,.06,.022,S(c)+.8+k*.13,.4,pan=.6)
c='y_minami'; bed(crowd,*ST[c],.066,rv=.15); bed(city,*ST[c],.075); car(S(c)+1.3,1.9,0.085,-1); bed(water,*ST[c],.012)
c='y_heian'; bed(city,*ST[c],.070); car(S(c)+.75,1.8,0.090); car(S(c)+1.7,1.8,0.065); bed(wind,*ST[c],.03)
c='y_nijo'; bed(water,*ST[c],.010); bed(crowd,*ST[c],.024); mushi(S(c),E(c),.013); bed(wind,*ST[c],.03)
c='y_kinkaku'; bed(water,*ST[c],.017); mushi(S(c),E(c),.016); odoshi(S(c)+1.05,.62); bed(wind,*ST[c],.03)
c='y_take'; walk(c); bed(sasa,*ST[c],.085); bed(wind,*ST[c],.045); mushi(S(c),E(c),.012)
for k in range(5): f=R.uniform(420,760); s=tt(.16); put(np.sin(2*np.pi*f*s)*np.exp(-s/.018),S(c)+.3+k*.4+R.random()*.15,.10,R.uniform(-.7,.7),.6) # 竹が当たる音
c='y_togetsu'; bed(water,*ST[c],.050); bed(wind,*ST[c],.04)
c='y_toji'; bed(water,*ST[c],.008); mushi(S(c),E(c),.013); bell(S(c)+.5,.19,175,2.,4.,.15)
# --- ドローンショーと大文字
h=S('y_drone'); e_=E('y_drone'); swish(h,.075,.3); bed(water,h,e_,.034,.4,.2); bed(wind,h,e_,.026,.4,.2); fire(h,e_,.045); mushi(h,e_,.007); T=e_-h+.1; s=tt(T); x=0
for k in range(26): f=R.uniform(150,235)*(1+.012*np.sin(2*np.pi*R.uniform(.2,.9)*s+R.uniform(0,6))); ph=2*np.pi*np.cumsum(f)/SR+R.uniform(0,6); x=x+np.sin(ph)+.5*np.sin(2*ph)+.28*np.sin(3*ph)
put(nm(x)*np.interp(s,[0,.5,1.4,2.4,3.4,T-.4,T],[0,.7,.7,1.25,.7,.6,0]),h,.024,0,.4); whoosh(h+.35,1.0,.13,500,6000); whoosh(h+2.5,1.5,.10,700,6500,.6)
for k in range(24): tone([R.choice([1568,1760,2349,2637,3136,3520])],.9,.25,.010,h+[.25,2.2][k%2]+k*.045+R.random()*.04,.8,(1,.12),R.uniform(-.8,.8))
bell(h+3.45,.18,196,2.2,3.); bed(crowd,h+3.3,e_,.028,.5,.2,.4)
# --- 返却
a,b=ST['k_arrive']; T=b-a; bed(city,a,E('k_photo'),.070,.1,.3); bed(crowd,a,E('k_photo'),.016,.1,.3); m=int(T*SR); x=np.interp(tt(T),[0,T-1.4,T-.35,T],[1,.95,.05,0])[:m]; put(np.stack([tyre(T+.01)[:m]*x,tyre(T+.01)[:m]*x],1),a,.062); pedal(a,b-.35,.040,16,1.); s=tt(.75); put((np.sin(2*np.pi*np.cumsum(1450-260*s)/SR)+.4*np.sin(2*np.pi*np.cumsum(2900-520*s)/SR))*np.sin(np.pi*s/.75)**2,b-1.15,.010,0,.2); swish(a); car(a+1.1,2.,0.075,1)
p=S('k_photo'); n=int(.12*SR); swish(p); put(flt(R.standard_normal(n),700,4000)*np.exp(-np.arange(n)/(.008*SR)),p+.06,.25,.15,.15)
for d,g in((1.48,.9),(1.55,.7)): n=int(.05*SR); put(flt(R.standard_normal(n),1100,8500)*np.exp(-np.arange(n)/(.0045*SR)),p+d,g,0,.1)
tone([1047],.9,.22,.13,p+1.95); tone([1319],.9,.22,.13,p+2.07); tone([1568,2093],1.6,.42,.12,p+2.19); car(p+2.9,2.,0.060,1)
q=S('k_up'); T=TT-q; s=tt(T); u=s/T; x=lambda:(nm(flt(pink(T),70,800))*(.8+.3*slow(T,4))+nm(flt(wn(T),900,6000))*.35*np.exp(-((u-.25)/.2)**2))*np.interp(u,[0,.06,.18,.45,.8,1],[0,.15,1.,.8,.45,0]); put(np.stack([x(),x()],1),q,.105); swish(q); whoosh(q+.45,1.1,.16,400,4500); bed(city,q,q+1.9,.07,.05,1.5); put(np.sin(2*np.pi*np.cumsum(84-44*u)/SR)*np.interp(u,[0,.12,.3,1],[0,1,.7,0]),q,.045); bell(q+.9,.20,185,2.4,3.6)
tail=src[src.index('# --- 響き・整音'):].replace("'../out/se.wav'","'../out/se_ky.wav'").replace('print({','0 and print({'); exec(tail)
