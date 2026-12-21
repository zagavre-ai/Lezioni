import json
D=json.load(open('/home/user/w/dry.json'))   # (pagine,durata) dei 14 pezzi prof
def seq():
    P1=['SIGLA','K_COVER','D00','K_ARGOMENTI',
     'K_T1','D01','K_A1_APPROF','K_R','D02','K_A1_SAPEVI','K_R','D03','K_M1','K_P1_PILLOLA','K_Q1',
     'K_T2','D04','K_A2_ALIQUOTE','K_R','D05','K_A2_METODI','K_R','D06','K_A2_SCORPORO','K_R','K_M2','K_P2_PILLOLA','K_Q2',
     'K_T3','D07','K_A3_VERSO','K_R','D08','K_A3_DIRITTOFILO','K_R','D09','K_M3','K_P3_PILLOLA','K_Q3']
    P2=['SIGLA','K_SPIEGONE','K_T4','D10','K_A4_SICUREZZA','K_R','D11','K_A4_PROCEDIMENTI','K_R','D12','K_A4_REPORT','K_R','D13','K_M4','K_P4_PILLOLA','K_Q4',
     'K_GLOSS','K_RIPASSO','K_MAPPE4','K_V','SIGLA_FIN','K_COMPITI_INTRO','K_COMPITI']
    return {1:P1,2:P2}
def pages():
    """numero di pagina iniziale per ogni elemento, per Parte"""
    out={}
    for part,s in seq().items():
        n=1; m={}
        for e in s:
            if e.startswith('SIGLA'): continue
            if e=='K_R': m.setdefault(e,[]).append(0); continue
            m[e]=n
            n+= (1 if e=='D00' else D[int(e[1:])][0]) if e.startswith('D') else 1
        out[part]=m
    return out
if __name__=='__main__': print(pages())
