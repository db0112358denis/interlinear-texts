const tr=require('./tr.js');
module.exports=g=>tr(g).replace(/Txh/g,'ṭh').replace(/Tx/g,'ṭ').replace(/Dxh/g,'ḍh').replace(/Dx/g,'ḍ').replace(/Nx/g,'ṇ').replace(/Rx/g,'ṛ')
 .replace(/aa/g,'ā').replace(/ee/g,'ī').replace(/oo/g,'ū').replace(/\|/g,'').replace(/\s+/g,' ').trim();
