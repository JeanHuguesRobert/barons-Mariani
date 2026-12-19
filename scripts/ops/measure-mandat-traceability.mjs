// Reproduction publique — Présomption d'Opacité Fautive.
// Aucun accès à un registre réel, service distant ou fournisseur IA.
// Licence CC BY-SA 4.0 ; les primitives importées conservent leurs licences.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { DatabaseSync } from 'node:sqlite';
import { mkdtempSync, rmSync, statSync, writeFileSync, readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { performance } from 'node:perf_hooks';
import { cpus, totalmem, arch } from 'node:os';

assert(process.argv[2], 'Usage: node scripts/ops/measure-mandat-traceability.mjs /absolute/path/to/inseme');
const repo = resolve(process.argv[2]);
const revision = 'c40942c529a83b8d15603b6d63da12846b2e6674';
const git = (...args) => execFileSync('git', ['-C', repo, ...args], {encoding:'utf8'}).trim();
assert.equal(git('rev-parse','HEAD'),revision,'Use the referenced Inseme revision');
git('diff','--quiet','HEAD','--','packages/cop-core/src','apps/platform/mcp/cop');
const load = path => import(pathToFileURL(join(repo,path)).href);
const core = path => load('packages/cop-core/src/'+path);
const {createFractalogActRecord,validateFractalogActRecord} = await core('fractalog.js');
const {createFractalogSqliteStore} = await load('apps/platform/mcp/cop/fractalogSqliteStore.js');
const {createSqliteCopEventStore} = await core('sqlite-cop-event-store.js');
const {recordGovernedAct} = await core('governed-act.js');
const {validateCopEventEnvelope} = await core('cop-event-envelope.js');
const {recordExecutionBudgetGrant,createEventSourcedExecutionBudgetLedger} = await core('execution-budget.js');
const {reserveEventSourcedDelegatedBudget} = await core('delegated-budget.js');
const hash = data => createHash('sha256').update(data).digest('hex');
const dir = mkdtempSync(join(tmpdir(),'mandat-traceability-'));
const report = {revision,node:process.version,arch:arch(),cpus:cpus().length,total_memory_bytes:totalmem(),trials:[]};
try {
 for(let trial=1;trial<=3;trial++){
  const path=join(dir,trial+'.sqlite'), start=performance.now();
  let db=new DatabaseSync(path),store=createFractalogSqliteStore(db);
  const settings={journal:db.prepare('PRAGMA journal_mode').get().journal_mode,synchronous:db.prepare('PRAGMA synchronous').get().synchronous};
  const setup_ms=performance.now()-start,N=1000,t=performance.now();
  for(let i=0;i<N;i++){
   const record=createFractalogActRecord({record_id:'rec:'+i,act_id:'act:'+i,act_kind:'decision.record',act_phase:'committed',owner_instance_ref:'agent:demo',on_behalf_of_instance_ref:'principal:demo',governed_chain:{principal_ref:'principal:demo',mandate_ref:'mandate:demo@v1',logical_agent_ref:'agent:demo'},effect:{decision:'synthetic',index:i},idempotency_key:'demo:'+i});
   assert.equal(store.append(record).ok,true);
  }
  const elapsed_ms=performance.now()-t;
  db.close();db=new DatabaseSync(path);store=createFractalogSqliteStore(db);
  const rows=db.prepare('SELECT document FROM fractalog_records').all();
  assert.equal(rows.length,N);
  assert(rows.every(row=>validateFractalogActRecord(JSON.parse(row.document)).ok));
  const first=store.get('rec:0');assert.equal(store.append(first).duplicate,true);
  first.effect.index=-1;assert.equal(validateFractalogActRecord(first).ok,false);
  assert.equal(store.append(first).ok,false);
  assert.equal(db.prepare('SELECT COUNT(*) n FROM fractalog_outbox').get().n,N);
  db.close();
  report.trials.push({trial,N,setup_ms,elapsed_ms,ms_per_record:elapsed_ms/N,records_per_second:N*1000/elapsed_ms,bytes:statSync(path).size,settings,readback:N,duplicate_detected:true,alteration_detected:true});
 }
 // Effet réel, distinct de la déclaration d'intention.
 const path=join(dir,'journal.sqlite'),doc=join(dir,'decision.txt');
 let store=createSqliteCopEventStore(path);
 writeFileSync(doc,'Decision experimentale: approuver la version 1.\n');
 const observed=hash(readFileSync(doc)),t=performance.now();
 const result=recordGovernedAct(store,{principal_ref:'principal:demo',mandate_ref:'mandate:demo@v1',logical_agent_ref:'agent:demo',handler_instance_ref:'handler:local',capability:'document.write',invocation_input:{target:'decision.txt'},effect:{target:'decision.txt',sha256:observed},outcome:'ok'});
 const elapsed_ms=performance.now()-t;
 assert(result.ok);store.close();store=createSqliteCopEventStore(path);
 const events=store.listTopic(result.topic_id);
 assert.deepEqual(events.map(x=>x.payload.kind),['CapabilityInvocation','Act','Trace','Imputation']);
 assert(events.every(e=>validateCopEventEnvelope(e).ok && e.mandate_ref==='mandate:demo@v1'));
 assert.equal(events[2].payload.effect.sha256,hash(readFileSync(doc)));
 assert.deepEqual(result.receipt.event_ids,events.map(e=>e.event_id));
 report.real_effect={event_count:events.length,event_kinds:events.map(e=>e.payload.kind),elapsed_ms,actual_file_effect_verified:true,receipt_matches:true};
 store.close();
 // Trois niveaux de sous-délégation, quatre journaux indépendants.
 // Unité max_steps, non monétaire ; les références de mandat sont synthétiques.
 const stores=['root','a','b','c'].map(n=>createSqliteCopEventStore(join(dir,n+'.db'),{guardBudgetHistory:true}));
 const [root,a,b,c]=stores;
 try{
  const start=performance.now();
  recordExecutionBudgetGrant(root,{budget_id:'root',mandate_ref:'mandate:root',principal_ref:'principal:demo',limits:{max_steps:100}});
  const parent=createEventSourcedExecutionBudgetLedger({store:root,budget_id:'root',require_authority_grant:true});
  const delegate=(store,child_store,parent_ledger,id,n)=>reserveEventSourcedDelegatedBudget({store,child_store,parent_ledger,child_budget_id:id,child_mandate_ref:'mandate:'+id,principal_ref:'principal:demo',child_source_ref:'cop://demo/'+id,allocation:{max_steps:n},idempotency_key:'allocation:'+id});
  const A=delegate(root,a,parent,'a',60);assert(A.ok,JSON.stringify(A));
  assert.equal(delegate(root,b,parent,'excess',41).error,'budget_exhausted');
  const B=delegate(a,b,A.child_ledger,'b',30);assert(B.ok,JSON.stringify(B));
  const C=delegate(b,c,B.child_ledger,'c',10);assert(C.ok,JSON.stringify(C));
  assert.equal(C.child_ledger.reserve({idempotency_key:'excess',expected_version:C.child_ledger.snapshot().version,demand:{max_steps:11}}).error,'budget_exhausted');
  const work=C.child_ledger.reserve({idempotency_key:'task',expected_version:C.child_ledger.snapshot().version,demand:{max_steps:5}});assert(work.ok);
  assert.equal(C.close().error,'child_reservations_outstanding');
  assert(C.child_ledger.settle({reservation_id:work.reservation.reservation_id,expected_version:C.child_ledger.snapshot().version,usage:{max_steps:3}}).ok);
  for(const d of [C,B,A]){
   const closed=d.close();assert(closed.ok,JSON.stringify(closed));assert.match(closed.evidence.source_hash,/^sha256:[a-f0-9]{64}$/);
  }
  assert.equal(parent.snapshot().settled.max_steps,3);
  assert.equal(parent.snapshot().available.max_steps,97);
  assert.equal(root.listTopic('execution-budget:c').length,0);
  assert(stores.every(s=>s.auditCommitments().ok));
  report.recursion={journals:4,delegation_depth:3,initial:100,settled:3,available:97,overallocation_refused:true,local_leaf_history_absent_from_root:true,all_commitments_verified:true,elapsed_ms:performance.now()-start,event_counts:stores.map(s=>s.replay().length)};
 }finally{stores.forEach(s=>s.close());}
 console.log(JSON.stringify(report,null,2));
}finally{rmSync(dir,{recursive:true,force:true});}
