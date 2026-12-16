import numpy as np, librosa, subprocess, json, sys
from kokoro_onnx import Kokoro
K=Kokoro('/tmp/claude-0/tts/kokoro-v1.0.onnx','/tmp/claude-0/tts/voices-v1.0.bin'); SR=24000
def load(p):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32)
def trim(a,th=.01):
    j=np.where(np.abs(a)>th)[0]; return a[j[0]:j[-1]+1] if len(j) else a
def mf(a): return librosa.feature.mfcc(y=np.asarray(a,np.float32),sr=SR,n_mfcc=20)[1:]
def dist(x,y):
    if len(x)<2400 or len(y)<2400: return 9.0
    X,Y=mf(x)+1e-4,mf(y)+1e-4; D,wp=librosa.sequence.dtw(X,Y,metric='cosine'); return D[-1,-1]/len(wp)
def synth(text,v,lang,sp,ph=False):
    a,_=K.create(text,voice=v,speed=sp,lang=lang,is_phonemes=ph); return trim(np.asarray(a,np.float32))
if __name__=='__main__':
    a=load(sys.argv[1]); 
    for spec in sys.argv[2:]:
        t0,t1,term=spec.split(':'); seg=trim(a[int(float(t0)*SR):int(float(t1)*SR)])
        it=synth(term,'im_nicola','it',.95); en=synth(term,'bm_george','en-gb',.98)
        print(term, 'italian %.3f'%dist(seg,it), 'en-gb %.3f'%dist(seg,en), 'len seg/it/en %.2f %.2f %.2f'%(len(seg)/SR,len(it)/SR,len(en)/SR))
