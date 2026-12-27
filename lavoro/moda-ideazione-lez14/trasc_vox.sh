cd /tmp/w/prod
for f in vox/*.wav; do n=${f%.wav}; [ -f $n.json ] || python3 /home/user/Lezioni/kit/tools/trascrivi.py $f $n >/dev/null 2>&1; done
touch trasc_vox.fatto
