// Local pilot; no vote, publication, database or external provider call.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
const problem = JSON.parse(readFileSync(new URL('./problem.json',import.meta.url)));
const {createProposalLineage} = await import(pathToFileURL(resolve(process.argv[2], 'packages/brique-kudocracy/src/lib/proposal-lineage.js')));
const graph = createProposalLineage();
const root = await graph.append({instance_id:'c2038-pilot', proposition_id:'P1',operation:'instantiate',title:'Quatre jours groupés',description:'Hypothèse: trois nuits en ville, un aller-retour hebdomadaire.',tags:problem.tags});
// Synthetic contributions, not evidence about real residents.
const contribution = Object.freeze({id:'C1',kind:'objection',register:'D4',source:root.version_ref,text:'Si une obligation familiale impose le retour quotidien, le modèle groupé ne convient pas.',origin:'synthetic_fixture'});
const variant = await graph.append({instance_id:root.instance_id,proposition_id:'P2',operation:'fork',parents:[root.version_ref],title:'Quatre jours avec retour quotidien',description:'Alternative conditionnelle pour les foyers qui doivent rentrer chaque soir.',tags:problem.tags});
assert.equal(graph.get(root.version_ref),root); assert.notEqual(root.proposition_id,variant.proposition_id); assert.equal(variant.parents[0],root.version_ref);
const question = {id:'Q1',kind:'local_packet_fixture',problem:problem.id,proposal:variant.version_ref,trigger:contribution.id,mission:'Calculer les distances hebdomadaires des trois scénarios',status:'open'};
const km = d=>2*problem.D1.distance_one_way_km*d;
const result = {question:question.id,problem:problem.id,proposal:variant.version_ref,baseline_km:km(5),daily_four_km:km(4),grouped_four_km:km(1),status:'conditional_calculation',effect:'none'};
assert.deepEqual([result.baseline_km,result.daily_four_km,result.grouped_four_km],[500,400,100]);
assert.equal(result.question,question.id); assert.equal(result.problem,problem.id); assert.equal(result.proposal,variant.version_ref);
const revision = await graph.append({instance_id:root.instance_id,proposition_id:'P1',operation:'revise',parents:[root.version_ref],title:root.title,description:root.description+' Le calcul suppose la possibilité de rester trois nuits sur place; contrainte C1 à examiner. Résultat Q1: 100 km contre 500 km.',tags:problem.tags});
assert.equal(revision.proposition_id,root.proposition_id);assert.notEqual(revision.version_ref,root.version_ref);assert.equal(graph.list().length,3); assert.ok(graph.list().every(v=>v.effect==='none'));
console.log(JSON.stringify({status:'local_test_pass',problem:problem.id,contribution,question:{...question,status:'answered_locally'},result,versions:graph.list(),limits:['synthetic contribution','no real CPS admission','no persistent service','no human participant','no vote']},null,2));
