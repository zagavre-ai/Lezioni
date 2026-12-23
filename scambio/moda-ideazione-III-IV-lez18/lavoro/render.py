import json,subprocess,sys,os,glob
from playwright.sync_api import sync_playwright
W='/tmp/claude-0/s/859877325679/scratchpad/w/'
EXE=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome')[0]
def render_scene(html,data,dur,out,audio=(),circle=None,fps=30,fade=(0.3,0.3)):
    """html: scena con setData(d) e render(t)->firma. audio: [{f,t,ss,d,g,fi,fo}] (t=inizio nella scena, ss=taglio nel file, d=durata max, g=dB).
    circle=(file,ss) overlay del tondo. scrive out (.mkv: video x264 crf14 + audio pcm stereo 48k), durata esatta in fotogrammi."""
    n=int(round(dur*fps)); dur=n/fps
    cmd=['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-i','-']
    k=1;fc=[]
    vin='[0:v]'
    if circle:
        cmd+=['-ss',f'{circle[1]:.4f}','-t',f'{dur:.4f}','-i',circle[0],'-loop','1','-framerate',str(fps),'-i',W+'mask270.png']
        fc.append('[1:v][2:v]alphamerge[c];[0:v][c]overlay=1560:120:shortest=1[ov]');vin='[ov]';k=3
    vf=[]
    if fade and fade[0]: vf.append(f'fade=t=in:st=0:d={fade[0]}')
    if fade and fade[1]: vf.append(f'fade=t=out:st={dur-fade[1]:.3f}:d={fade[1]}')
    fc.append(f'{vin}{",".join(vf) if vf else "null"}[v]')
    labs=[]
    for i,a in enumerate(audio):
        cmd+=['-i',a['f']]
        f=f'[{k+i}:a]aresample=48000,aformat=channel_layouts=stereo'
        if a.get('ss'): f+=f",atrim=start={a['ss']:.4f}"
        if a.get('d'): f+=f",atrim=end={a.get('ss',0)+a['d']:.4f}" if a.get('ss') else f",atrim=end={a['d']:.4f}"
        f+=",asetpts=PTS-STARTPTS"
        if a.get('g'): f+=f",volume={a['g']}dB"
        fi=a.get('fi',0.03);fo=a.get('fo',0.03)
        dd=a.get('d')
        if fi: f+=f",afade=t=in:d={fi}"
        if fo:
            L=dd if dd else None
            if L: f+=f",afade=t=out:st={max(0,L-fo):.3f}:d={fo}"
        f+=f",adelay={int(a.get('t',0)*1000)}|{int(a.get('t',0)*1000)}[a{i}]"
        fc.append(f);labs.append(f'[a{i}]')
    if labs: fc.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0:duration=longest,apad,atrim=0:{dur:.4f}[A]')
    cmd+=['-filter_complex',';'.join(fc),'-map','[v]']
    if labs: cmd+=['-map','[A]','-c:a','pcm_s16le','-ar','48000']
    else:
        cmd=cmd[:]  # senza audio: aggiunge silenzio
    cmd+=['-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-r',str(fps),out]
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=EXE,args=['--no-sandbox','--allow-file-access-from-files']); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+W+'scene/'+html); pg.wait_for_timeout(300)
        pg.evaluate(f'setData({json.dumps(data)})'); pg.wait_for_timeout(700); pg.evaluate('document.fonts.ready.then(()=>1)'); pg.evaluate('typeof relayout==="function"&&relayout()'); pg.wait_for_timeout(200)
        ff=subprocess.Popen(cmd,stdin=subprocess.PIPE)
        last=None;buf=None;shots=0
        for i in range(n):
            sig=pg.evaluate(f'render({i/fps})')
            if sig!=last or buf is None:
                buf=pg.screenshot(type='png');last=sig;shots+=1
            try: ff.stdin.write(buf)
            except BrokenPipeError: break
        ff.stdin.close();rc=ff.wait();br.close()
    assert rc==0,'ffmpeg rc %d'%rc
    return n,shots
