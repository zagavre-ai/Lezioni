import json, contenuto as c
def pre(n,out):
    out.append(n['v'])
    for lab,kids in n['g']:
        for k in kids: pre(k,out)
V=[]
V.append(("COPERTINA",c.COPERTINA_V))
for k,(t,fr) in c.APPROF.items(): V.append((f"A{k}"," ".join(s for _,s in fr)))
for k,l in c.PILLOLE.items(): V.append((f"P{k}"," ".join(v for _,v in l)))
for key,m in c.MAPPE.items():
    o=[];pre(m['root'],o); V.append((f"M_{key}"," ".join(o)))
V.append(("GLOSS","Glossario. "+" ".join(g[2] for g in c.GLOSSARIO)))
V.append(("RIPASSO",c.RIPASSO_INTRO+" "+" ".join(t for _,t in c.RIPASSO.values())))
V.append(("VERIFICA",c.VERIFICA_V))
nums=["Primo","Secondo","Terzo","Quarto"]
V.append(("COMPITI","Compiti. "+" ".join(f"{nums[i]} compito. {t}" for i,t in enumerate(c.COMPITI))+" "+c.COMPITI_FINE))
if __name__=="__main__":
    json.dump([{"nome":n,"testo":t} for n,t in V],open("testi_voci.json","w"),ensure_ascii=False,indent=1)
    for n,t in V: print(n,len(t.split()))
