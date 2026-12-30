import sherpa_onnx as so, glob, re, difflib
D=glob.glob('model/sherpa-onnx-omnilingual*')[0]+'/'
def mk2(): return so.OfflineRecognizer.from_omnilingual_asr_ctc(model=glob.glob(D+'*.onnx')[0],tokens=D+'tokens.txt',num_threads=2)
