cd /home/claude/osaka-ride/work; python3 sound_su.py && cd ../out && ffmpeg -y -v error -i se_su.wav -af loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000 se_su_n.wav && ffmpeg -hide_banner -i se_su_n.wav -af ebur128 -f null - 2>&1 | grep -E "I:|LRA:" | tail -2; ffmpeg -y -v error -i se_su_n.wav -lavfi showspectrumpic=s=1500x420:legend=0:fscale=log se.png; cp se.png /tmp/se.png; python3 - <<'E'
import numpy as np,sys,wave
w=wave.open('se_su_n.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).mean(1)/32768; print(len(x)/48000)
sys.path.insert(0,'../work')
from edit_su import E
t=0
for c,a,b in E: n=b-a;s=x[int(t/30*48000):int((t+n)/30*48000)];print(f'{t/30:5.2f}',c,round(20*np.log10(np.sqrt((s**2).mean())),1),round(20*np.log10(abs(s).max()),1));t+=n
E
