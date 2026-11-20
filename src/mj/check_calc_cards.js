const {mathjax}=require('mathjax-full/js/mathjax.js');
const {TeX}=require('mathjax-full/js/input/tex.js');
const {SVG}=require('mathjax-full/js/output/svg.js');
const {liteAdaptor}=require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler}=require('mathjax-full/js/handlers/html.js');
require('mathjax-full/js/input/tex/base/BaseConfiguration.js');
require('mathjax-full/js/input/tex/ams/AmsConfiguration.js');
const a=liteAdaptor(); RegisterHTMLHandler(a);
const doc=mathjax.document('',{InputJax:new TeX({packages:['base','ams']}),OutputJax:new SVG()});
const ex=JSON.parse(require('fs').readFileSync('calc_cards_exprs.json')).flat();
let bad=0;
for(const e of ex){const out=a.outerHTML(doc.convert(e,{display:false})); if(out.includes('merror')||out.includes('data-mjx-error')){bad++;console.log('ERR:',e);}}
console.log(ex.length,'expressions (base+ams only),',bad,'errors');
