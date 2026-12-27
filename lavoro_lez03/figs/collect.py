import sys,glob,importlib,json,re
sys.path.insert(0,'/home/user/work/figs')
out=[];allf={}
for f in sorted(glob.glob('fig_t*.py'),key=lambda x:int(re.findall(r'\d+',x)[0])):
    m=importlib.import_module(f[:-3])
    for F in m.FIGS:
        steps,fr,say=F['build']()
        v=F['voice']
        out.append({'nome':v,'testo':say}); allf[F['slug']]=dict(title=F['title'],voice=v,n=len(steps),parole=len(say.split()))
json.dump(out,open('testi_figure.json','w'),ensure_ascii=False,indent=1)
json.dump(allf,open('figure.json','w'),ensure_ascii=False,indent=1)
print(len(out),'figure',sum(x['parole'] for x in allf.values()),'parole')
bad=[k for k,v in allf.items() if v['parole']>230 or v['parole']<15]; print('lunghe/corte',bad)
