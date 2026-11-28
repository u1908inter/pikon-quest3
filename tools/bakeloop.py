# usage: bakeloop.py src.mp3 out.mp3 ls le  ― ループ境目を クロスフェードで 焼きこむ
import sys,subprocess,numpy as np
src,out,ls,le=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]);sr=44100
pcm=subprocess.run(['ffmpeg','-loglevel','error','-i',src,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout
x=np.frombuffer(pcm,dtype=np.float32).copy();a,b=int(ls*sr),int(le*sr);xf=int(0.8*sr);tail=int(0.3*sr)
t=np.linspace(0,np.pi/2,xf);fo,fi=np.cos(t),np.sin(t)
x[b-xf:b]=x[b-xf:b]*fo+x[a-xf:a]*fi
x[b:b+tail]=x[a:a+tail]
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','80k',out],input=x.tobytes(),check=True)
