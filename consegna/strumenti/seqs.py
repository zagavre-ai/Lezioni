import sys; sys.path.insert(0,'/tmp/claude-0/s/546421751065/scratchpad/work/tools')
import render
S=render.slides()
seqs=[];cur=[]
for x in S:
    if cur and x[0]-cur[-1][1]>3: seqs.append(cur);cur=[]
    cur.append(x)
seqs.append(cur)
