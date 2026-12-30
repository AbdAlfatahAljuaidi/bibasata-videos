import sherpa_onnx as so, soundfile as sf, glob, json, cv2, numpy as np
d='model/sherpa-onnx-whisper-small/small-'
r=so.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='ar',num_threads=2)
T=json.load(open('timing.json'))
for n,s in enumerate(T):
  for i,p in enumerate(s['ph']):
    x,sr=sf.read(f'tts/{n:02d}_{i}.wav',dtype='float32'); x=np.concatenate([np.zeros(4000,'f'),x,np.zeros(8000,'f')])
    st=r.create_stream(); st.accept_waveform(sr,x); r.decode_stream(st); print(n,i,p[2],'=>',st.result.text)
