import sys, os, time
sys.path.insert(0,'/tmp/w/build')
import pieces as P, content as K
KS='/home/user/Lezioni/kit/sigle/'
def jobs():
    J=[('SIGLA',lambda:P.build_sigla('/tmp/w/sigla/Sigla_Psicologia_15s.mp4','SIGLA')),
       ('COVER',P.build_cover),('INTRO',P.build_intro)]
    for i in range(1,6):
        J.append((f'TIT{i}',lambda i=i:P.card_title(i)))
        for p in K.ORDINE[i]:
            if p.startswith('T'): J.append((p,lambda p=p:P.build_teacher(p)))
            else: J.append(('APP_'+p,lambda p=p:P.build_approf(p)))
        if i==5: J.append(('MAPPA_M1',P.build_mappa1))
        J+= [(f'RIP{i}',lambda i=i:P.card_pillola(i)),(f'QZ{i}',lambda i=i:P.card_quiz(i))]
    J+=[('GLOSS',P.build_glossario),('RIEPILOGO',P.build_ripasso_finale),('MAPPA_MF',P.build_mappaF),('VERIFICA',P.build_verifica),
        ('SIGLA_FINALE',lambda:P.build_sigla(KS+'Sigla_finale_5s_con_avviso_diritti.mp4','SIGLA_FINALE')),('COMPITI_INTRO',P.build_compiti_intro),('COMPITI',P.build_compiti)]
    return J
if __name__=='__main__':
    only=sys.argv[1:]
    for nm,f in jobs():
        if only and nm not in only: continue
        ok=f'/tmp/w/build/pieces/{nm}.ok'
        if os.path.exists(ok) and not only: continue
        t=time.time(); f(); open(ok,'w').write('1'); print(nm,round(time.time()-t),'s',flush=True)
