cd /home/claude/r3d
python3 props.py n; python3 props.py c; python3 props.py h; echo PROPS >> /tmp/f/st
for k in 0 1 2 3 4 5 6 7 8; do [ -f /tmp/f/${k}d.png ] || python3 scenes.py $k d 640 924 28 /tmp/f/${k}d.png; done; echo DAY >> /tmp/f/st
python3 hol.py; echo HOL >> /tmp/f/st
for t in n g; do for k in 0 1 2 3 4 5 6 7 8; do python3 scenes.py $k $t 640 924 28 /tmp/f/$k$t.png; done; echo $t >> /tmp/f/st; done
echo ALL >> /tmp/f/st
