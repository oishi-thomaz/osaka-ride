cd /home/claude/osaka-ride/work; python3 sound.py && cd ../out && ffmpeg -y -v error -i se.wav -af loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000 se_n.wav && ffmpeg -hide_banner -i se_n.wav -af ebur128 -f null - 2>&1 | grep -E "I:|LRA:" | tail -2; ffmpeg -y -v error -i se_n.wav -lavfi showspectrumpic=s=1500x420:legend=0:fscale=log se.png; ffmpeg -y -v error -i se_n.wav -lavfi showwavespic=s=1500x200:split_channels=0 sew.png; python3 - <<'E'
import cv2,numpy as np,sys,wave
a=cv2.imread('se.png');b=cv2.imread('sew.png');cv2.imwrite('/tmp/se.jpg',np.vstack([a,cv2.resize(b,(a.shape[1],200))]))
w=wave.open('se_n.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).mean(1)/32768
sys.path.insert(0,'../work')
from clips import L
t=0
for c,_,_,n in L: s=x[int(t/30*48000):int((t+n)/30*48000)];print(c,round(20*np.log10(np.sqrt((s**2).mean())),1),round(20*np.log10(abs(s).max()),1));t+=n
E
