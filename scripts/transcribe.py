"""用法: python3 transcribe.py 输出目录 媒体文件...  本地转写，每个文件输出 <id>.txt（带时间戳）"""
import sys,os,time
sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'.local/lib'))
import numpy as np,av,sherpa_onnx as so
from multiprocessing import Pool
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'.local'); SR=16000; T=1
def init():
    global rec
    rec=so.OfflineRecognizer.from_sense_voice(model=R+'/sv/model.int8.onnx',tokens=R+'/sv/tokens.txt',use_itn=True,num_threads=T,language='auto')
def audio(p):
    out=[]
    with av.open(p) as c:
        rs=av.AudioResampler(format='s16',layout='mono',rate=SR)
        for f in c.decode(audio=0): out+=[x.to_ndarray().reshape(-1) for x in rs.resample(f)]
        out+=[x.to_ndarray().reshape(-1) for x in rs.resample(None)]
    return np.concatenate(out).astype(np.float32)/32768
def one(a):
    p,d=a; t=time.time(); n=os.path.basename(p).split('.')[0]
    try:
        x=audio(p); cfg=so.VadModelConfig(); cfg.silero_vad.model=R+'/silero_vad.onnx'; cfg.silero_vad.min_silence_duration=0.35; cfg.silero_vad.max_speech_duration=20; cfg.sample_rate=SR
        v=so.VoiceActivityDetector(cfg,buffer_size_in_seconds=60); L=[]
        def drain():
            while not v.empty():
                s=rec.create_stream(); q=v.front; s.accept_waveform(SR,q.samples); st=q.start/SR; rec.decode_stream(s)
                if s.result.text.strip(): L.append(f'[{int(st//60):02d}:{int(st%60):02d}] {s.result.text.strip()}')
                v.pop()
        for i in range(0,len(x),512):
            v.accept_waveform(x[i:i+512]); drain()
        v.flush(); drain()
        open(f'{d}/{n}.txt.tmp','w').write('\n'.join(L)+'\n'); os.replace(f'{d}/{n}.txt.tmp',f'{d}/{n}.txt')
        return n,f'{len(x)/SR:.0f}s音频',f'{time.time()-t:.0f}s用时',f'{sum(map(len,L))}字'
    except Exception as e: return n,'失败',repr(e)[:150]
if __name__=='__main__':
    d=sys.argv[1]; os.makedirs(d,exist_ok=True)
    with Pool(int(os.environ.get("W","3")),init) as P:
        for r in P.imap_unordered(one,[(p,d) for p in sys.argv[2:]]): print(*r,flush=True)
