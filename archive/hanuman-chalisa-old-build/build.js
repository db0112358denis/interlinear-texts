const fs=require('fs');const cyr0=require('/home/claude/jaap/build/cyr.js');const cyr=w=>cyr0(w).replace(/арн([аеиэ])/g,'аран$1');
const SH={kapīs:'kapīsh',munīsā:'munīshā',ahīsā:'ahīshā',Gaurīsā:'Gaurīshā',Lankesvar:'Lankeshvar',Sankar:'Shankar'};
const L=fs.readFileSync('src.txt','utf8').split('\n');const sections=[];let st,line,bad=0;
for(const raw of L){const l=raw.trim();if(!l)continue;
 if(l.startsWith('@ ')){const [t,tr,sub,subRu]=l.slice(2).split('|').map(s=>s.trim());const MG={'Dohā':['couplet','двустишие'],'Chaupāī':['four-part verse','четверостишие']}[t];sections.push({gloss:MG[0],glossRu:MG[1],title:t,titleRu:tr,sub:sub?cap(sub):'',subRu:subRu?cap(subRu):'',stanzas:[]});continue}
 if(l[0]==='#'){const [id,n]=l.slice(1).split(' ');st={id,n:n||'',l:[]};sections.at(-1).stanzas.push(st);continue}
 if(l.startsWith('= ')){line.en=l.slice(2).split(' / ');continue}
 if(l.startsWith('~ ')){line.ru=l.slice(2).split(' / ');continue}
 if(l.startsWith('TE ')){st.t=l.slice(3);continue}
 if(l.startsWith('TR ')){st.tr=l.slice(3);continue}
 line={w:l.split(/\s+/)};st.l.push(line)}
function cap(s){return s[0].toUpperCase()+s.slice(1)}
for(const s of sections){for(const x of s.stanzas){x.l=x.l.map((ln,i)=>{if(ln.w.length!==ln.en.length||ln.w.length!==ln.ru.length){console.log('MISMATCH',x.id,i,ln.w.length,ln.en.length,ln.ru.length,ln.w.join(' '));bad++}
  return ln.w.map((w,j)=>[w.replace(/ṃ/g,'ñ'),ln.en[j],cyr(SH[w]||w),ln.ru[j]])});if(!x.t||!x.tr){console.log('no tr',x.id);bad++}}
 const ns=s.stanzas.map(x=>x.n).filter(Boolean);s.range=ns.length?(ns.length>1?ns[0]+'–'+ns.at(-1):ns[0]):'';}
const head=[[['Shrī','revered','Шри','священная'],['Hanumān','Hanumān','Хануман','Хануман'],['Chālīsā','forty verses','Чалиса','сорок стихов']]];
fs.writeFileSync('data.json',JSON.stringify({head,headTr:{en:'The forty verses in praise of Hanumān.',ru:'Сорок стихов во славу Ханумана.'},sections}));
console.log('problems',bad,'words',sections.flatMap(s=>s.stanzas.flatMap(x=>x.l.flat())).length);
console.log(sections[1].stanzas[0].l.map(l=>l.map(w=>w[2]).join(' ')).join(' / '));
