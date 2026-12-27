set -e
SW=${1:-0.5}
rm -f m?.npy
python3 trace.py >/dev/null
python3 build.py fill.svgfrag full.svg $SW $SW
python3 rend.py $PWD/full.svg full.png 1
for i in 1 2 3 4 5 6; do
  if [ $i -le 2 ]; then T=25; elif [ $i -le 4 ]; then T=25; else T=40; fi
  python3 miss.py m$i $T
  python3 trace.py >/dev/null
  python3 build.py fill.svgfrag full.svg $SW $SW
  python3 rend.py $PWD/full.svg full.png 1
done
python3 meas.py full.png
ls -la full.svg
