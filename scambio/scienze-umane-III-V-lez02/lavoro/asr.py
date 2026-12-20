import json,re,unicodedata
def norm(s):
    s=unicodedata.normalize('NFKD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9 ]',' ',s)
class Tr:
    def __init__(s,path='/home/user/w/tr.json'):
        d=json.load(open(path)); txt='';s.idx=[]
        for seg in d:
            for t,w in seg['parole']:
                for ch in norm(w): s.idx.append(t); txt+=ch
                if not w.startswith(' ') : pass
            txt+=' ';s.idx.append(seg['fine'])
        s.txt=txt
        # token boundaries: tokens begin with ' ' for new word; norm() keeps spaces
    def t(s,phrase,after=0,before=1e9):
        p=re.sub(' +',' ',norm(phrase)).strip(); txt=re.sub(' +',' ',s.txt)
        # ricostruisci mappa dopo la compressione degli spazi
        out=[];last=' ';m=[]
        for ch,tm in zip(s.txt,s.idx):
            if ch==' ' and last==' ': continue
            out.append(ch);m.append(tm);last=ch
        T=''.join(out);pos=0
        while True:
            i=T.find(p,pos)
            if i<0: raise KeyError(phrase)
            if m[i]>=after-0.01 and m[i]<=before: return m[i]
            pos=i+1
