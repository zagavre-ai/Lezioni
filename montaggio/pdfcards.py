import re,subprocess,json
def items():
    t=subprocess.run(['pdftotext','-layout','/tmp/claude-0/s/226553044079/scratchpad/mat/Lezione 9/Lezione 9 - La ristorazione.pdf','-'],capture_output=True,text=True).stdout
    L=[l.rstrip() for l in t.split('\n')]
    # togli intestazione
    out=[];cur=None;kind=None
    def flush():
        nonlocal cur
        if cur: out.append(cur.strip())
        cur=None
    for l in L[6:]:
        if not l.strip(): continue
        m=re.match(r'^\s*(?:-|\d+\.)\s+(.*)$',l)
        if m and (l.startswith(' ')):
            flush();cur=m.group(1);continue
        if cur is not None and l.startswith(' ') and not re.match(r'^\s*(?:-|\d+\.)\s',l):
            cur+=' '+l.strip();continue
        # riga di paragrafo (colonna 0) oppure continuazione di item con rientro 0
        if cur is not None and not l.startswith(' ') :
            # continuazione se l'item non e' concluso da punto/;
            if not re.search(r'[.;:]$',cur): cur+=' '+l.strip();continue
            # altrimenti nuovo paragrafo
            flush();cur=l.strip();continue
        if cur is None: cur=l.strip();continue
        cur+=' '+l.strip()
    flush()
    # dividi i paragrafi in frasi
    res=[]
    for it in out:
        parts=re.split(r'(?<=[a-zàèéìòù0-9\)])\.\s+(?=[A-ZÀÈÉÌÒÙ«])',it)
        for p in parts:
            p=p.strip()
            if not p: continue
            res.append(p)
    return res
if __name__=='__main__':
    r=items();print(len(r))
    for i,x in enumerate(r): print(i,len(x),x[:110])
