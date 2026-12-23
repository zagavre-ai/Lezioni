cd /home/user/work/build
python3 mk_blue.py
python3 - <<'P'
import mk_blue
for n in (2,3,4): mk_blue.titolo(n); mk_blue.quiz(n)
P
python3 mk_cover.py
for a in "1 16" "2 28" "4 48" "3 59"; do set -- $a; python3 mk_maps.py $1 $2; done
for a in "A1 12" "A2 20" "A3 42" "A4 56"; do set -- $a; python3 mk_insert.py $1 $2; done
touch schede/ALL.ok
