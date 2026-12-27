import json,os,sys
def final_words(b):
    ws=json.load(open(f"/home/user/w/vec/words/{b}.json")); p=f"/home/user/w/vec/fixes/{b}.json"
    if os.path.exists(p):
        f=json.load(open(p)); dl=set(f.get("del",[])); ed={int(k):v for k,v in f.get("edit",{}).items()}
        ws=[dict(w,t=ed.get(w["id"],w["t"])) for w in ws if w["id"] not in dl]
        ws+=[dict(c=99,**a) for a in f.get("add",[])]
    return ws
