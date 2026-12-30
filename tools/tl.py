import sherpa_onnx as so, numpy as np, difflib, re
from scipy.signal import resample_poly
d='model/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
def mk(): return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin'),num_threads=2)))
w='model/sherpa-onnx-whisper-small/small-'
def asr(): return so.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='ar',num_threads=2)
def say(t,text,sid,speed=1.0,steps=12):
    c=so.GenerationConfig(); c.sid=sid; c.speed=speed; c.num_steps=steps; c.extra={'lang':'ar'}
    a=t.generate(text,c); return np.array(a.samples,'f'),a.sample_rate
def hear(r,x,sr):
    y=np.concatenate([np.zeros(sr//4,'f'),x,np.zeros(sr//2,'f')]); s=r.create_stream(); s.accept_waveform(sr,y.astype('f')); r.decode_stream(s); return s.result.text
def norm(s): 
    s=re.sub('[\u064b-\u0652\u0670]','',s); s=re.sub('[أإآٱ]','ا',s).replace('ى','ي').replace('ة','ه'); return re.sub('[^\u0600-\u06ff ]|[،؟؛]','',s).replace(' ','')
def score(a,b): return difflib.SequenceMatcher(None,norm(a),norm(b),autojunk=False).ratio()
