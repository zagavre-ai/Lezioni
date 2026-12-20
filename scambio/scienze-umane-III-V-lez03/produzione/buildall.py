import sys,os; sys.path.insert(0,'/home/user/lav/build')
from order import *
import core; core.FC.update(FCmap)
import pieces4, prof, pieces2, pieces3, maps, ui
def todo(n): return not os.path.exists(f'{core.PIECES}/{n}.mkv')
only=sys.argv[1:] 
if True:
  for n in ORDER:
    if only and n not in only: continue
    if not todo(n): continue
    print('build',n,flush=True)
    if n=='SIGLA': pieces3.sigla()
    elif n=='CV0': pieces3.cover_welcome()
    elif n=='P0': pieces3.cover_prof()
    elif n[0]=='T': pieces3.titolo(int(n[1]))
    elif n[0]=='P': (lambda f:f())(lambda:(lambda r:prof.build_prof(int(n[1]),r))(__import__('contextlib').ExitStack().enter_context(ui.R())))
    elif n.startswith('AP'): pieces2.approf(int(n[2]))
    elif n.startswith('MP'): maps.piece(int(n[2]))
    elif n.startswith('RP'): pieces3.ripasso(int(n[2]))
    elif n.startswith('SC'): pieces2.schema(int(n[2]))
    elif n[0]=='Q': pieces3.quiz(int(n[1]))
    elif n=='GL': pieces2.glossario()
    elif n=='RF': pieces3.riepilogo()
    elif n=='VER': pieces3.verifica()
    elif n=='SIGFIN': pieces3.sigla_finale()
    elif n=='CI': pieces4.intro()
    elif n.startswith('CO'): (pieces4.fine() if n=='CO3' else pieces4.compiti(int(n[2])))
print('placeholder voci:',sorted(core.PLACEHOLDERS)[:3],len(core.PLACEHOLDERS))
