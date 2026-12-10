#!/usr/bin/env node
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
const html=readFileSync(new URL('../../projects/capable/site/contribuer.html',import.meta.url),'utf8');
const code=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const elements=new Map();
const fields=id=>{
  if(!elements.has(id))elements.set(id,{value:'',events:{},hidden:true,textContent:'',
    addEventListener(name,fn){this.events[name]=fn},focus(){this.focused=true},select(){this.selected=true}});
  return elements.get(id);
};
fields('contrib-form').dataset={book:'Capable',origin:'https://capable.acorsica.org'};
fields('target-case').options=[{value:'GENERAL'},{value:'D3a'}];
fields('target-case').value='GENERAL';
const copied=[];
const getElementById=id=>id==='btn-email'?null:fields(id);
const cooperation=[{dataset:{contributionKind:'Rencontre'},addEventListener(name,fn){this[name]=fn;}}];
vm.runInNewContext(code,{document:{getElementById,querySelectorAll:()=>cooperation},location:{search:'?case=D3a'},URLSearchParams,
 navigator:{clipboard:{writeText:async text=>copied.push(text)}}});
assert.equal(fields('target-case').value,'D3a');
cooperation[0].click();assert.equal(fields('kind').value,'Rencontre');
fields('meet').checked=true;
fields('kind').value='Correction';fields('reference').value='chapitre 2';
fields('trace-evidence').value='Pièce 42';fields('confidence').value='Probable';
fields('observation').value='Une erreur à vérifier.';
fields('proposed-effect').value='Rectifier la date.';
fields('contrib-form').events.submit({preventDefault(){}});
assert.equal(fields('preview-section').hidden,false);
const text=fields('formatted-text').value;
for(const value of ['Capable','D3a','chapitre 2','Pièce 42','Probable','Une erreur à vérifier.','Rectifier la date.','Mise en relation souhaitée','demander mon accord'])
 assert(text.includes(value));
assert.equal(copied.length,0);
await fields('btn-copy').events.click();
assert.deepEqual(copied,[text]);
console.log('LIVING_BOOK_CONTRIBUTION_BROWSER_CONTRACT_PASS');
