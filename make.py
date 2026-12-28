"""python3 make.py <episode> sheet | full | speech
sheet  : voice + two test frames per scene -> out/sheet.png (LOOK at it before full)
full   : render -> videos/<episode>.mp4, plus out/check.png
speech : transcribe the voice-over to catch mispronunciations"""
import sys,os,pickle,subprocess
R=os.path.dirname(os.path.abspath(__file__)); os.chdir(R); sys.path[:0]=[R,R+'/episodes']; os.makedirs('out',exist_ok=True)
from engine import *
ep,cmd=sys.argv[1:3]; M=__import__(ep); pk=f'out/{ep}.pkl'
if cmd=='sheet' or not os.path.exists(pk):
    x=tts(M.SCENES,'am_michael',1.05); pickle.dump(x,open(pk,'wb'))
x=pickle.load(open(pk,'rb')); print('seconds:',round(sum(q['frames'] for q in x)/FPS,1))
if cmd=='sheet':
    n=len(x); S=cairo.ImageSurface(cairo.FORMAT_RGB24,270*n,960); c=cairo.Context(S); c.scale(.25,.25)
    for i,(s,q) in enumerate(zip(M.SCENES,x)):
        for r,f in enumerate((.38,.86)): c.set_source_surface(frame(s,q,q['frames']/FPS*f),i*1080,r*1920); c.paint()
    S.write_to_png('out/sheet.png')
elif cmd=='full':
    render(ep,x); os.makedirs('videos',exist_ok=True); o=f'videos/{ep}.mp4'
    finish(x,M.sfx(x) if hasattr(M,'sfx') else [],o,{i:(0,x[i]['frames']/FPS) for i in getattr(M,'QUIET',[])})
    d=sum(q['frames'] for q in x)/FPS
    subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',o,'-vf',f'fps={20/d},scale=216:-1,tile=10x2','-frames:v','1','out/check.png']); print(o,os.path.getsize(o)//1024,'KB')
elif cmd=='speech':
    import sherpa_onnx as so
    d=MODELS+'/sherpa-onnx-whisper-small/small-'
    r=so.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='en',num_threads=2)
    for q in x:
        s=r.create_stream(); s.accept_waveform(SR,q['audio'].astype('float32')); r.decode_stream(s); print('-',s.result.text.strip())
