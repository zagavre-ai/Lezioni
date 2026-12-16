import json,sys,re
from scenes import *
from pack import TITLES
import mapsdef
OLD=json.load(open(B+'../old/scambio/moda-economia-III-IV-lez03/testi_voci.json'))
NEWV=json.load(open('/tmp/claude-0/s/951941295389/scratchpad/wv/scambio/moda-economia-III-IV-lez03/testi_voci.json'))
V={**OLD,**NEWV}; V['INTRO1']=V['INTRO1_R2']
SN=B+'snd/'
FT=lambda p:'%s · Pagina %d'%(MAT,p)
def dg(s):
    for a,b in [('millenovecentottantotto','1988'),('duemilaquattordici','2014')]: s=s.replace(a,b)
    return s
from content import RL
ARG=[["Il marketing e il mercato","Il mercato globale","Consumatore e concorrenza","Le strategie competitive"],["Marketing strategico e operativo","Ambiente di marketing e microambiente","Le cinque forze di Porter e il macroambiente"]]
PAGES=dict(cover=1,arg=2,T=[3,15,26,38,51,68,86],M={1:11,2:12,3:23,4:35,5:47,6:64,7:65,8:83,9:99,10:100},S=[9,20,33,45,62,81,97],R=[13,24,36,48,66,84,101],Q=[14,25,37,49,67,85,102],SP=50,GL=103,RF=108,MF=109,VER=110,CI=111,CO=112)
TOPMAPS={0:[1,2],1:[3],2:[4],3:[5],4:[6,7],5:[8],6:[9,10]}
QT=json.load(open(B+'../old/scambio/moda-economia-III-IV-lez03/lavoro_master/quiz_argomenti.json'))
def VV(key,L): return [(SN+'trans.wav',0)]+([(vpath(key),L)] if vpath(key) else [])
def run(only=None):
    with sync_playwright() as p:
        br,pg=browser(p); pg.goto('file://'+B+'gen.html'); pg.wait_for_timeout(600)
        done={}
        def do(name,spec,ev,total,voices):
            if only and not re.match(only,name): return
            if os.path.exists(f'{B}out/{name}.ok') and not os.environ.get('PAGES'): return
            done[name]=scene(name,spec,ev,total,voices,pg); open(f'{B}out/{name}.ok','w').write(str(done[name])); print(name,done[name],flush=True)
        # copertina Parte 1
        d,st,real=vinfo('INTRO1_R2',V['INTRO1_R2']); L=1.0
        items=ARG[0]+ARG[1]
        t0=[L+0.2+1.4*i for i in range(len(items))]
        total=max(L+d+1.5,t0[-1]+2)
        sp={'type':'cover','mat':MAT,'title':'Marketing','sub':'Tecnico Istituto Moda · III e IV anno','items':items,'t0':t0,'img':'file://'+B+'img/IMG_copertina.png' if os.path.exists(B+'img/IMG_copertina.png') else None,'foot':FT(PAGES['cover']),'fi':0.3,'fo':0.3}
        do('cover',sp,[0]+t0,total,[(SN+'trans.wav',0)]+([(vpath('INTRO1_R2'),L)] if vpath('INTRO1_R2') else []))
        for k in range(7):
            # titolo
            do(f'T{k+1}',{'type':'title','label':'ARGOMENTO %d'%(k+1),'title':TITLES[k],'foot':FT(PAGES['T'][k]),'dark':True,'fi':0.25,'fo':0.3},[0,0.5],3.6,[(SN+'titolo.wav',0.1)])
            # approfondimento S
            key=f'S{k+1}'; sents=V[key]; d,st,real=vinfo(key,sents); Ls=1.9
            first=sents[0].split('. ',1); cards=[dg(first[1]) if len(first)>1 else dg(first[0])]+[dg(x) for x in sents[1:]]
            scr=[]
            for i in range(0,len(cards),3):
                grp=cards[i:i+3]; t0s=[Ls+st[i+j] for j in range(len(grp))]
                scr.append({'cards':[{'html':c,'t0':t} for c,t in zip(grp,t0s)],'t0':0 if i==0 else t0s[0]-0.45,'t1':0})
            total=Ls+d+1.8
            for i,s_ in enumerate(scr): s_['t1']=scr[i+1]['t0'] if i+1<len(scr) else total
            im_=['','confronto','','vintage','boutique_borse','vetrina','macroambiente'][k]; img=('file://'+B+'img/IMG_'+im_+'.png') if im_ and os.path.exists(B+'img/IMG_'+im_+'.png') else None
            ev=[0]+[c['t0'] for s_ in scr for c in s_['cards']]+[s_['t0'] for s_ in scr]
            do(f'S{k+1}',{'type':'cards','label':'APPROFONDIMENTO','title':TITLES[k],'screens':scr,'img':img,'foot':FT(PAGES['S'][k]),'fi':0.3,'fo':0.3},ev,total,[(SN+'trans.wav',0)]+([(vpath(key),Ls)] if vpath(key) else []))
            # mappe
            for mi in TOPMAPS[k]:
                key=f'M{mi}'; sents=V[key]; d,st,real=vinfo(key,sents); Lm=1.9
                steps=[[Lm+st[i], (st[i+1] if i+1<len(st) else d)-st[i]] for i in range(len(st))]
                nodes=mapsdef.MAPS()[mi]
                total=Lm+d+4.0
                ev=[s_[0] for s_ in steps]+[s_[0]+s_[1] for s_ in steps]
                do(f'M{mi}',{'type':'map','label':'MAPPA · '+TITLES[k].upper(),'q':mapsdef.Q[mi],'nodes':nodes,'steps':steps,'foot':FT(PAGES['M'][mi]),'fi':0.3,'fo':0.3},ev,total,[(SN+'trans.wav',0)]+([(vpath(key),Lm)] if vpath(key) else []))
            # pillola
            key=f'P{k+1}'; sents=V[key]; d,st,real=vinfo(key,sents); Lr=3.0
            ls=[{'html':RL[k][i],'t0':Lr+st[i+1],'t1':Lr+(st[i+2] if i+2<len(st) else d)} for i in range(len(RL[k]))]
            total=Lr+d+1.6
            do(f'R{k+1}',{'type':'pill','label':'RIPASSO','title':'Ripassa in breve','lines':ls,'foot':FT(PAGES['R'][k]),'dark':True,'fi':0.25,'fo':0.3},[l['t0'] for l in ls]+[l['t1'] for l in ls],total,[(SN+'repaso.wav',0)]+([(vpath(key),Lr)] if vpath(key) else []))
            # quiz
            qt=QT[f'Q{k+1}']['title'].split(' · ',1)[1]
            do(f'Q{k+1}',{'type':'quiz','label':'QUIZ','title':qt,'sub':'5 domande · serve almeno l’80% per continuare','foot':FT(PAGES['Q'][k]),'dark':True,'fi':0.2,'fo':0.3},[0,0.5],4.5,[(SN+'quiz.wav',0.5)])

        # ---- scene finali e Parte 2 ----
        def vl(key): return [(vpath(key),0)] if vpath(key) else []
        # spiegone
        key='SP1'; sents=V[key]; d,st,real=vinfo(key,sents); Lq=1.9
        mp=[1,3,4,5]
        cs=[{'html':x,'t0':Lq+st[i+1],'img':('file://'+B+'out/M%d_last.png'%mp[i])} for i,x in enumerate(sents[1:5])]
        cs2=[{'html':sents[5],'t0':Lq+st[5]}]
        total=Lq+d+1.6
        sc=[{'cards':cs,'t0':0,'t1':cs2[0]['t0']-0.4},{'cards':cs2,'t0':cs2[0]['t0']-0.4,'t1':total}]
        do('SP',{'type':'cards','label':'RIPASSO DELLA PARTE PRECEDENTE','title':'Quello che abbiamo visto','screens':sc,'foot':FT(PAGES['SP']),'fi':0.3,'fo':0.3},[0]+[c['t0'] for c in cs+cs2],total,VV(key,Lq))
        # glossario
        key='GL1'; sents=V[key]; d,st,real=vinfo(key,sents); Lg=1.9
        cards=[]
        for i,x in enumerate(sents[1:],1):
            if ':' in x: h,r=x.split(':',1); html='<b>%s</b>:%s'%(h,r)
            else: html=x
            cards.append({'html':html.replace('&','&amp;'),'t0':Lg+st[i]})
        scr=[]
        for i in range(0,len(cards),3):
            g=cards[i:i+3]; scr.append({'cards':g,'t0':0 if i==0 else g[0]['t0']-0.45,'t1':0})
        total=Lg+d+1.8
        for i,s_ in enumerate(scr): s_['t1']=scr[i+1]['t0'] if i+1<len(scr) else total
        do('GL',{'type':'cards','label':'GLOSSARIO','title':'Le parole chiave della lezione','screens':scr,'foot':FT(PAGES['GL']),'fi':0.3,'fo':0.3},[0]+[c['t0'] for c in cards]+[s_['t0'] for s_ in scr],total,VV('GL1',Lg))
        # ripasso finale
        key='RF1'; sents=V[key]; d,st,real=vinfo(key,sents); Lr=3.0
        ls=[]
        for i in range(1,8):
            x=re.sub(r'^\w+ argomento: ','',sents[i]); x=x[0].upper()+x[1:]
            ls.append({'html':'<b style="font-family:FigB;color:#FFE600">%d</b>&nbsp;&nbsp;%s'%(i,x),'t0':Lr+st[i],'t1':Lr+(st[i+1] if i+1<len(st) else d)})
        total=Lr+d+1.8
        do('RF',{'type':'pill','label':'RIPASSO FINALE','title':'Ripasso finale, argomento per argomento','lines':ls,'pitch':112,'fs':36,'y0':240,'pd':8,'foot':FT(PAGES['RF']),'dark':True,'fi':0.25,'fo':0.3},[l['t0'] for l in ls]+[l['t1'] for l in ls],total,[(SN+'repaso.wav',0),(vpath('RF1'),Lr)])
        # mappa finale
        key='MF1'; sents=V[key]; d,st,real=vinfo(key,sents); Lm=1.9
        steps=[[Lm+st[i],(st[i+1] if i+1<len(st) else d)-st[i]] for i in range(len(st))]
        nodes=[mapsdef.central('MARKETING',560,800)]
        names=['Il marketing e il mercato','Il mercato globale','Consumatore e concorrenza','Le strategie competitive','Marketing strategico e operativo','Ambiente di marketing e microambiente','Le cinque forze di Porter e il macroambiente']
        pos=[(60,336),(520,336),(980,336),(1440,336),(290,520),(750,520),(1210,520)]
        for i,(nm,(x,y)) in enumerate(zip(names,pos)): nodes.append(mapsdef.node('h%d'%(i+1),'pag',x,y,420,i+1,par='c',html=nm,h=110,cls='h'))
        do('MF',{'type':'map','label':'MAPPA DI TUTTA LA LEZIONE','q':'Che cosa abbiamo imparato su marketing, mercato e ambiente?','nodes':nodes,'steps':steps,'foot':FT(PAGES['MF']),'fi':0.3,'fo':0.3},[s_[0] for s_ in steps],Lm+d+4.0,VV('MF1',Lm))
        # verifica
        do('VER',{'type':'quiz','label':'VERIFICA FINALE','title':'Verifica di sbarramento','sub':'7 domande · serve almeno l’80% per superarla','foot':FT(PAGES['VER']),'dark':True,'fi':0.2,'fo':0.3},[0,0.5],4.5,[(SN+'quiz.wav',0.5)])
        # compiti
        do('CI',{'type':'title','label':'COMPITI','title':'Compiti','foot':FT(PAGES['CI']),'dark':True,'fi':0.25,'fo':0.3},[0,0.5],3.5,[(SN+'titolo.wav',0.1)])
        key='COMPITI'; sents=V[key]; d,st,real=vinfo(key,sents); Lc=1.5
        tj=B+'vox_new/COMPITI_tempi.json'
        sv=[w[0] for sg in json.load(open(B+'vt/COMPITI.json')) for w in sg['parole'] if w[0]>46.5 and w[0]<47.0]
        if os.path.exists(tj): st=[x['inizio_s']-0.05 for x in json.load(open(tj))]; st=st+[(sv[0]-0.05) if sv else 46.75, d]
        its=[{'html':'<b>%d.</b> %s'%(i,re.sub(r'^\w+ compito\. ','',sents[i])),'t0':Lc+st[i],'t1':Lc+st[i+1]} for i in range(1,6)]
        total=Lc+d+3.0
        do('CO',{'type':'compiti','label':'COMPITI','items':its,'end':Lc+st[6],'foot':FT(PAGES['CO']),'dark':True,'fi':0.25,'fo':0.3},[i_['t0'] for i_ in its]+[i_['t1'] for i_ in its]+[Lc+st[6]],total,VV(key,Lc))
        br.close()
if __name__=='__main__': run(sys.argv[1] if len(sys.argv)>1 else None)
