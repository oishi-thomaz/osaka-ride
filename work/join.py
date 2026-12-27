"描いたコマを並び順につないで60秒の動画にする。 join.py コマの場所 出力 [開始 終了]"
import sys,os,subprocess as sp,cv2,numpy as np
from clips import L
src,dst=sys.argv[1:3]; F=[f'{src}/{c}/{i:04d}.jpg' for c,_,_,n in L for i in range(n)]; miss=[f for f in F if not os.path.exists(f)]; print(len(F),'missing',len(miss),miss[:4])
if miss and len(sys.argv)<4: sys.exit(1)
p=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','30','-i','-','-i',f'{os.path.dirname(os.path.abspath(__file__))}/../out/se_n.wav','-c:v','libx264','-preset','slow','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-t','60',dst],stdin=sp.PIPE)
n=len(F)
for i,f in enumerate(F):
    a=cv2.imread(f) if os.path.exists(f) else np.zeros((1280,720,3),np.uint8); g=min(1,(i+1)/6,(n-1-i)/24)
    if g<1: a=cv2.convertScaleAbs(a,alpha=max(0,g))
    p.stdin.write(a.tobytes())
p.stdin.close(); sys.exit(p.wait())
