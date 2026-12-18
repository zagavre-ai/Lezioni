import sys, subprocess, json, os
sys.path.insert(0,'/tmp/w/eng')
import parts, build_scenes as B, scene as S, slides
def main(parte, force=False):
    M = parts.manifest(parte)
    for kind, a, pg in M:
        if kind in ('prof','prof0'): continue
        if kind == 'spiegone':
            for m in (1,2):
                f=f'{S.SC}/mappa{m}_fine.png'
                if not os.path.exists(f):
                    d=json.load(open(f'{B.P}/mappa{m}.json'))['durata']
                    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{d-1.0}','-i',f'{S.SC}/mappa{m}.mp4','-frames:v','1',f],check=True)
        if kind=='cover': 
            pass
        d = B.build(kind, a, pg, force)
        print(kind, a, pg, round(d,1), flush=True)
    # stato cover per la prof
if __name__=='__main__':
    main(int(sys.argv[1]), len(sys.argv)>2)
