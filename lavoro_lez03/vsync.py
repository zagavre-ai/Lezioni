import json,re,unicodedata,subprocess,os,numpy as np
B='/home/user/w/b'
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9]','',w)
def asr(name):
    j=f'{B}/vsync/{name}.json'
    if not os.path.exists(j):
        os.makedirs(f'{B}/vsync',exist_ok=True)
        env=dict(os.environ,TELESIO_ASR='/home/user/w/asr')
        subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',f'{B}/vox/{name}.wav',f'{B}/vsync/{name}'],env=env,capture_output=True)
    return json.load(open(j))
def words(seg):
    W=[];cur=None
    for s in seg:
        for t,w in s['parole']:
            if w.startswith(' ') or cur is None:
                if cur: W.append((cur[0],norm(cur[1])))
                cur=[t,w]
            else: cur[1]+=w
    if cur: W.append((cur[0],norm(cur[1])))
    return [x for x in W if x[1]]
def sync(name,sentences):
    seg=asr(name)
    k5=lambda t:[norm(w)[:5] for w in t.split() if len(norm(w))>2]
    SK=[k5(x['testo']) for x in seg]
    st=[];cur=0
    for ui,sn in enumerate(sentences):
        head=k5(sn)[:7]
        best=(-1,cur)
        for j in range(cur,min(len(seg),cur+8)):
            sc=sum(1 for w in SK[j][:7] if w in head)/max(1,min(len(head),len(SK[j][:7])))
            if sc>best[0]+1e-9: best=(sc,j)
        if best[0]<=0.15 and st: j=min(cur,len(seg)-1)
        else: j=best[1]
        st.append(seg[j]['inizio']); cur=min(j+1,len(seg)-1) if ui<len(sentences)-1 else j
    for ui in range(1,len(st)):
        if st[ui]<=st[ui-1]: st[ui]=st[ui-1]+0.8
    return st
if __name__=='__main__':
    import sys
    T=json.load(open('/home/user/w/wt_voci/scambio/moda-chimica-III-IV-lez03/testi_voci.json'))
    for n in sys.argv[1:]:
        print(n,[round(x,1) for x in sync(n,T[n])])
