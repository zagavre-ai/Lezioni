import json,re,importlib
f=json.load(open('frasi.json'))
out={}
for k in ('A1','A2','A3','A4','A5'):
    R=importlib.import_module('corr_'+k).R
    cards=f[k]['cards'];res=[];i=0
    rm={a:(a,b,t) for a,b,t in R}
    while i<len(cards):
        if i in rm:
            a,b,txts=rm[i]
            t0=cards[a]['t0'];t1=cards[b]['t1']
            L=sum(len(x) for x in txts);cur=t0
            for x in txts:
                d=(t1-t0)*len(x)/L
                res.append({'t0':round(cur,2),'t1':round(cur+d,2),'testo':x});cur+=d
            i=b+1
        else:
            x=cards[i]['testo']
            x=re.sub(r'\bCapoc\b|\bCapok\b|\bCap\b','kapok',x)
            res.append({**cards[i],'testo':x}); i+=1
    # merge tiny fragments (<5 words) into previous card
    m=[]
    for c in res:
        if m and (len(c['testo'].split())<5 or c['testo'].startswith('Nel momento in cui...')):
            m[-1]['t1']=c['t1'];m[-1]['testo']+=' '+c['testo']
        else: m.append(c)
    out[k]={'dur':f[k]['dur'],'cards':m}
    print(k,len(cards),'->',len(m),[c['testo'] for c in m if len(c['testo'].split())<7][:5])
json.dump(out,open('cards_P1.json','w'),ensure_ascii=False,indent=0)
