import sys,json,time,os
sys.path.insert(0,'/tmp/claude-0/s/859877325679/scratchpad/w')
import render,plan
sc=json.load(open('scene_prof.json'));pz=json.load(open('piano.json'))['pezzi']
def run(i):
    out=f'pz/P{i}.mkv'
    if os.path.exists(out+'.ok'): return
    d=sc[str(i)]; p0=plan.PS[str(('P',i))]
    for k,s in enumerate(d['slides']): s['page']=p0+k
    a=pz[i]['a'];b=pz[i]['b'];dur=round((b-a)*30)/30
    t=time.time()
    n,shots=render.render_scene('prof.html',d,dur,out,audio=[dict(f='prof.wav',t=0,ss=round(a*30)/30,d=dur,fi=0.03,fo=0.04)],circle=('prof_circ.mp4',round(a*30)/30),fade=(0.3,0.3))
    open(out+'.ok','w').write(f'{n} {shots} {time.time()-t:.0f}s');print(i,n,shots,round(time.time()-t),'s',flush=True)
if __name__=='__main__':
    for a in sys.argv[1:]: run(int(a))
