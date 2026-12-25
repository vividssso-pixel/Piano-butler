import sherpa_onnx, soundfile as sf, numpy as np, sys, subprocess
D='/tmp/claude-0/asr/sherpa-onnx-whisper-base.en/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'base.en-encoder.int8.onnx',decoder=D+'base.en-decoder.int8.onnx',tokens=D+'base.en-tokens.txt',num_threads=2)
def load(path):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',path,'-ac','1','-ar','16000','/tmp/asr16.wav'],check=True)
    return sf.read('/tmp/asr16.wav',dtype='float32')
def hear(x,sr,a,b):
    y=x[int(a*sr):int(b*sr)]; s=rec.create_stream(); s.accept_waveform(sr,y); rec.decode_stream(s); return s.result.text.strip()
def env(x,sr,a,b,step=0.05):
    out=[]
    t=a
    while t<b:
        y=x[int(t*sr):int((t+step)*sr)]; out.append((round(t,2),float(np.sqrt((y*y).mean()+1e-12))))
        t+=step
    return out
if __name__=='__main__':
    path=sys.argv[1]; a=float(sys.argv[2]); b=float(sys.argv[3]); x,sr=load(path)
    e=env(x,sr,a,b)
    print(' '.join(f"{t:.2f}:{'#' if v>0.02 else ('+' if v>0.006 else '.')}" for t,v in e))
    t=a
    while t<b-0.6:
        print(f"from {t:.2f}:",hear(x,sr,t,b)[:70]); t+=0.2
