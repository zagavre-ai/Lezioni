import json,re,difflib,sys
M='/home/user/work/mat'
g=json.load(open('/home/user/work/lavoro/moda-tecnologie-III-lez08/trascr.json'))
p=json.load(open(M+'/asr.json'))
norm=lambda w:re.sub(r"[^\wàèéìòù]",'',w.lower())
# parole parakeet
PW=[]
for s in p:
    cur=None
    for t,tok in s['parole']:
        if tok.startswith(' ') or cur is None:
            if cur:PW.append(cur)
            cur=[t,tok.strip(),t]
        else: cur[1]+=tok;cur[2]=t
    if cur:PW.append(cur)
# parole gemini con flag fine frase
GW=[]
for s in g:
    for w in s['t'].split():
        GW.append(w)
gn=[norm(w) for w in GW];pn=[norm(w[1]) for w in PW]
sm=difflib.SequenceMatcher(None,gn,pn,autojunk=False)
T=[None]*len(GW)
for a,b,n in sm.get_matching_blocks():
    for k in range(n):T[a+k]=PW[b+k][0]
# anche gemini segment start come vincolo grossolano: interpolazione
idx=[i for i,t in enumerate(T) if t is not None]
print('parole gemini',len(GW),'ancorate',len(idx),file=sys.stderr)
for i in range(len(T)):
    if T[i] is None:
        l=max([j for j in idx if j<i],default=None);r=min([j for j in idx if j>i],default=None)
        if l is None:T[i]=T[r]-(r-i)*0.35
        elif r is None:T[i]=T[l]+(i-l)*0.35
        else:T[i]=T[l]+(T[r]-T[l])*(i-l)/(r-l)
# monotona
for i in range(1,len(T)):
    if T[i]<T[i-1]:T[i]=T[i-1]+0.01
# frasi
S=[];cur=[];
for i,w in enumerate(GW):
    cur.append(i)
    if re.search(r'[.?!:]["”»)]*$',w) and not re.fullmatch(r'(?i)(n|art|es|ecc|g|kg)\.',w):
        S.append(cur);cur=[]
if cur:S.append(cur)
out=[]
FIL={'eh','ehm','ehi','ecco'}
for c in S:
    ws=[GW[i] for i in c]
    # togli ripetizioni immediate
    cl=[]
    for w in ws:
        if cl and norm(w)==norm(cl[-1]) and len(norm(w))<=5 :continue
        cl.append(w)
    txt=' '.join(cl)
    t0=T[c[0]];t1=T[c[-1]]+0.45
    out.append({'t0':round(t0,2),'t1':round(t1,2),'testo':txt})
json.dump(out,open(M+'/frasi.json','w'),ensure_ascii=False,indent=0)
print(len(out))
