import sys,os,json
sys.path.insert(0,'.')
import lez,slide_html as H
W=os.environ.get('W','/tmp/claude-0/s/586711158675/scratchpad/w')
ids=list(lez.S)
CHK="(()=>{const c=[...document.querySelectorAll('.card')];return [Math.max(...c.map(x=>x.getBoundingClientRect().bottom)),Math.max(...c.map(x=>x.getBoundingClientRect().right)),document.querySelector('.ttl').getBoundingClientRect().height]})()"
with H.R() as r:
    for n,i in enumerate(ids):
        t,c,kw=lez.S[i];page=n+2
        k='%02d · %s'%(1+int(i[1])-1,'')
        arg={'1':0,'2':1,'3':2,'4':3,'5':None}[i[1]]
        kick=('%02d · %s'%(arg+1,lez.ARG[arg][0]) if arg is not None else 'Conclusioni')[:60]
        for lit in [None]+list(range(len(c))):
            out='%s/sl/%s_%s.png'%(W,i,'x' if lit is None else lit)
            b=r.png(H.slide_html(t,c,kw,lit,page,kick),out,CHK)
            if lit is None: print(i,'fondo',round(b[0]),'larg',round(b[1]),'titolo h',round(b[2]), '' if b[0]<=950 else 'TROPPO ALTA')
