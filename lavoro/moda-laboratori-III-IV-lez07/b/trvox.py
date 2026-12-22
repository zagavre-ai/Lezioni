import glob,json,subprocess,os
for f in sorted(glob.glob('/home/user/w/vox/*.wav')):
    n=f[:-4]
    if os.path.exists(n+'.words.json'): continue
    subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',f,n+'_tr'],capture_output=True)
    d=json.load(open(n+'_tr.json'))
    segs=d['segmenti'] if isinstance(d,dict) and 'segmenti' in d else d
    w=[[p[0],p[1]] for s in segs for p in s['parole']]
    json.dump(w,open(n+'.words.json','w'))
    print(os.path.basename(n),len(w),flush=True)
