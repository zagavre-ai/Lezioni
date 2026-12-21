import subprocess,re
PDF='/tmp/claude-0/s/891877534189/scratchpad/w/s/SLIDE/LEZIONE 14.pdf'
def page(n):
    t=subprocess.run(['pdftotext','-f',str(n),'-l',str(n),PDF,'-'],capture_output=True,text=True).stdout
    t=t.replace('\x0c','')
    lines=t.strip().split('\n'); title=lines[0].strip()
    paras=[]
    for l in lines[1:]:
        l=l.strip()
        if not l: continue
        if re.match(r'^[A-ZÀ-Ü"][^:]{2,45}:\s',l) or not paras: paras.append(l)
        else: paras[-1]+=' '+l
    return title,paras
FIX=[("l'sovraccarico","il sovraccarico"),("serie TV","serie TV (televisione)")]
def fix(s):
    for a,b in FIX: s=s.replace(a,b)
    return s
# id -> (pdf page, card indexes, titolo, parole chiave)
S={
'S2':(2,[0,1,2],None,["industria culturale","Horkheimer e Adorno","Dialettica dell'Illuminismo","beni culturali","XIX secolo"]),
'S3a':(3,[0,1],None,["contraddizione apparente","produzione seriale","tecnica e arte","riproduzione"]),
'S3b':(3,[2],None,["impatto della tecnologia","riproduzione","diffusione"]),
'S4':(4,[0,1,2],None,["stampa popolare","The Sun","penny","feuilleton"]),
'S5a':(5,[0,1],"Il fumetto e l'avvento del cinema",["The Yellow Kid","balloons","fratelli Lumière"]),
'S5b':(5,[2,3],"L'evoluzione del cinema",["Georges Méliès","David W. Griffith","nickelodeon","intrattenimento di massa"]),
'S6':(6,[0,1,2],None,["Schopenhauer","fonografo","grammofono","etichette"]),
'S7':(7,[0,1,2],None,["consumi culturali","scolarizzazione","giovane","mass media"]),
'S8a':(8,[0,1],None,["bullet theory","teoria della pallottola","Scuola di Francoforte"]),
'S8b':(8,[2],None,["apocalittici","integrati","Umberto Eco"]),
'S9':(9,[0,1,2],None,["nuovi media","multimedialità","interattività"]),
'S10':(10,[0,1,2],None,["prosumer","producer + consumer","information overload"]),
'S11':(11,[0,1,2],None,["on demand","binge watching","lingua della rete","ipertesti"]),
}
ORD=list(S)
def get(sid):
    n,idx,tit,kw=S[sid]; t,p=page(n)
    return tit or t,[fix(p[i]) for i in idx],kw
