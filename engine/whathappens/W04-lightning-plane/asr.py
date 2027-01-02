import sherpa_onnx as s,glob,soundfile as sf,sys
from scipy.signal import resample_poly
g=lambda p:[x for x in glob.glob('asr/*/'+p)][0]
r=s.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'),decoder=g('*decoder.int8.onnx'),tokens=g('*tokens.txt'))
a,sr=sf.read('chk.wav');
for x,y in((0,16.4),(16.4,31.6),(31.6,51)):
    st=r.create_stream();st.accept_waveform(16000,a[int(x*16000):int(y*16000)]);r.decode_stream(st);print(st.result.text)
