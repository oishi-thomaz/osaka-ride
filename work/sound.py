"効果音だけの音声（60秒・48kHz ステレオ）を合成する"
import numpy as np,sys
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
from scipy.io import wavfile
from clips import L
SR=48000; N=60*SR; R=np.random.default_rng(7); ST={};a=0
for c,_,_,n in L: ST[c]=(a/30,(a+n)/30); a+=n
out=np.zeros((N,2)); wet=np.zeros((N,2))
def flt(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'high',fs=SR,output='sos')
    else: s=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x)
wn=lambda T:R.standard_normal(int(T*SR)); tt=lambda T:np.arange(int(T*SR))/SR
nm=lambda x:x/(np.sqrt(np.mean(x**2))+1e-9)
def pink(T):
    n=int(T*SR); X=np.fft.rfft(R.standard_normal(n)); f=np.arange(len(X)); f[0]=1; return nm(np.fft.irfft(X/np.sqrt(f),n))
def put(x,t,g=1.,pan=0.,rv=0.):
    i=int(t*SR); x=np.atleast_2d(x.T).T; x=x if x.shape[1]==2 else np.hstack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)])*1.2
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,N-i)]*g; out[i:i+len(x)]+=x
    if rv: wet[i:i+len(x)]+=x*rv
def env(T,a,r): 
    n=int(T*SR); e=np.ones(n); k=max(1,int(a*SR)); e[:k]=np.sin(np.linspace(0,np.pi/2,k))**2; k=max(1,int(r*SR)); e[-k:]*=np.cos(np.linspace(0,np.pi/2,k))**2; return e
def bed(fn,a,b,g,fi=.06,fo=.10,rv=0.,pre=.03,post=.07):
    T=b-a+pre+post; put(np.stack([fn(T),fn(T)],1)*env(T,fi,fo)[:,None],a-pre,g*.58,rv=rv)
slow=lambda T,f:np.interp(tt(T),np.arange(int(T*f)+3)/f,R.random(int(T*f)+3))
wind=lambda T:nm(flt(pink(T),90,900))*(.45+.8*slow(T,2.2))
city=lambda T:nm(flt(pink(T),45,420))*(.8+.3*slow(T,1))+.16*nm(flt(wn(T),900,4200))*slow(T,1.5)
def crowd(T): # ざわめき：声の帯域を細かく揺らす
    y=0
    for f in(260,420,640,980,1500,2300): 
        e=slow(T,R.uniform(4,7))**2.2; y=y+nm(flt(wn(T),f*.82,f*1.2))*e*(300/f)**.35
    return nm(y)
def water(T): return nm(flt(wn(T),350,3800))*(.55+.5*slow(T,5))+.5*nm(flt(pink(T),120,600))
tyre=lambda T:nm(flt(pink(T),160,1500))*(.75+.3*slow(T,9))+.28*nm(flt(wn(T),2600,8000))*(.6+.6*slow(T,14)) # 濡れた路面
def pedal(a,b,g=.05,rate=17.,dec=0): # フリーの音＋チェーン
    t=a; 
    while t<b:
        k=(t-a)/(b-a); n=int(.012*SR); x=flt(R.standard_normal(n),2600,7800)*np.exp(-np.arange(n)/(.0016*SR)); put(x,t,3.2*g*R.uniform(.7,1.1)*(1-dec*k),.05); t+=1/(rate*(1-.62*dec*k))
def car(t0,T=1.9,g=.2,d=1): # 横を抜ける車（濡れた路面の水音）
    x=nm(flt(pink(T),70,700))+.8*nm(flt(wn(T),1200,7000)); u=np.linspace(-1,1,len(x)); e=np.exp(-(u/.30)**2)*.8+np.exp(-(u/.55)**2)*.2; p=np.clip(u*1.3*d,-.9,.9); x=x*e; put(np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1),t0-T/2,g)
def whoosh(t,T=.7,g=.3,lo=250,hi=3200,pk=.55):
    x=np.zeros(int(T*SR)); n=len(x); u=np.linspace(0,1,n); 
    for k in range(6):
        f=lo*(hi/lo)**(k/5); x+=nm(flt(wn(T),f*.75,min(f*1.35,20000)))*np.exp(-((u-(.25+.6*k/5*pk/.55))/.20)**2)
    put(x*np.sin(np.pi*u)**.8,t-T*pk,g*.72,rv=.25)
def boom(t,g=.6,pan=0,cr=True):
    T=1.7; s=tt(T); x=np.sin(2*np.pi*(38*s+26*.12*(1-np.exp(-s/.12))))*np.exp(-s/.30)+.7*nm(flt(wn(T),60,480))*np.exp(-s/.22); put(x,t,g,pan,.5)
    if cr:
        for k in range(46): n=int(.01*SR); put(flt(R.standard_normal(n),1800,9000)*np.exp(-np.arange(n)/(.0014*SR)),t+.25+R.random()**.8*1.1,g*.16*R.uniform(.3,1),pan+R.uniform(-.4,.4),.3)
def tone(fs,T,dec,g,t,rv=.3,h=(1,.25,.08),pan=0):
    s=tt(T); x=sum(a*np.sin(2*np.pi*f*(i+1)*s) for f in fs for i,a in enumerate(h)); put(x*np.exp(-s/dec)*np.minimum(1,s/.004),t,g,pan,rv)
def step(t,g=.2):
    g*=1.5
    n=int(.13*SR); e=np.arange(n)/SR; x=flt(R.standard_normal(n),90,700)*np.exp(-e/.022)+.5*flt(R.standard_normal(n),1500,6500)*np.exp(-e/.035); put(x,t,g,R.uniform(-.08,.08),.12)
S=lambda c:ST[c][0]; E=lambda c:ST[c][1]
import os; NOSW=os.environ.get('NOSW') # テンポ版は edit.py が切り替わりの音を足す
def swish(t,g=.075,T=.20,f=False): # 切り替わり：紙をめくるような軽い音
    if NOSW and not f: return
    n=int(T*SR); u=np.linspace(0,1,n); x=flt(R.standard_normal(n),2600,11000,3)*np.sin(np.pi*u**.75)**2; p=-.45+.9*u; put(np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1),t-T*.45,g*1.6,rv=.12)
wind=lambda T:nm(flt(pink(T),260,1600))*(.45+.8*slow(T,2.2))
city=lambda T:nm(flt(pink(T),150,700))*(.8+.3*slow(T,1))*.75+.16*nm(flt(wn(T),900,4200))*slow(T,1.5)
# --- 急降下
T=S('walk')+.5; s=tt(T); u=s/S('walk'); w=nm(flt(pink(T),70,700)); w2=nm(flt(wn(T),700,6000)); e=np.interp(u,[0,.10,.55,.86,.95,1.1],[.25,.45,.95,1.15,.45,0]); put(np.stack([(w*(.8+.3*slow(T,5))+w2*.55*u**1.5)*e,(w*(.8+.3*slow(T,5))+w2*.55*u**1.5)*e],1),0,.14)
s=tt(5.2); put(np.sin(2*np.pi*np.cumsum(46+34*(s/5.2)**2)/SR)*np.interp(s,[0,1,4.4,5.2],[0,.4,1,0]),0,.065); whoosh(S('walk')-.55,1.0,.14,500,5000); swish(S('walk'),.04)
bed(city,3.2,S('b_kokaido'),.075,1.8,.1); bed(crowd,4.4,S('go'),.020,1.,.2)
# --- 歩く・解錠・出発
for k in range(5): step(S('walk')+.98+k*.535,.34)
for k in range(2): car(S('walk')+[.9,3.2][k],2.2,0.050,-1)
u0=S('unlock'); tone([1318],.16,.05,.10,u0+.62,.1); tone([1760],.35,.09,.16,u0+1.15); tone([2637],.6,.16,.16,u0+1.25)
for k,(d,g) in enumerate(((1.19,.5),(1.24,.32))): n=int(.05*SR); put(flt(R.standard_normal(n),700,5200)*np.exp(-np.arange(n)/(.005*SR)),u0+d,g,.1,.15)
whoosh(u0+1.5,.8,.10,500,4500); n=int(.12*SR); put(flt(R.standard_normal(n),350,3000)*np.exp(-np.arange(n)/(.012*SR)),u0+2.72,.45,.1,.15); car(u0+1.9,2.2,0.060,-1)
def ride(c,g=.055,sp=1.,ped=.036): a,b=ST[c]; bed(tyre,a,b,g*sp); bed(wind,a,b,.030*sp); pedal(a,b,ped,17*sp)
a,b=ST['go']; T=b-a+.07; x=tyre(T)*np.linspace(.15,1,int(T*SR))**.7; put(np.stack([x,tyre(T)*np.linspace(.15,1,int(T*SR))**.7],1)*env(T,.1,.07)[:,None],a,.06); pedal(a+.25,b,.034,14); s=tt(T); put(np.sin(2*np.pi*np.cumsum(120+190*(s/T)**.7)/SR)*np.interp(s,[0,.3,T-.1,T],[0,.5,1,0])+.3*np.sin(2*np.pi*np.cumsum(360+570*(s/T)**.7)/SR)*np.interp(s,[0,.3,T-.1,T],[0,.5,1,0]),a,.022); car(a+1.5,2.2,0.065,-1)
# --- 街めぐり
for c in('b_kokaido','c_dotonbori','d_castle','l_shinsekai','k_amemura','e_midosuji','f_sky'): swish(S(c)); ride(c)
swish(S('g_tsutenkaku'),.075,.26); swish(S('unlock'),.06); swish(S('go'),.06); swish(S('arrive')); swish(S('photo')); swish(S('up'))
bed(city,*ST['b_kokaido'],.050); bed(crowd,*ST['c_dotonbori'],.062,rv=.2); bed(water,*ST['c_dotonbori'],.020); bed(city,*ST['c_dotonbori'],.045)
bed(city,*ST['d_castle'],.030); bed(wind,*ST['d_castle'],.035); c0=S('d_castle'); whoosh(c0+.75,.5,.12,600,4500)
bed(crowd,*ST['l_shinsekai'],.066,rv=.2); bed(city,*ST['l_shinsekai'],.040)
s0=S('l_shinsekai')
for k,f in enumerate((1568,1568,2093)): tone([f],.18,.05,.028,s0+1.0+k*.13,.4,pan=.6) # 店先の呼び鈴
bed(crowd,*ST['k_amemura'],.056,rv=.15); bed(city,*ST['k_amemura'],.045)
bed(city,*ST['e_midosuji'],.080); m=S('e_midosuji'); car(m+.8,1.8,0.100); car(m+2.05,1.8,0.085)
bed(crowd,*ST['f_sky'],.036,rv=.25); bed(city,*ST['f_sky'],.035); f0=S('f_sky')
for k in range(9): tone([R.choice([2093,2637,3136,3520,4186])],.5,.16,.012,f0+.15+k*.27+R.random()*.1,.5,(1,.1),R.uniform(-.7,.7)) # 鈴
bed(wind,*ST['g_tsutenkaku'],.075); bed(city,*ST['g_tsutenkaku'],.070)
j=S('j_usj'); swish(j); bed(wind,*ST['j_usj'],.055); bed(crowd,*ST['j_usj'],.045,rv=.3); bed(water,*ST['j_usj'],.022); boom(j+.40,.34,-.15); boom(j+1.40,.34,.25)

T=2.6; s=tt(T); x=nm(flt(pink(T),110,900))*(.6+.4*np.sign(np.sin(2*np.pi*15*s))); put(x*np.interp(s,[0,.9,1.6,2.6],[0,1,.7,0]),j+.7,.055,-.3,.2) # コースター
for k in range(7): # 歓声
    T=1.1; s=tt(T); f=R.uniform(620,1050)*(1+.35*np.sin(np.pi*np.minimum(1,s/.8)))*(1+.012*np.sin(2*np.pi*6*s)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(h*ph)/h**1.3 for h in range(1,6)); put(flt(x,700,3400)*np.sin(np.pi*np.minimum(1,s/T))**.7,j+1.35+R.random()*.35,.011,-.3+R.uniform(-.3,.3),.8)
# --- ドローンショー
h=S('h_drone'); swish(h,.075,.3); bed(water,*ST['h_drone'],.026,.5,.2); bed(wind,*ST['h_drone'],.034,.5,.2); T=5.6; s=tt(T); x=0
for k in range(26): f=R.uniform(150,235)*(1+.012*np.sin(2*np.pi*R.uniform(.2,.9)*s+R.uniform(0,6))); ph=2*np.pi*np.cumsum(f)/SR+R.uniform(0,6); x=x+np.sin(ph)+.5*np.sin(2*ph)+.28*np.sin(3*ph)
put(nm(x)*np.interp(s,[0,.7,1.2,2.4,3.2,5.2,5.6],[0,.6,.8,1.25,.8,.7,0]),h,.026,0,.4); whoosh(h+2.0,1.5,.10,700,6500,.6)
for k in range(26): tone([R.choice([1568,1976,2349,3136,3951])],.9,.25,.011,h+1.5+k*.055+R.random()*.04,.8,(1,.12),R.uniform(-.8,.8))
tone([392,587,784],2.4,.8,.040,h+3.05,.8); bed(crowd,h+3.0,E('h_drone'),.030,.6,.2,.4)
# --- 返却
a,b=ST['arrive']; T=b-a; bed(city,a,E('photo'),.070,.1,.4); bed(crowd,a,E('photo'),.016,.1,.4); x=np.interp(tt(T),[0,T-1.4,T-.35,T],[1,.95,.05,0]); y=tyre(T+.01)[:len(x)]; put(np.stack([y*x,tyre(T+.01)[:len(x)]*x],1),a,.062); pedal(a,b-.35,.040,16,1.); s=tt(.75); put((np.sin(2*np.pi*np.cumsum(1450-260*s)/SR)+.4*np.sin(2*np.pi*np.cumsum(2900-520*s)/SR))*np.sin(np.pi*s/.75)**2,b-1.15,.010,0,.2); car(a+1.5,2.,0.075,1)
p=S('photo'); n=int(.12*SR); put(flt(R.standard_normal(n),700,4000)*np.exp(-np.arange(n)/(.008*SR)),p+.06,.25,.15,.15)
n=int(.4*SR); put(flt(R.standard_normal(n),900,5000)*np.sin(np.linspace(0,np.pi,n))**2,p+.15,.035)
for d,g in((1.48,.9),(1.55,.7)): n=int(.05*SR); put(flt(R.standard_normal(n),1100,8500)*np.exp(-np.arange(n)/(.0045*SR)),p+d,g,0,.1)
tone([1047],.9,.22,.13,p+1.95); tone([1319],.9,.22,.13,p+2.07); tone([1568,2093],1.6,.42,.12,p+2.19); car(p+3.1,2.2,0.065,1)
# --- 上空へ
q=S('up'); T=60-q; s=tt(T); u=s/T; x=lambda:(nm(flt(pink(T),70,800))*(.8+.3*slow(T,4))+nm(flt(wn(T),900,6000))*.35*np.exp(-((u-.25)/.2)**2))*np.interp(u,[0,.06,.16,.4,.8,1],[0,.15,1.,.8,.45,0]); put(np.stack([x(),x()],1),q,.105); whoosh(q+.75,1.2,.16,400,4500); bed(city,q,q+2.2,.07,.05,1.8); put(np.sin(2*np.pi*np.cumsum(84-44*u)/SR)*np.interp(u,[0,.12,.3,1],[0,1,.7,0]),q,.045)
# --- 響き・整音
T=1.6; s=tt(T); ir=np.stack([flt(R.standard_normal(len(s)),250,6500)*np.exp(-s/.32) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); out+=.55*np.stack([fftconvolve(wet[:,i],ir[:,i])[:N] for i in(0,1)],1)
out=np.stack([flt(out[:,i],32) for i in(0,1)],1); out*=.9/np.sqrt(np.mean(out**2))*.16; out=np.tanh(out*1.15)/1.15
f=np.ones(N); f[:2400]=np.linspace(0,1,2400); f[-24000:]=np.linspace(1,0,24000); wavfile.write('../out/se_ns.wav' if NOSW else '../out/se.wav',SR,(np.clip(out*f[:,None],-.98,.98)*32767).astype(np.int16)); print({k:round(v[0],2) for k,v in ST.items()})
