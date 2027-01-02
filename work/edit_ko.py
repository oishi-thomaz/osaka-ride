"神戸版の並び。冒頭に見せ場を3つ差し込む。 edit_ko.py コマの場所 出力"
from clips import O
HOOK=[('ko_steak',22,40),('ko_nankin',28,46),('ko_harbor',28,46)]
E=HOOK+[(c,34 if c=='kb_up' else 0,n) for c,_,_,n in O] # 上昇は動き出しから使う
if __name__=='__main__':
    import sys,os,subprocess as sp,cv2,numpy as np
    src,dst=sys.argv[1:3]; F=[f'{src}/{c}/{i:04d}.jpg' for c,a,b in E for i in range(a,b)]; miss=[f for f in F if not os.path.exists(f)]; print(len(F),len(F)/30,'missing',len(miss),miss[:3]); 
    if miss: sys.exit(1)
    p=sp.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','30','-i','-','-i','../out/se_ko_n.wav','-vf','scale=out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-maxrate','16M','-bufsize','32M','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-t',str(len(F)/30),dst],stdin=sp.PIPE)
    for i,f in enumerate(F):
        a=cv2.imread(f); g=min(1,(len(F)-1-i)/24)
        if g<1: a=cv2.convertScaleAbs(a,alpha=max(0,g))
        p.stdin.write(a.tobytes())
    p.stdin.close(); sys.exit(p.wait())
