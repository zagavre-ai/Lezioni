import os,json,subprocess,html,re
W='/tmp/claude-0/s/226553044079/scratchpad/lez'
KIT='/home/user/Lezioni/kit'
MATERIA='Laboratorio dei servizi enogastronomici · Settore Cucina'
TITOLO='La ristorazione'
EXE='/opt/pw-browsers/chromium'
FONTCSS='''
@font-face{font-family:Fig;src:local('Figtree'),local('Figtree Regular')}
@font-face{font-family:FigS;src:local('Figtree SemiBold')}
@font-face{font-family:FigB;src:local('Figtree Bold')}
@font-face{font-family:Bri;src:local('Bricolage Grotesque ExtraBold'),local('BricolageGrotesque-ExtraBold')}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Fig}
'''
def browser(p):
    return p.chromium.launch(executable_path=EXE,args=['--no-sandbox'])
def sh(c,**k): return subprocess.run(c,capture_output=True,text=True,**k)
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout)
def esc(s): return html.escape(s,quote=False)
ABBR=[('ASL','azienda sanitaria locale'),('LARN','livelli di assunzione di riferimento di nutrienti ed energia'),
 ('SCIA','segnalazione certificata di inizio attività'),('INPS','Istituto nazionale della previdenza sociale'),
 ('INAIL','Istituto nazionale per l\'assicurazione contro gli infortuni sul lavoro'),('SAB','somministrazione di alimenti e bevande'),
 ('IVA','imposta sul valore aggiunto'),('UNI/PdR','prassi di riferimento UNI')]
def espandi(testi):
    """aggiunge la spiegazione alla prima comparsa di ogni sigla nella slide (se non gia' spiegata nel testo)"""
    visti=set();out=[]
    for t in testi:
        for a,e in ABBR:
            m=re.search(r'(?<![A-Za-z/])'+re.escape(a)+r'(?![A-Za-z])',t,re.I if False else 0)
            if m and a not in visti and e.split()[0].lower() not in t.lower().replace('(','')[:0]+t.lower():
                if e.lower() in t.lower(): visti.add(a);continue
                t=t[:m.end()]+' (%s)'%e+t[m.end():];visti.add(a)
        out.append(t)
    return out
