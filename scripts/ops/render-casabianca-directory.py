#!/usr/bin/env python3
"""Deterministic directory for the historical persons in the collation of Moussia.
The canonical graph remains the TSV pair; selected pages are derived readers.
"""
from pathlib import Path
import argparse, csv, re, json, collections

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'musee-mariani/casabianca'
OUT=ROOT/'projects/rise-and-fall/projections/casabianca-personnes'
SEL=ROOT/'projects/rise-and-fall/projections/resources-working.yml'
BEGIN='  # BEGIN generated Casabianca directory'
END='  # END generated Casabianca directory'
# The first graph tranche excludes new contemporary names; Moussia is already
# the identified author of the work, but her personal notice is not selected here.
EXCLUDED={'CAS-MOUSSIA'}
def rows(name):
    with (BASE/name).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def generate():
    people=rows('personnes.tsv');rels=rows('relations.tsv')
    by={p['id']:p for p in people}
    assert len(people)==len(by)
    edges=set(); graph=collections.defaultdict(list)
    for r in rels:
        a,k,b=r['sujet'],r['relation'],r['objet']
        assert a in by and b in by and a!=b
        key=(min(a,b),k,max(a,b)) if k=='conjoint_de' else (a,k,b)
        assert key not in edges,key
        edges.add(key)
        if k=='parent_de':graph[a].append(b)
        else:assert k=='conjoint_de'
    def visit(a,active):
        assert a not in active,'cycle '+a
        for b in graph[a]:visit(b,active|{a})
    for a in by:visit(a,set())
    # Selection of historical records from the collated tables; modern branches remain partial.
    ids={p['id'] for p in people if re.search(r'tableau p\.(139|140|141|142|143|144|145|146|147|148|149|150|152|153|154|155|156|157|158)\b',p['pages_notes'],re.I)}-EXCLUDED
    bios=collections.defaultdict(list)
    seen=set()
    for b in rows('biographies.tsv'):
        assert b['personne'] in by and b['notice'] and b['localisateur']
        assert b['statut'] in {'rapporte','source_independante'}
        assert (b['statut']=='source_independante')==bool(b['url'])
        key=(b['personne'],b['source'],b['localisateur'])
        assert key not in seen,key
        seen.add(key);bios[b['personne']].append(b)
    def name(i):
        p=by[i]
        return ' '.join(v for v in [p['prenoms_alias'],p['nom']] if v) or i
    def file(i):return 'casabianca-personne-'+i.lower()
    def link(i):
        return f'[{name(i)}]({file(i)}.md)' if i in ids else name(i)
    def fm(title):
        return '\n'.join(['---','title: '+json.dumps(title,ensure_ascii=False),'date: "2026-12-28"','status: working-draft','language: fr','document_role: derived','document_kind: documentary-directory','visibility: public','license: CC BY-SA 4.0','---',''])
    index='casabianca-annuaire'
    title='Annuaire généalogique des Casabianca'
    content=fm(title)+'\n# '+title+'\n\n'
    content+='Collation des tableaux 1 à 15 (p. 139–158, p. 151 blanche) de Rose-Marie de Casabianca (2010), complétée par des renvois au récit. Couverture historique des Neri, Rossi, branche d’en haut, branche sénatoriale, Ampugnani, Normandie, Bastia et Donati. Les tableaux de descendance contemporaine sont encore partiels. Les parenthèses de la source indiquent une mention datée, et non une naissance. Les relations sont rapportées par Moussia ; elles ne constituent pas une vérification indépendante des actes.\n\n'
    content+=f'**{len(ids)} personnes disposant d’une fiche.**\n\n'
    content+=f'**{len(ids & set(bios))} fiches enrichies de notices biographiques**, avec distinction entre le récit familial et les sources indépendantes.\n\n'
    content+='[Lire le chapitre Les Casabianca](https://riseandfall.baronsmariani.org/ressources/casabianca.html) · [Dossier de sources](https://riseandfall.baronsmariani.org/ressources/casabianca-dossier-sources.html)\n\n'
    content+='| Personne | Naissance / baptême | Décès |\n|---|---|---|\n'
    for i in sorted(ids,key=lambda i:(by[i]['nom'].casefold(),by[i]['prenoms_alias'].casefold(),i)):
        p=by[i];content+=f'| {link(i)} | {p["naissance"] or "—"} | {p["deces"] or "—"} |\n'
    result={index:content}
    for i in sorted(ids):
        p=by[i];title=name(i)
        body=fm(title)+'\n# '+title+'\n\n'
        body+=f'[Retour à l’annuaire]({index}.md)\n\n'
        body+=f'Identifiant : `{i}`.\n\n'
        for key,label in [('naissance','Naissance / baptême'),('deces','Décès'),('lieux','Lieux')]:
            if p[key]:body+=f'- **{label} :** {p[key]}\n'
        body+=f'- **Source :** Rose-Marie de Casabianca (2010), {p["pages_notes"]}.\n- **Statut :** {p["statut_source"]}.\n\n'
        for status,title in [('rapporte','Biographie d’après Moussia'),('source_independante','Sources indépendantes et confrontation')]:
            entries=[b for b in bios[i] if b['statut']==status]
            if entries:
                body+=f'## {title}\n\n'
                for b in entries:
                    loc=b['localisateur']
                    cite=f'[{b["source"]} — {loc}]({b["url"]})' if b['url'] else f'Moussia (2010), {loc}'
                    body+=f'{b["notice"]}\n\n*Source : {cite}.*\n\n'
        for title,items in [('Parents',[(r['sujet'],r) for r in rels if r['relation']=='parent_de' and r['objet']==i]),('Enfants',[(r['objet'],r) for r in rels if r['relation']=='parent_de' and r['sujet']==i]),('Conjoints',[(r['objet'] if r['sujet']==i else r['sujet'],r) for r in rels if r['relation']=='conjoint_de' and i in (r['sujet'],r['objet'])])]:
            # Do not project personal relationship data for a modern nonselected subject.
            items=[(other,r) for other,r in items if other in ids]
            if items:
                body+=f'## {title}\n\n'
                for other,r in items:body+=f'- {link(other)} — {r["note"] or "Moussia, relevé antérieur"}.\n'
                body+='\n'
        result[file(i)]=body.rstrip()+"\n"
    selection=SEL.read_text()
    block=BEGIN+'\n'
    for item in [index]+sorted(k for k in result if k!=index):
        block+=f'  - id: {item}\n    route: /ressources/{item}.html\n    source: {OUT.relative_to(ROOT)}/{item}.md\n'
    block+=END
    if BEGIN in selection:
        selection=re.sub(re.escape(BEGIN)+r'[\s\S]*?'+re.escape(END),lambda _:block,selection,count=1)
    else:selection=selection.replace('resources:\n','resources:\n'+block+'\n',1)
    return result,selection,len(people),len(rels)
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    result,selection,n,m=generate()
    OUT.mkdir(parents=True,exist_ok=True)
    for key,body in result.items():
        p=OUT/(key+'.md')
        if args.check:assert p.read_text()==body,p
        else:p.write_text(body)
    assert set(p.stem for p in OUT.glob('*.md'))==set(result)
    if args.check:assert SEL.read_text()==selection
    else:SEL.write_text(selection)
    print(f'CASABIANCA_DIRECTORY_PASS persons={n} relations={m} public_notices={len(result)-1}')
if __name__=='__main__':main()
