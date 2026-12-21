import {readFileSync,writeFileSync,renameSync,openSync,closeSync,unlinkSync} from 'node:fs';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {randomUUID,createHash} from 'node:crypto';
import {isDeepStrictEqual} from 'node:util';
import {parseArgs} from 'node:util';
export const registryPath=fileURLToPath(new URL('./themes.json',import.meta.url));
const required=['url','title','publisher','published','period','scope','kind','locator','relevance','question','checked_on'];
const kinds=['statistics','institutional_report','public_document','reported_proposal','reported_event','research'];
function canonicalUrl(value){
 const u=new URL(value);
 if(u.protocol!=='https:'||u.username||u.password||u.port)throw Error('invalid_public_source_url');
 u.hash='';
 for(const k of [...u.searchParams.keys()])if(/^utm_|^(fbclid|gclid)$/i.test(k))u.searchParams.delete(k);
 u.searchParams.sort();
 return u.href;
}
function date(s){return /^\d{4}-\d{2}-\d{2}$/.test(s)&&Number.isFinite(Date.parse(s))&&new Date(s).toISOString().slice(0,10)===s}
function normalize(s){
 const allowed=[...required,'chapters','topics'];
 if(!s||Object.keys(s).some(k=>!allowed.includes(k))||required.some(k=>typeof s[k]!=='string'||!s[k].trim()||s[k].length>2000))throw Error('invalid_source_fields');
 if(!date(s.published)||!date(s.checked_on)||s.published>s.checked_on||!kinds.includes(s.kind))throw Error('invalid_source_date_or_kind');
 if(!Array.isArray(s.chapters)||!s.chapters.length||s.chapters.some(n=>!Number.isInteger(n)||n<1||n>13)||!Array.isArray(s.topics)||s.topics.some(t=>typeof t!=='string'))throw Error('invalid_source_routing');
 const fields=Object.fromEntries(required.map(k=>[k,s[k].trim()]));
 fields.url=canonicalUrl(fields.url);
 return {id:'src-'+createHash('sha256').update(fields.url).digest('hex').slice(0,24),...fields,chapters:[...new Set(s.chapters)].sort((a,b)=>a-b),topics:[...new Set(s.topics)].sort(),status:'reference_checked_not_conclusion'};
}
export function mergeSources(registry,batch){
 if(!Array.isArray(registry.topics)||!Array.isArray(batch)||batch.length>50)throw Error('invalid_registry_or_batch');
 const topics=new Set(registry.topics.map(t=>t.id)),records=structuredClone(registry.documentary_sources??[]);
 let added=0,reused=0,updated=0;
 for(const raw of batch){
  const s=normalize(raw);
  if(s.topics.some(t=>!topics.has(t)))throw Error('unknown_topic');
  const prior=records.find(p=>p.id===s.id);
  if(!prior){records.push(s);added++;continue}
  // Preserve previous findings; no silent change of title, period or evidence.
  const comparable=x=>Object.fromEntries(Object.entries(x).filter(([k])=>!['chapters','topics','checked_on'].includes(k)));
  if(!isDeepStrictEqual(comparable(prior),comparable(s)))throw Error('source_metadata_conflict:'+s.id);
  const merged={...prior,chapters:[...new Set([...prior.chapters,...s.chapters])].sort((a,b)=>a-b),topics:[...new Set([...prior.topics,...s.topics])].sort(),checked_on:prior.checked_on>s.checked_on?prior.checked_on:s.checked_on};
  if(isDeepStrictEqual(merged,prior))reused++;
  else{records[records.indexOf(prior)]=merged;updated++}
 }
 return {registry:{...registry,documentary_sources:records},receipt:{added,reused,updated,total:records.length}};
}
export function ingest(batch,{path=registryPath,apply=false}={}){
 let lock,tmp;
 const lockPath=path+'.lock';
 try{
  if(apply)lock=openSync(lockPath,'wx',0o600);
  const before=readFileSync(path,'utf8');
  const {registry,receipt}=mergeSources(JSON.parse(before),batch);
  const changed=receipt.added+receipt.updated>0;
  if(apply&&changed){
   tmp=path+'.'+randomUUID()+'.tmp';
   writeFileSync(tmp,JSON.stringify(registry,null,2)+'\n',{flag:'wx'});
   if(readFileSync(path,'utf8')!==before)throw Error('registry_changed');
   renameSync(tmp,path);tmp=null;
  }
  return {...receipt,changed,written:apply&&changed};
 }finally{
  if(tmp)unlinkSync(tmp);
  if(lock!==undefined){closeSync(lock);unlinkSync(lockPath)}
 }
}
if(process.argv[1]&&pathToFileURL(process.argv[1]).href===import.meta.url){
 try{
  const {values}=parseArgs({options:{apply:{type:'boolean'}}});
  console.log(JSON.stringify(ingest(JSON.parse(readFileSync(0,'utf8')),{apply:!!values.apply})));
 }catch(e){console.error(e.message);process.exitCode=1}
}
