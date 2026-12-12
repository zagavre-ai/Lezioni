import sys,os,json,re
sys.path.insert(0,'/home/user/work/build')
from schede import *
import schede
PZ=OUT+'/pz';os.makedirs(PZ,exist_ok=True);os.makedirs(OUT+'/sc',exist_ok=True)
T={x['nome']:x['testo'] for x in json.load(open(W+'/scambio/moda-tecnologie-III-lez08/testi_voci.json'))}
ARG=['Classificare e denominare i tessuti','Tessuti con effetti minuti','Tessuti rigati e scozzesi','Tessuti traforati','Tessuti a pelo','Tessuti a coste, operati e jacquard','Leggeri, increspati, rustici ed elasticizzati']
TRANS=SND+'/trans.wav'
def sigla(nome,out):
    if not os.path.exists(out): sh(['ffmpeg','-v','error','-y','-i',KIT+'/sigle/'+nome,'-vf','fps=30,format=yuv420p']+ENC+[out])
    return out
def righe_R(testo):
    t=re.sub(r'^Ricapitoliamo\.\s*','',testo)
    out=[]
    for x in re.split(r'(?<=[.;:])\s+|,\s+',t):
        x=x.strip()
        if not x:continue
        x=x.rstrip('.;:,')+'.';out.append(x[0].upper()+x[1:])
    return out[:6]
def build_all(r):
    P={}
    P['sigla']=sigla('Sigla_Tecnologie_moda_15s.mp4',PZ+'/sigla.mp4')
    P['sigla_fin']=sigla('Sigla_finale_5s_con_avviso_diritti.mp4',PZ+'/sigla_fin.mp4')
    # copertina
    d=dur(f'{VOX}/L8_BEN.wav');lead=0.9;tot=lead+d+1.6
    lines=[f'<b>{i+1}</b> · {esc(a)}' for i,a in enumerate(ARG)]
    tm=[lead+d*(0.3+0.65*i/7) for i in range(7)]
    st=[]
    for k in range(8):
        body=f'<div class="t1" style="top:70px"><div class="lab">{esc(MATERIA.upper())}</div><div class="big" style="font-size:130px;margin-top:8px">Tessuti</div></div>'
        for i,l in enumerate(lines):
            if i<k: body+=f'<div class="bc on" style="top:{330+i*92}px;padding:10px 34px;font-size:40px;border-color:rgba(255,255,255,.35);box-shadow:none;opacity:.95">{l}</div>' if i<k-1 else f'<div class="bc on" style="top:{330+i*92}px;padding:10px 34px;font-size:40px">{l}</div>'
        p=r.shot(body,f'{OUT}/sc/cop{k}.png',True,BLU_CSS);st.append((0 if k==0 else tm[k-1],p))
    P['cop']=scheda(PZ+'/cop.mp4',st,tot,[(TRANS,0,-3),(vox16('L8_BEN'),lead,0)])
    for k in range(1,8):
        tit=ARG[k-1]
        st=[(0,titolo_png(r,k,tit,f'{OUT}/sc/tit{k}.png'))]
        P[f'tit{k}']=scheda(PZ+f'/tit{k}.mp4',st,3.6,[(TRANS,0,-3),(SND+'/titolo.wav',0.6,-3)])
        R=f'L8_R{k}';d=dur(f'{VOX}/{R}.wav');L=righe_R(T[R]);lead=3.6;tot=lead+d+1.6
        tms=line_times(R,L);st=[]
        for i in range(len(L)+1):
            a=min(i,len(L)-1) if i<len(L) else -1
            hh=int(640/len(L))
            p=righe_png(r,'RIPASSO',tit,[esc(x) for x in L],i if i<len(L) else -1,f'{OUT}/sc/pil{k}_{i}.png',top=330,h=min(130,hh))
            st.append((0 if i==0 else lead+tms[i-1] if i>0 else 0,p))
        st[0]=(0,st[0][1]);st=[(t,p) for t,p in st]
        # prima riga accesa dall'inizio della voce
        st=[(0,righe_png(r,'RIPASSO',tit,[esc(x) for x in L],-1,f'{OUT}/sc/pil{k}_x.png',top=330))]+[(lead+tms[i],righe_png(r,'RIPASSO',tit,[esc(x) for x in L],i,f'{OUT}/sc/pil{k}_{i}.png',top=330)) for i in range(len(L))]
        P[f'pil{k}']=scheda(PZ+f'/pil{k}.mp4',st,tot,[(TRANS,0,-3),(SND+'/repaso.wav',0.5,-3),(vox16(R),lead,0)])
        st=[(0,quiz_png(r,k,tit,f'{OUT}/sc/quiz{k}.png'))]
        P[f'quiz{k}']=scheda(PZ+f'/quiz{k}.mp4',st,4.2,[(TRANS,0,-3),(SND+'/quiz.wav',0.46,-3)])
    # glossario
    gl=[x.strip() for x in re.split(r'(?<=\.)\s+',T['L8_GL'].replace('Glossario. ','')) if x.strip()]
    cards=[];first=[]
    for x in gl:
        t,dfn=x.split(': ',1);cards.append(f'<b>{esc(t)}</b>: {esc(dfn)}');first.append(t)
    d=dur(f'{VOX}/L8_GL.wav');lead=1.2;tms=line_times('L8_GL',first);tot=lead+d+0.8
    mk=lambda a:righe_png(r,'GLOSSARIO','Le parole della lezione',cards,a,f'{OUT}/sc/gl_{a}.png',top=240,h=100)
    st=[(0,mk(-1))]+[(lead+tms[i],mk(i)) for i in range(len(cards))]
    P['gl']=scheda(PZ+'/gl.mp4',st,tot,[(TRANS,0,-3),(vox16('L8_GL'),lead,0)])
    # ripasso finale
    rf=['<b>Tecnologia</b> di produzione','<b>Fibra</b>','<b>Aspetto</b>','<b>Peso</b>','<b>Esempio</b>: organza a bande stropicciate verticali = rigatura + struttura + leggerezza']
    d=dur(f'{VOX}/L8_RFIN.wav');lead=1.2;tms=line_times('L8_RFIN',['Tecnologia','fibra','Aspetto','peso','esempio']);tot=lead+d+0.8
    mk=lambda a:righe_png(r,'RIPASSO FINALE','Come si denomina un tessuto',rf,a,f'{OUT}/sc/rf_{a}.png',top=330,h=110)
    st=[(0,mk(-1))]+[(lead+tms[i],mk(i)) for i in range(5)]
    P['rfin']=scheda(PZ+'/rfin.mp4',st,tot,[(TRANS,0,-3),(vox16('L8_RFIN'),lead,0)])
    # verifica
    st=[(0,r.shot('<div class="t1" style="top:250px"><div class="lab">VERIFICA FINALE</div><div class="big" style="margin-top:18px">Verifica di sbarramento</div><span class="line"></span><div class="chip">13 domande · serve almeno l\'80% per continuare</div></div>',OUT+'/sc/ver.png',True,BLU_CSS))]
    P['ver']=scheda(PZ+'/ver.mp4',st,4.6,[(TRANS,0,-3),(SND+'/titolo.wav',0.5,-3),(vox16('L8_VER'),2.2,0)])
    return P
if __name__=='__main__':
    with R() as r: P=build_all(r)
    json.dump(P,open(OUT+'/schede.json','w'),indent=1);print({k:round(dur(v),1) for k,v in P.items()})
