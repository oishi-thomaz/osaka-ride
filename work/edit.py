"冒頭を詰めた版。描いたコマと音を (クリップ, 開始, 終了, 速さ) で並べ替えてつなぐ"
import sys,os,subprocess as sp,cv2,numpy as np
from scipy.io import wavfile
from clips import L
src,dst=sys.argv[1:3]; n={c:k for c,_,_,k in L}; st={};a=0
for c,_,_,k in L: st[c]=a; a+=k
full=lambda c:(c,0,n[c],1)
E=[('l_shinsekai',48,66,1),('d_castle',38,56,1),('j_usj',26,44,1),
   ('open',12,156,2.2),('walk',66,86,1),('unlock',28,70,1),('go',22,52,1)]
E+=[full(c) for c in('c_dotonbori','b_kokaido','d_castle','l_shinsekai','k_amemura','e_midosuji','f_sky','g_tsutenkaku','j_usj','h_drone','arrive','photo','up')]
SWG=float(os.environ.get('SWG','.13')); sr,w=wavfile.read('../out/se_ns_n.wav'); w=w.astype(np.float32)/32768; X=int(.03*sr); F=[];A=[];t=0
for c,p,q,v in E:
    m=round((q-p)/v); F+=[f'{src}/{c}/{min(n[c]-1,int(p+i*v)):04d}.jpg' for i in range(m)]
    k=m*sr//30+X; idx=(st[c]+p)/30*sr+np.arange(k)*v; g=np.stack([np.interp(idx,np.arange(len(w)),w[:,j],right=0) for j in(0,1)],1); r=np.sqrt(np.linspace(0,1,X))[:,None]; g[:X]*=r; g[-X:]*=r[::-1]; A.append((t*sr//30,g)); print(f'{t/30:5.2f}s {c}'); t+=m
o=np.zeros((t*sr//30+X,2),np.float32)
for i,g in A: o[i:i+len(g)]+=g
from scipy.signal import butter,sosfilt
rg=np.random.default_rng(5); sos=butter(3,[2600,11000],'band',fs=sr,output='sos')
for i,_ in A[1:]: # 切り替わりの軽い音
    m=int(.2*sr); u=np.linspace(0,1,m); x=sosfilt(sos,rg.standard_normal(m))*np.sin(np.pi*u**.75)**2*SWG; p=-.45+.9*u; j=i-int(.09*sr); o[j:j+m]+=np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)
o=o[:t*sr//30]; wavfile.write('/tmp/ed.wav',sr,(np.clip(o,-.98,.98)*32767).astype(np.int16)); print('total',t,t/30)
if dst=='-': sys.exit()
if 'LIM' in os.environ: F=F[:int(os.environ['LIM'])]
p=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','30','-i','-','-i','/tmp/ed.wav','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-maxrate','16M','-bufsize','32M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',dst],stdin=sp.PIPE)
for i,f in enumerate(F):
    a=cv2.imread(f); g=min(1,(len(F)-1-i)/24)
    if g<1: a=cv2.convertScaleAbs(a,alpha=max(0,g))
    p.stdin.write(a.tobytes())
p.stdin.close(); sys.exit(p.wait())
