import sys, json
sys.path.insert(0, '/home/user/w/prod')
import prof, frasi as F
T = json.load(open('/home/user/w/lav/trasc.json'))
def run(tl):
    st = {p: (s, d) for p, s, d in tl}; righe = []
    for pid in [p[0] for p in F.PEZZI]:
        pl = prof.piano_pezzo(pid); a = pl['t_in']; b = pl['t_out']; s0, s1 = pl['seg']
        sa, sb = T[s0], T[s1]
        p_start = ' '.join(sa['testo'].split()[:7]); p_end = ' '.join(sb['testo'].split()[-8:])
        fin = sb['testo'].rstrip().endswith(('.', '?', '!')) and b >= sb['fine'] - 0.02
        ini = a <= sa['inizio'] + 0.02
        s, d = st[pid]; fm = lambda t: f'{int(t // 60)}:{t % 60:04.1f}'
        righe.append(f"| {pid} | {fm(s)} | {fm(s + d)} | «{p_start}…» | «…{p_end}» | {'sì' if ini else 'NO'} | {'sì' if fin else 'NO'} | {b - sb['fine']:+.2f} s |")
    return '| Pezzo | Inizio nel video | Fine nel video | Prime parole | Ultime 8 parole | Parte da frase intera | Finisce su frase finita | Margine dopo l\'ultima parola |\n|---|---|---|---|---|---|---|---|\n' + '\n'.join(righe)
if __name__ == '__main__':
    a = json.load(open('/home/user/w/out/assembla.json')); print(run(a['ctimeline']))
