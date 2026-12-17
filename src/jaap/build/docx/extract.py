import docx,re,json,sys
d=docx.Document(sys.argv[1])
ps=[p.text.strip() for p in d.paragraphs]
gur=re.compile(r'[\u0A00-\u0A7F]')
EN=re.compile(r"\b(You|Your|the|and|of|to|is|are|in|with|who|all|by|from|for|We|not|without|beyond|or)\b")
def gtok(g):
    g=re.sub(r'^\s*\d+\.\s*','',g); g=re.sub(r'[॥।]|[੦-੯\d]+','',g); return g.split()
def rtok(r): return [t for t in re.split(r'[\s.,;:!?—–]+',r) if t]
st={};heads=[];cur=None
for i,p in enumerate(ps):
    if not gur.search(p): continue
    gt=gtok(p);rl=[];j=i+1
    while j<len(ps) and not ps[j]: j+=1
    if j<len(ps) and not gur.search(ps[j]): rl.append(ps[j]); j+=1
    while j<len(ps) and ps[j] and not gur.search(ps[j]) and len(rtok(' '.join(rl)))<len(gt)-1 and not EN.search(ps[j]):
        rl.append(ps[j]); j+=1
    m=re.match(r'^\s*(\d+)\.',p); e=re.search(r'॥\s*(\d+)\s*॥\s*$',p)
    if m: cur=int(m.group(1))
    ishead=('ਛੰਦ' in p or 'ਜਾਪੁ' in p or 'ਮੁਖਵਾਕ' in p or 'ੴ' in p or 'ਤੇਰਾ ਜੋਰੁ' in p) and not m and not e
    if ishead: heads.append({'after':cur or 0,'g':p,'r':' '.join(rl)}); continue
    st.setdefault(cur or 1,[]).append({'g':p,'r':' '.join(rl)})
json.dump({'st':st,'heads':heads},open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(len(st),len(heads))
