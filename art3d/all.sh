cd /home/claude/r3d
python3 veh.py s 11 ; python3 veh.py c 11
for t in d n g; do for k in 0 1 2 3 4 5 6 7 8; do python3 scenes.py $k $t 720 1040 40 /tmp/f/$k$t.png | grep TIME; done; done
echo ALLDONE
