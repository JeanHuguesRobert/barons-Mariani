import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtempSync,writeFileSync,readFileSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {ingest,mergeSources} from './ingest-sources.mjs';
const registry={schema_version:'0.1',topics:[{id:'T01',title:'Fixture'}]};
const s={url:'https://example.org/study?utm_source=x',title:'Fixture',publisher:'Fixture institute',published:'2025-01-01',period:'2024',scope:'Fixture territory',kind:'statistics',locator:'Table 1',relevance:'Measurement',question:'Recheck coverage',checked_on:'2026-12-21',chapters:[9],topics:['T01']};
test('adds public documentary references, merges routing, rejects conflicting observations',()=>{
 const a=mergeSources(registry,[s,s]);
 assert.deepEqual(a.receipt,{added:1,reused:1,updated:0,total:1});
 assert.deepEqual(a.registry.topics,registry.topics);
 assert.equal(a.registry.documentary_sources[0].url,'https://example.org/study');
 assert.equal(mergeSources(a.registry,[{...s,chapters:[12]}]).receipt.updated,1);
 assert.throws(()=>mergeSources(a.registry,[{...s,period:'2023'}]),/metadata_conflict/);
 assert.throws(()=>mergeSources(registry,[{...s,topics:['unknown']}]),/unknown_topic/);
 assert.throws(()=>mergeSources(registry,[{...s,url:'http://example.org'}]),/invalid_public/);
 assert.throws(()=>mergeSources(registry,[{...s,personal_profile:'x'}]),/invalid_source_fields/);
});
test('dry run and idempotent apply preserve bytes and reject locked writes',()=>{
 const dir=mkdtempSync(join(tmpdir(),'source-registry-')),path=join(dir,'themes.json');
 try{
  writeFileSync(path,JSON.stringify(registry));const before=readFileSync(path,'utf8');
  assert.equal(ingest([s],{path}).written,false);assert.equal(readFileSync(path,'utf8'),before);
  assert.equal(ingest([s],{path,apply:true}).written,true);const after=readFileSync(path,'utf8');
  assert.equal(ingest([s],{path,apply:true}).written,false);assert.equal(readFileSync(path,'utf8'),after);
  writeFileSync(path+'.lock','busy');assert.throws(()=>ingest([s],{path,apply:true}),/EEXIST/);
 }finally{rmSync(dir,{recursive:true,force:true})}
});
