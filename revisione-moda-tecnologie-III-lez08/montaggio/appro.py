import sys,os,json,re
sys.path.insert(0,'/home/user/work/build')
from schede import *
from PIL import Image
CARD_CSS='''body{background:transparent}
.lab{position:absolute;left:1120px;top:120px;font:700 34px FigB;letter-spacing:.16em;color:#2060AF}
.q{position:absolute;left:1120px;width:700px;padding:26px 34px;border-radius:20px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 44px/1.4 Fig;color:#0B1530;box-shadow:0 6px 18px rgba(100,116,139,.2)}
.q.on{background:#fff;border-color:#2060AF;box-shadow:0 0 0 7px #FFE600,0 8px 22px rgba(100,116,139,.25)}
.k{position:absolute;left:60px;top:34px;font:700 24px FigB;letter-spacing:.12em;color:#2060AF}
'''
def frasi(t):
    t=re.sub(r'^Lo sapevi\?\s*','',t)
    return [x.strip() for x in re.split(r'(?<=[.?!])\s+',t) if x.strip()]
def build_appro(r,k,voce,img,tit,out,lead=1.4,coda=1.6,probe=None):
    if os.path.exists(out): return out
    vp=probe or f'{VOX}/{voce}.wav';d=dur(vp)
    txt=json.load(open(W+'/scambio/moda-tecnologie-III-lez08/testi_voci.json'))
    T={x['nome']:x['testo'] for x in txt}[voce]
    F=frasi(T)
    tms=line_times(voce,F) if os.path.exists(f'{ASR}/{voce}.json') else [d*i/len(F) for i in range(len(F))]
    # raggruppa: mostra una frase alla volta (la corrente), le precedenti spariscono
    tot=lead+d+coda;st=[]
    def png(i):
        hh=[len(x)//28*62+110 for x in F]
        body=f'<div class="k">{esc(tit.upper())}</div><div class="lab">LO SAPEVI?</div>'
        if i>=0:
            body+=f'<div class="q on" style="top:190px">{esc(F[i])}</div>'
        return r.shot(body,f'{OUT}/sc/ap{k}_{i}.png',True,CARD_CSS)
    st=[(0,png(-1))]+[(lead+tms[i]-0.1,png(i)) for i in range(len(F))]
    L=[];fr=[round(t*30) for t,_ in st];tf=round(tot*30)
    for j,(t,p) in enumerate(st):
        n=(fr[j+1] if j+1<len(st) else tf)-fr[j]
        if n>0:L.append(f"file '{p}'\nduration {n/30:.5f}")
    L.append(f"file '{st[-1][1]}'");lst=out+'.txt';open(lst,'w').write('\n'.join(L))
    # immagine: contenuta in 1000x840 con margine bianco, deriva lenta (nessun ritaglio del soggetto)
    BW,BH=1000,860
    im=Image.open(img).convert('RGB');s=min(BW*0.88/im.width,BH*0.88/im.height)
    im=im.resize((int(im.width*s),int(im.height*s)));cv=Image.new('RGB',(BW,BH),'white');cv.paste(im,((BW-im.width)//2,(BH-im.height)//2))
    pi=out+'.bg.png';cv.save(pi)
    fc=(f"[0:v]fps=30,format=rgb24[im];"
        f"color=c=white:s=1920x1080:r=30:d={tot}[w];[w][im]overlay=x='60+14*t/{tot:.2f}':y='150-10*t/{tot:.2f}'[b];[1:v]fps=30,format=rgba[o];[b][o]overlay=format=auto,format=yuv420p,fade=t=in:st=0:d=0.4:color=white,fade=t=out:st={tot-0.4:.3f}:d=0.4:color=white[v];"
        f"[2:a]aformat=sample_fmts=fltp:channel_layouts=stereo,aresample=48000,volume=-3dB,afade=t=out:st=0.5:d=0.1,adelay=0|0[t];"
        f"[3:a]aformat=sample_fmts=fltp:channel_layouts=stereo,aresample=48000,afade=t=in:d=0.02,afade=t=out:st={d-0.04:.3f}:d=0.04,adelay={int(lead*1000)}|{int(lead*1000)}[a1];"
        f"[4:a]aformat=sample_fmts=fltp:channel_layouts=stereo,aresample=48000,volume=-3dB,adelay={int((tot-1.0)*1000)}|{int((tot-1.0)*1000)}[t2];"
        f"[t][a1][t2]amix=inputs=3:normalize=0,apad,atrim=0:{tot}[a]")
    sh(['ffmpeg','-v','error','-y','-loop','1','-i',pi,'-f','concat','-safe','0','-i',lst,'-i',SND+'/trans.wav','-i',vox16(vp if probe else voce),'-i',SND+'/trans.wav',
        '-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{tot:.3f}']+ENC+[out])
    return out
if __name__=='__main__':
    with R() as r:
        print(build_appro(r,0,'L8_R1',W+'/mat/imgf/lez-5_1.png','Prova',OUT+'/pz/test_appro.mp4'))
