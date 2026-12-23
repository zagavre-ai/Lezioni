import re, json, glob
from pptx import Presentation
p=Presentation(glob.glob('/work/mat/Lezione 16/*.pptx')[0])
out=[]  # (slide, [(text,bold)...] runs)  per sentence
for si,s in enumerate(p.slides,1):
    for sh in s.shapes:
        if not (sh.has_text_frame and sh.text_frame.text.strip()): continue
        if si==1: continue
        for para in sh.text_frame.paragraphs:
            runs=[(r.text,bool(r.font.bold)) for r in para.runs]
            if not ''.join(t for t,_ in runs).strip(): continue
            out.append((si,runs))
json.dump(out,open('paras.json','w'),ensure_ascii=False)
for si,r in out: print(si,repr(''.join(t for t,_ in r)[:90]))
