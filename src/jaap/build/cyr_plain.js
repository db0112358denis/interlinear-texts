// Plain Cyrillic transliteration: letter-by-letter from the romanization, no by-ear word rules.
const M=require('./cyr_map.js');
module.exports=w=>{const up=w[0]!==w[0].toLowerCase();let s=w.toLowerCase(),o='';
 for(let i=0;i<s.length;){const m=M.find(([a])=>s.startsWith(a,i));if(m){o+=m[1];i+=m[0].length}else{o+=s[i];i++}}
 o=o.replace(/(^|[аеиоуэ])е/g,'$1э').replace(/йа/g,'я').replace(/йу/g,'ю');
 return up?o[0].toUpperCase()+o.slice(1):o};
