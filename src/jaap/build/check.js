const {st}=require('./stanzas.json');const fs=require('fs');
const parse=f=>{const out={};let cur;for(const raw of fs.readFileSync(f,'utf8').split('\n')){const l=raw.trim();if(!l)continue;
 if(l[0]==='#'){cur={n:+l.slice(1),g:[],tr:''};out[cur.n]=cur}else if(l[0]==='=')cur.tr=l.slice(1).trim();else cur.g.push(l.split(' / ').map(s=>s.trim()))}return out};
module.exports=parse;
if(require.main===module){let bad=0;const g=Object.assign({},...process.argv.slice(2).map(parse));
 for(const n in g){const s=st[n-1];if(s.lines.length!==g[n].g.length){console.log('#'+n,'lines',s.lines.length,'vs',g[n].g.length);bad++;continue}
  s.lines.forEach((l,i)=>{if(l.w.length!==g[n].g[i].length){console.log('#'+n,'L'+(i+1),l.w.map(x=>x[1]).join(' '),'|',g[n].g[i].join(' / '));bad++}});if(!g[n].tr){console.log('#'+n,'no tr');bad++}}
 console.log(Object.keys(g).length,'stanzas,',bad,'problems')}
