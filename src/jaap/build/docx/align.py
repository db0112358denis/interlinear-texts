import json,re,unicodedata
D=json.load(open('doc.json'))['st']
ours=json.load(open('../stanzas.json'))['st']
def rtok(r): return [t for t in re.split(r'[\s.,;:!?—–]+',r) if t]
def nO(s):
    s=s.lower().replace('ṃ','n').replace('ñ','n')
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'(.)\1','\\1',s).replace('w','v')
def nD(s):
    s=s.lower()
    if s=='ke': return 'ki'
    s=s.replace('ñ','n').replace('ang','an').replace('(','').replace(')','').replace('-','')
    for a,b in [('aa','a'),('ee','i'),('oo','u'),('sh','s'),('ph','f'),('ay','e')]: s=s.replace(a,b)
    return re.sub(r'(.)\1','\\1',s).replace('w','v')
def sim(a,b):
    import difflib; return difflib.SequenceMatcher(None,a,b).ratio()
res={};report=[]
for n in range(1,200):
    O=[(i,j,w[1]) for i,l in enumerate(ours[n-1]['lines']) for j,w in enumerate(l['w'])]
    R=[t for x in D[str(n)] for t in rtok(x['r'])]
    a=[nO(o[2]) for o in O]; b=[nD(t) for t in R]
    N,M=len(a),len(b); INF=1e9
    dp=[[INF]*(M+1) for _ in range(N+1)]; bk={}
    dp[0][0]=0
    for x in range(N+1):
        for y in range(M+1):
            c=dp[x][y]
            if c>=INF: continue
            opts=[]
            if x<N and y<M: opts.append((1,1,1-sim(a[x],b[y])))
            if x<N and y+1<M: opts.append((1,2,1-sim(a[x],b[y]+b[y+1])+0.15))
            if x+1<N and y<M: opts.append((2,1,1-sim(a[x]+a[x+1],b[y])+0.15))
            if x<N: opts.append((1,0,1.2))
            if y<M: opts.append((0,1,1.2))
            for dx,dy,cost in opts:
                if c+cost<dp[x+dx][y+dy]: dp[x+dx][y+dy]=c+cost; bk[(x+dx,y+dy)]=(x,y,dx,dy)
    x,y=N,M;path=[]
    while (x,y)!=(0,0):
        px,py,dx,dy=bk[(x,y)];path.append((px,py,dx,dy));x,y=px,py
    path.reverse()
    for px,py,dx,dy in path:
        oo=O[px:px+dx]; rr=R[py:py+dy]
        if dx==1 and dy==1:
            res[f'{n}.{oo[0][0]}.{oo[0][1]}']=rr[0]
            s=sim(a[px],b[py])
            if s<0.6: report.append(f'LOW {n}: {oo[0][2]} ~ {rr[0]} ({s:.2f})')
        elif dx==1 and dy==2:
            res[f'{n}.{oo[0][0]}.{oo[0][1]}']=' '.join(rr); report.append(f'JOIN {n}: {oo[0][2]} = {" ".join(rr)}')
        elif dx==2 and dy==1:
            report.append(f'SPLIT {n}: {oo[0][2]} {oo[1][2]} = {rr[0]}')
            res[f'{n}.{oo[0][0]}.{oo[0][1]}']=rr[0]; res[f'{n}.{oo[1][0]}.{oo[1][1]}']=None
        elif dx==1: report.append(f'MISSING {n}: ours {oo[0][2]} has no doc word'); res[f'{n}.{oo[0][0]}.{oo[0][1]}']=None
        else: report.append(f'EXTRA {n}: doc word {rr[0]} not in ours')
json.dump(res,open('rom_map.json','w'),ensure_ascii=False)
print('\n'.join(report)); print(len(res))
