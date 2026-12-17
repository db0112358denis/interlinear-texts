// Align gobindsadan-rus.org Cyrillic with our word segmentation -> gs_map.json {"n.i.j": word}
const fs=require('fs');const {st}=require('./stanzas.json');
const SPLIT={'джакар':['джа','кар'],'джакэх':['джа','кэх'],'Нисдин':['Нис','дин'],'джахо':['джа','хо'],'бхахо':['бха','хо'],
 'Сиддхада':['Сиддх','да'],'Буддхада':['Буддх','да'],'сарбада':['сарабда']};
const JOIN=[['Су','Джоге'],['Су','Банме'],['Намо','Сат'],['Нэ','калянки'],['ан','устат'],['Ан','ган'],['Сараб','атам']];
const G={};fs.readFileSync('gs_ru.txt','utf8').trim().split('\n').forEach(l=>{const [n,t]=l.split('|');let w=t.replace(/([.,])⟩/g,'⟩$1').replace(/\//g,' ').split(/[\s.,]+/).filter(Boolean);
 w=w.flatMap(x=>SPLIT[x]||[x]);
 for(const [a,b] of JOIN){for(let k=0;k<w.length-1;k++)if(w[k]===a&&w[k+1]===b){w.splice(k,2,a+' '+b)}}
 G[+n]=w});
const out={};let bad=0;
st.forEach((s,si)=>{const n=si+1;const ours=s.lines.flatMap((l,i)=>l.w.map((x,j)=>[i,j,x[1]]));const g=G[n];
 if(g.length!==ours.length){bad++;console.log('MISMATCH',n,ours.length,g.length);return}
 ours.forEach(([i,j],k)=>out[n+'.'+i+'.'+j]=g[k].toLowerCase())});
// Same cluster as ਅਗੰਜ/ਅਭੰਜ elsewhere:
{for(const k in out){if(out[k]==='агандж')out[k]='ага⟨н⟩дж';if(out[k]==='абхандж')out[k]='абха⟨н⟩дж'}}
// Final nasal (ṃ) is underlined everywhere else on the source page; fill the few misses.
{for(const k in out){const [n,i,j]=k.split('.').map(Number);const r=st[n-1].lines[i].w[j][1];if(/ṃ$/.test(r)&&/н$/.test(out[k])&&!/⟨н⟩$/.test(out[k])){console.log('final',k,out[k]);out[k]=out[k].replace(/н$/,'⟨н⟩')}}}
// Underline consistency: if a Gurmukhi word is underlined somewhere, underline the same spelling everywhere.
{const by={};for(const k in out){const [n,i,j]=k.split('.').map(Number);const g=st[n-1].lines[i].w[j][0];(by[g]=by[g]||[]).push(k)}
 for(const g in by){const marked=[...new Set(by[g].map(k=>out[k]).filter(v=>/⟨/.test(v)))];if(marked.length!==1)continue;const plain=marked[0].replace(/[⟨⟩]/g,'');
  for(const k of by[g])if(out[k]===plain){console.log('underline',k,plain,'->',marked[0]);out[k]=marked[0]}}}
fs.writeFileSync('gs_map.json',JSON.stringify(out,null,0));console.log('bad',bad,'words',Object.keys(out).length);
