# -*- coding: utf-8 -*-
from lib import *
from voci import V
from g import CSS,logo
LEAD=0.8;TAIL=1.0
BASE=CSS+'''
.k{position:absolute;left:80px;top:150px;font-weight:700;font-size:24px;letter-spacing:3px;color:#2060AF}
.t{position:absolute;left:80px;top:190px;font-family:'Bricolage Grotesque';font-weight:800;font-size:68px;width:1760px}
.col{position:absolute;top:360px;width:540px;height:520px;border-radius:26px;background:#fff;border:3px solid #E1E6EF;box-shadow:0 12px 30px rgba(60,75,110,.15);padding:30px 34px;text-align:center}
.col h3{font-family:'Bricolage Grotesque';font-weight:800;font-size:46px;color:#2060AF;margin:14px 0}
.col p{font-size:34px;line-height:1.3;font-weight:500;margin-top:10px}
.col svg{width:170px;height:170px}
.strip{position:absolute;left:80px;width:1760px;border-radius:22px;background:#FFF2C2;border:4px solid #FFE600;padding:22px 36px;font-size:40px;font-weight:700;text-align:center}
.row{position:absolute;left:80px;width:1760px;height:96px;display:flex;align-items:center;gap:30px;font-size:36px}
.pole{flex:0 0 560px;height:84px;border-radius:42px;background:#EEF3FB;border:3px solid #2060AF;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:36px}
.dsc{flex:1;font-size:30px;color:#0B1530;text-align:center;font-weight:500}
.ft3{position:absolute;left:80px;top:1000px;font-weight:700;font-size:22px;letter-spacing:3px;color:#2060AF}
.chip{position:absolute;border-radius:22px;border:4px solid;padding:18px 26px;font-size:38px;font-weight:700;text-align:center}
'''
def page(title,body): 
    return f'<html><head><meta charset="utf-8"><style>{BASE}</style></head><body>{logo()}<div class="rule"></div><div class="k">APPROFONDIMENTO</div><div class="t">{title}</div>{body}<div class="fl"></div><div class="ft3">PSICOLOGIA</div></body></html>'
ICO={'op':'<svg viewBox="0 0 100 100"><circle cx="50" cy="58" r="30" fill="#E8503A"/><path d="M50 28 C50 14 58 10 66 8" stroke="#2E7D32" stroke-width="6" fill="none"/><ellipse cx="62" cy="16" rx="12" ry="6" fill="#43A047"/></svg>',
 'ic':'<svg viewBox="0 0 100 100"><path d="M6 50 Q50 8 94 50 Q50 92 6 50Z" fill="#fff" stroke="#2060AF" stroke-width="6"/><circle cx="50" cy="50" r="16" fill="#2060AF"/><circle cx="50" cy="50" r="6" fill="#0B1530"/></svg>',
 'si':'<svg viewBox="0 0 100 100"><text x="50" y="70" text-anchor="middle" font-family="Bricolage Grotesque" font-weight="800" font-size="64" fill="#2060AF">Aa</text></svg>'}
def ap1(n):
    cols=[('OPERATIVA','op','azione e manipolazione concreta','es. sbucciare la frutta'),('ICONICA','ic','immagini, percezione visiva, disegni',''),('SIMBOLICA','si','linguaggio, simboli astratti, parole','')]
    b=''
    for i in range(min(max(n-1,0),3)):
        c=cols[i];b+=f'<div class="col" style="left:{80+i*610}px">{ICO[c[1]]}<h3>{c[0]}</h3><p>{c[2]}</p><p style="color:#2060AF">{c[3]}</p></div>'
    if n==5: b+='<div class="strip" style="top:910px;font-size:34px">Le fiabe · una parola astratta come «virtù»</div>'
    if n>=6: b+='<div class="strip" style="top:910px">Prima si agisce → poi si guarda → infine si usano le parole</div>'
    return page('Le tre rappresentazioni di Jerome Bruner',b)
def ap2(n):
    R=[('Dipendente dal campo','Indipendente dal campo','si fa influenzare dal contesto','isola i singoli elementi'),('Globale','Analitico','guarda l\'insieme','guarda i dettagli'),('Visuale','Verbale','immagini e schemi','parole e lettura'),('Impulsivo','Riflessivo','decisioni rapide, più errori','tempi più lunghi, più precisione'),('Sistematico','Intuitivo','una variabile alla volta','ipotesi globale da verificare'),('Convergente','Divergente','una sola soluzione, logica','risposte originali, creative')]
    b='';
    if n>=1: pass
    for i in range(min(max(n-2,0),6)):
        a,c,d1,d2=R[i];y=300+i*112
        b+=f'<div class="row" style="top:{y}px"><div class="pole">{a}</div><div class="dsc">{d1} ⟷ {d2}</div><div class="pole">{c}</div></div>'
    if n<=2: b='<div class="strip" style="top:420px;background:#EEF3FB;border-color:#2060AF;font-size:42px">Lo stile cognitivo: tendenza costante e stabile a usare un certo tipo di strategie per elaborare le informazioni</div>'
    return page('Lo stile cognitivo: sei coppie',b)
def ap3(n):
    b=''
    if n>=1:
        b+='<div style="position:absolute;left:80px;top:300px;font-size:34px;font-weight:700">Studio massivo</div><div style="position:absolute;left:80px;top:345px;width:1700px;height:50px;border-radius:12px;background:#E8503A"></div>'
        b+='<div style="position:absolute;left:80px;top:430px;font-size:34px;font-weight:700">Apprendimento distribuito</div>'
        for i in range(7): b+=f'<div style="position:absolute;left:{80+i*250}px;top:475px;width:200px;height:50px;border-radius:12px;background:#2060AF"></div>'
    if n>=2: b+='<div class="chip" style="left:80px;top:570px;background:#DCEEFF;border-color:#1F5FD6">15 minuti di pausa ogni ora</div>'
    if n>=3: b+='<div class="chip" style="left:80px;top:690px;background:#FFF2C2;border-color:#B07A00">Obiettivi: traguardi realistici, a piccole tappe (es. pagine da studiare)</div>'
    if n>=4: b+='<div class="chip" style="left:80px;top:810px;background:#EADFF7;border-color:#6A35C9">Monitoraggio: registrare i progressi compiuti</div>'
    if n>=5:
        for i,t in enumerate(['Appunti','Organizzatori anticipati','Riassunti','Mappe concettuali']): b+=f'<div class="chip" style="left:{80+i*440}px;top:920px;font-size:32px;background:#DDF3E4;border-color:#1E8A4C">{t}</div>'
    return page('Organizzare il tempo e facilitare lo studio',b)
def ap4(n):
    b=''
    if n>=1: b+='<div style="position:absolute;left:80px;top:300px;width:1760px;height:90px;border-radius:45px;border:4px solid #2060AF;background:#F4F7FC;font-size:36px;padding:22px 40px;font-weight:500">🔍&nbsp; poche parole chiave ben selezionate</div>'.replace('🔍&nbsp;','')
    Pr=[('1','Vagliare le informazioni','la Rete non coincide con la realtà oggettiva'),('2','Vagliare le fonti','siti istituzionali o competenti'),('3','Confrontare le fonti','più siti concordano sulla stessa notizia'),('4','Attenzione agli errori','ortografia dei testi online')]
    for i in range(4):
        if n>=i+2 or (n>=2 and False):
            pass
    for i in range(4):
        if n>=i+3:
            x=80+(i%2)*890;y=430+(i//2)*210;a,t,d=Pr[i]
            b+=f'<div class="col" style="left:{x}px;top:{y}px;width:860px;height:180px;padding:20px 30px;text-align:left"><div style="font-family:Bricolage Grotesque;font-weight:800;font-size:40px;color:#2060AF">{a} · {t}</div><p style="margin-top:6px">{d}</p></div>'
    if n==2: b+='<div class="strip" style="top:500px;background:#EEF3FB;border-color:#2060AF">Quattro principi per una ricerca online sicura</div>'
    if n>=7: b+='<div class="strip" style="top:880px">Motore di ricerca, non motore di verità</div>'
    return page('Il supporto della tecnologia e della rete',b)
AP={'AP1_APPROF':(ap1,['Secondo Jerome Bruner','Il primo è la rappresentazione operativa','Il secondo è la rappresentazione iconica','Il terzo è la rappresentazione simbolica','Le fiabe, per esempio','Prima si agisce']),
 'AP2_APPROF':(ap2,['Lo stile cognitivo è','Si divide in sei coppie','Dipendente o indipendente','Globale o analitico','Visuale o verbale','Impulsivo o riflessivo','Sistematico o intuitivo','Convergente o divergente']),
 'AP3_APPROF':(ap3,['Studiare poco ogni giorno','Per esempio quindici','Poi serve pianificare','Infine il monitoraggio','E per facilitare lo studio']),
 'AP4_APPROF':(ap4,['Internet e i motori','Per una ricerca online sicura','Vagliare le informazioni','Vagliare le fonti','Confrontare le fonti','Attenzione agli errori','La rete è un motore'])}
def build(name):
    fn,ph=AP[name];wav,d,words,real=voice(name,V[name]);T=[t+LEAD for t in find_times(words,ph,d)]
    if name=='AP2_APPROF': ph2=ph  # stati: 0 definizione, poi 1..
    total=LEAD+d+TAIL;NF=frames(total);jobs=[];kf=[]
    # stato 0 (vuoto) e stati 1..len
    states=len(ph)
    pf=lambda i:f'{W}/png/ap_{name}_{i}.png'
    for i in range(states+1):
        jobs.append({'html':f'{W}/g/h/ap_{name}_{i}.html','png':pf(i)});open(jobs[-1]['html'],'w').write(fn(i))
    render(jobs)
    kf=[(0,pf(0),0)]+[(T[i],pf(i+1),8) for i in range(states)]
    seq_list(kf,NF,f'{W}/au/{name}_seq.txt');au=f'{W}/au/{name}.wav';mix([(wav,LEAD,0)],total,au);scene_white(name,f'{W}/au/{name}_seq.txt',au,NF);print(name,round(total,1),real)
if __name__=='__main__':
    for n in sys.argv[1:]: build(n)
