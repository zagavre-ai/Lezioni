import json, os, sys, re, subprocess, glob
from kore import *
from render import *
from pages import PAGES
MAT="Laboratorio dei servizi enogastronomici · Settore Cucina"
TX={v['nome']:v['testo'] for v in json.load(open('/work/wt-voci/scambio/alb-cucina-III-IV-lez05/testi_voci.json'))}
TITLES={1:"Identità e tutela del Made in Italy",2:"Nord-Ovest",3:"Nord-Est",4:"Centro Italia",5:"Abruzzo, Molise, Campania e Puglia",6:"Basilicata, Calabria, Sicilia e Sardegna"}
LEAD=0.7   # silenzio iniziale (per la dissolvenza)
TAIL=0.7
def finish(name,scene_html,scene,events,total,windows=None):
    """events=[(t,array)] audio; total=durata; rende video e audio"""
    n=int(round(total*30));total=n/30
    d=os.path.abspath(f'out/{name}')
    lst=render_scene(scene_html,scene,total,d,windows)
    concat_to_mp4(lst,f'out/{name}_v.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'out/{name}_v.mp4','-frames:v',str(n),'-c:v','copy',f'out/{name}_v2.mp4'])
    os.replace(f'out/{name}_v2.mp4',f'out/{name}_v.mp4')
    savewav(f'out/{name}_a.wav',mix(events,total))
    print(name,round(total,2),flush=True)
    return total
def title_card(k):
    j=jingle('titolo');tot=LEAD+len(j)/SR+1.5
    sc={'label':'ARGOMENTO %d'%k,'title':TITLES[k],'materia':MAT,'pagina':PAGES['tit'][k],'items':[],'tsize':108 if len(TITLES[k])<30 else 84}
    return finish(f'T{k}','/work/prod/blu.html',sc,[(LEAD,j)],tot)
def quiz_card(k):
    j=jingle('quiz');v=voice('QZ_INTRO');tot=0.5+3.3+len(v)/SR+TAIL
    sc={'label':'METTITI ALLA PROVA','title':'Quiz · '+TITLES[k],'materia':MAT,'pagina':PAGES['quiz'][k],'items':['Cinque domande','Per continuare serve almeno l\'<b>80%</b> di risposte giuste'],'tsize':88,'y0':560}
    return finish(f'Q{k}','/work/prod/blu.html',sc,[(0.5,j),(0.5+3.3,v)],tot)
IMG='/work/wt-voci/scambio/alb-cucina-III-IV-lez05/img/'
def img(n):
    p=IMG+n+'.png';return p if os.path.exists(p) else None
def split_sent(t):return [s.strip() for s in re.split(r'(?<=[.!?])\s+',t) if s.strip()]
def approf(k):
    v=voice(f'AN{k}');d=len(v)/SR;ss=sent_times(f'AN{k}',TX[f'AN{k}'])[1:]
    L=1.6;tv=voice('TORNA1');tot=L+d+0.8+len(tv)/SR+0.6
    cards=[{'t':L+t,'html':s} for s,t in ss]
    sc={'label':'APPROFONDIMENTO · '+TITLES[k].upper(),'title':TITLES[k],'materia':MAT,'pagina':PAGES['ap'][k],'img':img(f'IMG_A{k}_'+['marchi','nordovest','nordest','centro','sud','isole'][k-1]),'cards':cards,'dur':tot,'offT':L+d+0.2}
    ev=[(L,v),(L+d+0.8,tv)]
    return finish(f'AP{k}','/work/prod/ap.html',sc,ev,tot)
SG={'DOP':'denominazione di origine protetta','IGP':'indicazione geografica protetta','STG':'specialità tradizionale garantita'}
def note_sigle(t):
    return ' · '.join('%s, cioè %s'%(s,SG[s]) for s in SG if re.search(r'\b'+s+r'\b',t))
def pill(k):
    j=jingle('repaso');r=voice(f'R{k}');s=voice(f'S{k}');ds=len(s)/SR;dr=len(r)/SR
    t_r=2.0;t_s=t_r+dr+0.6;tot=t_s+ds+TAIL+0.3
    ss=sent_times(f'S{k}',TX[f'S{k}'])
    title=ss[0][0].rstrip('.');items=[x for x,_ in ss[1:]];times=[t_s+t for _,t in ss[1:]]
    sc={'label':'RIPASSO','title':title,'materia':MAT,'pagina':PAGES['pill'][k],'items':items,'itemT':times,'y0':430,'offT':t_s+ds+0.1,'tsize':80,'note':note_sigle(TX[f'S{k}'])}
    return finish(f'P{k}','/work/prod/blu.html',sc,[(0.3,j),(t_r,r),(t_s,s)],tot)


def times_or_even(name,text,total):
    try: return sent_times(name,text)
    except Exception:
        ss=split_sent(text);return [(x,total*i/len(ss)) for i,x in enumerate(ss)]
COVIMG=lambda:'/work/prod/img_clean/IMG_COPERTINA.png'
def cover_scene(circle,noanim=False):
    return {'label':MAT.upper(),'title':'Made in Italy','sub':'Settore Cucina','materia':MAT,'pagina':1,'img':COVIMG(),'circle':circle,'noanim':noanim}
def cover(_=0):
    v=voice('INTRO1');L=0.8;tot=L+len(v)/SR+0.8
    return finish('COP','/work/prod/cover.html',cover_scene(False),[(L,v)],tot)
def args(_=0):
    v=voice('INTRO_ARG');L=0.9;d=len(v)/SR;tot=L+d+1.2
    names=[TITLES[k] for k in range(1,7)]
    ts=[L+x-0.1 for x in (2.49,4.97,6.01,6.97,8.25,11.61)]
    try:
        j=json.load(open('/work/voc/INTRO_ARG.json'))
    except Exception: pass
    sc={'label':'GLI ARGOMENTI DI OGGI','title':'Made in Italy','materia':MAT,'pagina':2,'mode':'args','img':COVIMG(),'items':names,'itemT':ts,'circle':False}
    return finish('ARGS','/work/prod/cover.html',sc,[(L,v)],tot)
def gloss(_=0):
    v=voice('GL1');d=len(v)/SR;L=1.4;tot=L+d+0.9
    ss=times_or_even('GL1',TX['GL1'],d)
    terms=[(s,t) for s,t in ss if ': ' in s and not s.startswith('Ricorda')]
    items=['<b>%s</b>: %s'%tuple(s.split(': ',1)) for s,_ in terms];tt=[L+t for _,t in terms]
    n=5;pageOf=[i//n for i in range(len(items))];npg=(len(items)+n-1)//n
    pageT=[tt[p*n] for p in range(npg)]
    sc={'label':'GLOSSARIO','title':'Le parole chiave','materia':MAT,'pagina':PAGES['gloss'],'items':items,'itemT':tt,'pageOf':pageOf,'pageT':pageT,'pageTitle':['Le parole chiave · %d di %d'%(p+1,npg) for p in range(npg)],'y0':330,'offT':L+d+0.1,'tsize':80,'gap':14}
    return finish('GL','/work/prod/blu.html',sc,[(0.3,jingle('repaso')),(L+0.2,v)],tot)
def riep(_=0):
    v=voice('RF1');d=len(v)/SR;L=1.4;tot=L+d+0.9
    ss=times_or_even('RF1',TX['RF1'],d)
    items=[];tt=[];pageOf=[];pageT=[];pt=[];p=-1
    for s,t in ss:
        m=re.match(r'(Primo|Secondo|Terzo|Quarto|Quinto|Sesto) argomento: (.*)\.$',s)
        if m:
            p+=1;pageT.append(L+t);pt.append(m.group(2));continue
        if p>=0 and not s.startswith(('Ottimo','Ora mettiti')):
            items.append(s);tt.append(L+t);pageOf.append(p)
    sc={'label':'RIPASSO FINALE','title':'','materia':MAT,'pagina':PAGES['riep'],'items':items,'itemT':tt,'pageOf':pageOf,'pageT':pageT,'pageTitle':pt,'y0':400,'offT':L+d+0.1,'tsize':72,'gap':16,'note':note_sigle(TX['RF1'])}
    return finish('RF','/work/prod/blu.html',sc,[(0.3,jingle('repaso')),(L+0.2,v)],tot)
def ver(_=0):
    v=voice('VER_INTRO');tot=0.5+3.3+len(v)/SR+TAIL
    sc={'label':'VERIFICA FINALE','title':'Made in Italy','materia':MAT,'pagina':PAGES['ver'],'items':['Dieci domande','Per superarla serve almeno l\'<b>80%</b> di risposte giuste'],'tsize':110,'y0':560}
    return finish('FT','/work/prod/blu.html',sc,[(0.5,jingle('quiz')),(0.5+3.3,v)],tot)
def fin(_=0):
    v=voice('FIN1');L=1.0;tot=L+len(v)/SR+0.9
    sc={'label':'FINE DELLA LEZIONE','title':'Made in Italy','materia':MAT,'pagina':PAGES['fin'],'items':[],'tsize':120}
    return finish('FIN','/work/prod/blu.html',sc,[(0.3,jingle('finale')),(L+0.4,v)],tot)
if __name__=='__main__':
    for a in sys.argv[1:]:
        kind,k=a[0],int(a[1:] or 0)
        {'T':title_card,'Q':quiz_card,'A':approf,'P':pill,'C':cover,'S':args,'G':gloss,'R':riep,'V':ver,'F':fin}[kind](k)
