import sherpa_onnx as s,numpy as np
D='/home/claude/kit/tts/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
_t=None
def tts():
    global _t
    if _t is None:
        m=s.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin')
        _t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=m,num_threads=2,provider='cpu')))
    return _t
def say(text,sid,speed=1.,steps=16,lang='en',seed=None):
    g=s.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra={'lang':lang}
    a=tts().generate(text,g);return np.array(a.samples,np.float32),a.sample_rate
if __name__=='__main__':
    import soundfile as sf
    from numpy.fft import rfft
    print('speakers',tts().num_speakers)
    for i in range(tts().num_speakers):
        a,sr=say("It's three oh three in the morning. Daniel is home alone. And someone is knocking on his door.",i);sf.write(f's{i}.wav',a,sr)
        f=[]
        for k in range(0,len(a)-2048*2,1024):
            x=a[k:k+4096]*np.hanning(4096)
            if abs(x).max()<.05:continue
            c=np.correlate(x,x,'full')[4095:];lo,hi=int(sr/380),int(sr/60);p=lo+np.argmax(c[lo:hi])
            if c[p]>.4*c[0]:f.append(sr/p)
        f=np.array(f);print(i,sr,round(len(a)/sr,2),'pitch',round(np.median(f)),'range st',round(12*np.log2(np.percentile(f,90)/np.percentile(f,10)),1))
