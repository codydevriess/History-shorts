# Engine: voice (Kokoro), word captions, music, sound effects, rendering
import os, re, math, subprocess, json, sys
import numpy as np, cairocffi as cairo, soundfile as sf
from multiprocessing import Pool
W,H,FPS=1080,1920,30
SR=22050
MODELS=os.environ.get('MODELS',os.path.expanduser('~/shorts-models'))
FONT=os.environ.get('VFONT','Poppins')
def hexc(h,a=1): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))+(a,)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def pop(x):
    x=max(0,min(1,x)); return 0 if x==0 else 1+2.2*(x-1)**3+1.2*(x-1)**2
def tts(scenes,voice,speed):
    from kokoro_onnx import Kokoro
    import scipy.signal as sg
    kk=Kokoro(MODELS+'/kokoro-v1.0.onnx',MODELS+'/voices-v1.0.bin')
    def synth(x):
        a,r=kk.create(x,voice=voice,speed=speed,lang='en-gb' if voice[0]=='b' else 'en-us'); return sg.resample_poly(a,SR,r)
    return build(scenes,synth)
def build(scenes,synth):
    res=[]
    for s in scenes:
        buf=[np.zeros(int(.12*SR))]; words=[]; starts=[]
        for say,show in s['lines']:
            a=np.array(synth(say))
            nz=np.where(abs(a)>.01)[0]; a=a[nz[0]:nz[-1]+800]
            t0=sum(map(len,buf))/SR; starts.append(t0); dur=len(a)/SR
            ws=show.split(); wt=[len(w)+2+(4 if w[-1] in ',.!?:' else 0) for w in ws]; c=0
            for w,k in zip(ws,wt):
                words.append((w,t0+dur*c/sum(wt),t0+dur*(c+k)/sum(wt))); c+=k
            buf+=[a,np.zeros(int(.22*SR))]
        buf.append(np.zeros(int(s.get('hold',.1)*SR)))
        a=np.concatenate(buf); n=math.ceil(len(a)/SR*FPS); a=np.pad(a,(0,int(n*SR/FPS)-len(a)))
        res.append(dict(audio=a,words=words,starts=starts,frames=n))
    return res
def chunks(words):
    out=[];cur=[]
    for w in words:
        if cur and (sum(len(x[0])+1 for x in cur)+len(w[0])>17): out.append(cur);cur=[]
        cur.append(w)
        if w[0][-1] in '.!?,:': out.append(cur);cur=[]
    if cur: out.append(cur)
    return out
def text(c,s,x,y,size,fill,stroke=None,sw=0,align='c'):
    c.select_font_face(FONT,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w=c.text_extents(s)[4]; c.move_to(x-(w/2 if align=='c' else 0),y); c.text_path(s)
    if stroke: c.set_source_rgba(*hexc(stroke)); c.set_line_width(sw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgba(*hexc(fill)); c.fill(); return w
def caption(c,chs,t):
    act=[k for k in chs if k[0][1]<=t]
    if not act: return
    k=act[-1]; size=84
    c.select_font_face(FONT,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    sp=22; ws=[c.text_extents(w[0])[4] for w in k]; tot=sum(ws)+sp*(len(k)-1)
    f=min(1,900/tot); p=.9+.1*ease((t-k[0][1])/.1)
    c.save(); c.translate(W/2,1440); c.scale(f*p,f*p); x=-tot/2
    for w,wd in zip(k,ws):
        on=w[1]<=t<w[2]+.02
        text(c,w[0],x,0,size,'#ffc93c' if on else '#ffffff','#14202e',22,'l'); x+=wd+sp
    c.restore()
def frame(scene,info,t):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s)
    c.save(); scene['draw'](c,t,info['frames']/FPS,info['starts']); c.restore()
    caption(c,chunks(info['words']),t); return s
def _render(a):
    mod,i,info=a; scene=__import__(mod).SCENES[i]; out=f'out/s{i}.mp4'; tmp=f'out/tmp{i}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1',tmp],stdin=subprocess.PIPE)
    for f in range(info['frames']): p.stdin.write(bytes(frame(scene,info,f/FPS).get_data()))
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,out); return out
def render(mod,infos,only=None):
    with Pool(2) as P: P.map(_render,[(mod,i,dict(frames=x['frames'],words=x['words'],starts=x['starts'])) for i,x in enumerate(infos) if only is None or i in only],chunksize=1)
def bed(n,seed=1):
    # original generated music, no third-party rights
    out=np.zeros(n+SR*2); b=60/104; ch=[[57,60,64],[53,57,60],[48,55,64],[55,59,62]]
    def note(m,d,k):
        t=np.arange(int(d*SR))/SR; f=440*2**((m-69)/12)
        return sum(np.sin(2*np.pi*f*h*t)*a for h,a in((1,1),(2,.4),(3,.15)))*np.exp(-t*k)*np.minimum(1,t/.004)
    i=0
    while int(i*b/2*SR)<n:
        cc=ch[(i//8)%4]; p=int(i*b/2*SR)
        if i%8 in(0,5): x=note(cc[0]-12,1,4)*.5; out[p:p+len(x)]+=x[:len(out)-p]
        if i%2 or i%8==4:
            x=note(cc[[0,1,2,1][i%4]]+12,.5,9)*.32; out[p:p+len(x)]+=x[:len(out)-p]
        i+=1
    return out[:n]
def noise(d,lo,hi,seed=0):
    r=np.random.default_rng(seed).normal(size=int(d*SR)); F=np.fft.rfft(r); f=np.fft.rfftfreq(len(r),1/SR); F[(f<lo)|(f>hi)]=0
    x=np.fft.irfft(F,len(r)); return x/abs(x).max()
def finish(infos,sfx,name,moodcut=None):
    v=np.concatenate([x['audio'] for x in infos]); n=len(v); off=np.cumsum([0]+[x['frames']/FPS for x in infos])
    m=bed(n)
    if moodcut:
        g=np.ones(n)
        for i,(a,b) in moodcut.items():
            p,q=int((off[i]+a)*SR),int((off[i]+b)*SR); g[p:q]=.0
        k=np.ones(8001)/8001; g=np.convolve(g,k,'same'); m*=g
    mix=v/abs(v).max()*.85+m*.13
    for i,at,x,g in sfx:
        p=int((off[i]+at)*SR); e=min(n,p+len(x)); mix[p:e]+=x[:e-p]*g
    mix[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))
    sf.write('out/mix.wav',np.clip(mix,-1,1),SR)
    open('out/l.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(len(infos))))
    subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','out/l.txt','-i','out/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',name])
