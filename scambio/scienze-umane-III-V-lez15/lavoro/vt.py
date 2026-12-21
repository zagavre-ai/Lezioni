import re,subprocess,json
V='/home/user/w/scambio/scienze-umane-III-V-lez15/vox/'
def dur(n): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V+n+'.wav'],capture_output=True,text=True).stdout)
def sil(n):
    o=subprocess.run(['ffmpeg','-nostats','-i',V+n+'.wav','-af','silencedetect=n=-38dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
    s=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)];e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
    return list(zip(s,e))
def sentences(n):
    txt=[x['testo'] for x in json.load(open('/home/user/w/scambio/scienze-umane-III-V-lez15/testi_voci.json')) if x['nome']==n][0]
    ss=[s.strip() for s in re.split(r'(?<=[.?])\s+',txt) if s.strip()]
    D=dur(n);sl=sil(n)
    a0=sl[0][1] if sl and sl[0][0]<0.05 else 0.0
    b0=sl[-1][0] if sl and sl[-1][1]>D-0.05 else D
    tot=sum(len(s) for s in ss);t=a0;out=[]
    for i,s in enumerate(ss):
        t1=t+(b0-a0)*len(s)/tot
        if i<len(ss)-1:
            c=[(a+b)/2 for a,b in sl if abs((a+b)/2-t1)<1.0 and a>a0+0.3]
            if c: t1=min(c,key=lambda x:abs(x-t1))
        out.append([s,round(t,2),round(t1,2)]);t=t1
    return out,D
