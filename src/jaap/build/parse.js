const r=require('./roman.js');const src=require('../src.json');
const gd='੦੧੨੩੪੫੬੭੮੯';const num=s=>+[...s].map(c=>gd.indexOf(c)).join('');
const out=[];let cur=null,pendingHead=[];
const isHead=g=>/ਛੰਦ|ਤ੍ਵ ਪ੍ਰਸਾਦਿ|ਕਥਤੇ|ਤੇਰਾ ਜੋਰੁ|^ੴ|^ਜਾਪੁ|ਮੁਖਵਾਕ/.test(g)&&!/॥[੦-੯]+॥/.test(g);
src.forEach((o,i)=>{
  const g=o.g.trim();
  if(isHead(g)){pendingHead.push({id:o.id,g});return}
  if(!cur){cur={heads:pendingHead,lines:[]};pendingHead=[]}
  const m=g.match(/॥([੦-੯]+)॥\s*$/);
  const body=g.replace(/॥([੦-੯]+)?॥?\s*$/,'').trim();
  const words=body.split(/\s+/).map(w=>w.replace(/[;,.]/g,'')).filter(Boolean);
  cur.lines.push({id:o.id,g:body,w:words.map(w=>[w,r(' '+w+' ')])});
  if(m){cur.n=num(m[1]);out.push(cur);cur=null}
});
require('fs').writeFileSync('stanzas.json',JSON.stringify({pre:pendingHead,st:out},null,0));
console.log('stanzas',out.length,'last',out.at(-1).n);
out.forEach((s,i)=>{if(s.n!==i+1)console.log('gap at',i+1,s.n); if(s.heads.length)console.log(s.n,s.heads.map(h=>h.g).join(' / '))});
const freq={};out.forEach(s=>s.lines.forEach(l=>l.w.forEach(([g])=>freq[g]=(freq[g]||0)+1)));
console.log('unique words',Object.keys(freq).length,'tokens',Object.values(freq).reduce((a,b)=>a+b));
// Merge ਸੁ + ਨਿੱਤ in stanza 141 into one word (sunit), as in common usage.
{const f='stanzas.json',d=JSON.parse(require('fs').readFileSync(f,'utf8'));const w=d.st[140].lines[1].w;if(w[0][0]==='ਸੁ'&&w[1][0]==='ਨਿੱਤ'){d.st[140].lines[1].w=[['ਸੁਨਿੱਤ','sunit'],...w.slice(2)];require('fs').writeFileSync(f,JSON.stringify(d))}}
// Merge ਸਰਬ + ਦਾ (sarabdā, 'at all times') in stanzas 60, 73, 199.
{const f='stanzas.json',d=JSON.parse(require('fs').readFileSync(f,'utf8'));for(const n of [60,73,199]){const w=d.st[n-1].lines[1].w;const k=w.findIndex((x,i)=>x[0]==='ਸਰਬ'&&w[i+1]&&w[i+1][0]==='ਦਾ');if(k>=0)w.splice(k,2,['ਸਰਬਦਾ','sarabdā'])}require('fs').writeFileSync(f,JSON.stringify(d))}
