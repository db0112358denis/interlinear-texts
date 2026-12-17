const {st}=require('./stanzas.json');const [a,b]=process.argv.slice(2).map(Number);
for(const s of st.filter(s=>s.n>=a&&s.n<=b)){console.log('#'+s.n+(s.heads.length?'  ['+s.heads.map(h=>h.g).join(' ')+']':''));for(const l of s.lines)console.log('  '+l.w.map(x=>x[1]).join(' '))}
