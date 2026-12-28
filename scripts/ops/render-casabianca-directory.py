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
# No blanket extension to contemporary descendants. The Principal explicitly
# requested the deceased author's own historical notice on 2026-12-28.
EXCLUDED=set()
EXPLICITLY_SELECTED={'CAS-MOUSSIA'}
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
    # Selection of historical records from tables or explicitly selected historical narrative; modern branches remain partial.
    ids={p['id'] for p in people if re.search(r'tableau p\.(139|140|141|142|143|144|145|146|147|148|149|150|152|153|154|155|156|157|158)\b',p['pages_notes'],re.I) or 'sélection historique hors tableaux' in p['pages_notes']}|EXPLICITLY_SELECTED
    ids-=EXCLUDED
    assert ids<=set(by)
    bios=collections.defaultdict(list)
    seen=set()
    for b in rows('biographies.tsv'):
        assert b['personne'] in by and b['notice'] and b['localisateur']
        assert b['statut'] in {'rapporte','source_independante','temoignage'}
        if b['statut']=='temoignage':assert b['source'].startswith('TEMOIGNAGE-')
        assert (b['statut']=='source_independante')==bool(b['url'])
        key=(b['personne'],b['source'],b['localisateur'])
        assert key not in seen,key
        seen.add(key);bios[b['personne']].append(b)
    # A primary external source must resolve to a linked entry in that person's dossier.
    source_urls={}
    for entries in bios.values():
        for b in entries:
            if b['url']:source_urls.setdefault(b['source'],b['url'])
    for p in people:
        if p['source']!='CASABIANCA-2010-MOUSSIA':
            assert any(b['source']==p['source'] and b['url'] for b in bios[p['id']]),p['id']
    for r in rels:
        assert r['source']=='CASABIANCA-2010-MOUSSIA' or r['source'] in source_urls,r
    def source_label(p):
        if p['source']=='CASABIANCA-2010-MOUSSIA':return 'Rose-Marie de Casabianca (2010)'
        b=next(b for b in bios[p['id']] if b['source']==p['source'] and b['url'])
        return f'[{p["source"]}]({b["url"]})'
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
    content+='Collation des tableaux 1 à 15 (p. 139–158, p. 151 blanche) de Rose-Marie de Casabianca (2010), complétée par des renvois au récit. Couverture historique des Neri, Rossi, branche d’en haut, branche sénatoriale, Ampugnani, Normandie, Bastia et Donati. Les tableaux de descendance contemporaine sont encore partiels. Les parenthèses de la source indiquent une mention datée, et non une naissance. Les relations distinguent le récit de Moussia, les sources extérieures et les liens hypothétiques ; elles ne constituent pas toutes une vérification des actes.\n\n'
    content+=f'**{len(ids)} personnes disposant d’une fiche.**\n\n'
    content+=f'**{len(ids & set(bios))} fiches enrichies de notices biographiques**, avec distinction entre le récit familial et les sources indépendantes.\n\n'
    content+='[Lire le chapitre Les Casabianca](https://riseandfall.baronsmariani.org/ressources/casabianca.html) · [Dossier de sources](https://riseandfall.baronsmariani.org/ressources/casabianca-dossier-sources.html) · [Bibliographie et index](https://riseandfall.baronsmariani.org/ressources/casabianca-bibliographie-index.html)\n\n'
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
        body+=f'- **Source :** {source_label(p)}, {p["pages_notes"]}.\n- **Statut :** {p["statut_source"]}.\n\n'
        for status,title in [('rapporte','Biographie d’après Moussia'),('temoignage','Témoignages familiaux attribués'),('source_independante','Sources indépendantes et confrontation')]:
            entries=[b for b in bios[i] if b['statut']==status]
            if entries:
                body+=f'## {title}\n\n'
                for b in entries:
                    loc=b['localisateur']
                    cite=f'[{b["source"]} — {loc}]({b["url"]})' if b['url'] else (loc if b['statut']=='temoignage' else f'Moussia (2010), {loc}')
                    body+=f'{b["notice"]}\n\n*Source : {cite}.*\n\n'
        for title,items in [('Parents',[(r['sujet'],r) for r in rels if r['relation']=='parent_de' and r['objet']==i]),('Enfants',[(r['objet'],r) for r in rels if r['relation']=='parent_de' and r['sujet']==i]),('Conjoints',[(r['objet'] if r['sujet']==i else r['sujet'],r) for r in rels if r['relation']=='conjoint_de' and i in (r['sujet'],r['objet'])])]:
            # Do not project personal relationship data for a modern nonselected subject.
            items=[(other,r) for other,r in items if other in ids]
            if items:
                body+=f'## {title}\n\n'
                for other,r in items:
                    qualifier=('**Filiation hypothétique** — ' if r['relation']=='parent_de' else '**Alliance hypothétique** — ') if r['statut']=='hypothese' else ''
                    provenance=f' ([{r["source"]}]({source_urls[r["source"]]}))' if r['source']!='CASABIANCA-2010-MOUSSIA' else ''
                    body+=f'- {qualifier}{link(other)} — {r["note"] or "Moussia, relevé antérieur"}{provenance}.\n'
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
def bibliographic_annex():
    bib=rows('bibliographie-moussia.tsv')
    idx=rows('index-moussia.tsv')
    people={p['id']:p for p in rows('personnes.tsv')}
    assert len({b['id'] for b in bib})==len(bib)
    assert len({(i['page_index'],i['entree']) for i in idx})==len(idx)
    for i in idx:
        assert all(p in people for p in i['personnes_candidates'].split(';') if p)
    statuses={'cite':'Cité par Moussia','a_retrouver':'À retrouver','notice_retrouvee':'Notice retrouvée','mention_independante':'Mention indépendante','texte_partiellement_consulte':'Texte partiellement consulté'}
    title='Casabianca — bibliographie et index de Moussia'
    s='---\ntitle: "'+title+'"\ndate: "2026-12-28"\nstatus: working-draft\nlanguage: fr\ndocument_role: derived\nvisibility: public\nlicense: CC BY-SA 4.0\ngenerated_by: ChatGPT\n---\n\n# '+title+'\n\n'
    s+='Relevé de Rose-Marie de Casabianca (2010), bibliographie pp.179–181 et index pp.185–187. Une référence citée ne signifie pas que son texte a été consulté. Les éditions sont d’abord celles indiquées par Moussia ; les notes distinguent les données nouvelles. Les entrées N/R distinguent les deux branches dans l’index original.\n\n'
    s+=f'**{len(bib)} références et {len(idx)} entrées d’index.**\n\n'
    s+='[Dossier de sources](casabianca-dossier-sources.md) · [Annuaire](../../projections/casabianca-personnes/casabianca-annuaire.md)\n\n'
    s+='## Bibliographie\n\n| Page | Auteur et titre | Édition indiquée | État et rapprochements |\n|---|---|---|---|\n'
    for b in bib:
        title=b['titre']; author=b['auteur']
        state=statuses[b['etat']]
        if b['url']:state=f'[{state}]({b["url"]})'
        s+=f'| {b["page"]} | {author+" — " if author else ""}{title} | {b["edition_selon_moussia"]} | {state}. {b["note"]} |\n'
    s+='\n## Index des principaux noms cités\n\n| Entrée de Moussia | Pages citées | Raccord au graphe |\n|---|---|---|\n'
    for i in idx:
        links=[]
        for id in filter(None,i['personnes_candidates'].split(';')):
            p=people[id]; label=p['prenoms_alias']+' '+p['nom']
            target=OUT/('casabianca-personne-'+id.lower()+'.md')
            links.append(f'[{label}](../../projections/casabianca-personnes/{target.name})' if target.exists() else label)
        state=' ; '.join(links) or i['type'].replace('_',' ')
        if i['type']=='ambigu':state='Ambiguïté : '+state
        s+=f'| {i["entree"]} | {i["pages_citees"]} | {state} |\n'
    return s.rstrip()+'\n'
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
    appendix=ROOT/'projects/rise-and-fall/manuscript/annexes/casabianca-bibliographie-index.md'
    bibliography=bibliographic_annex()
    if args.check:assert appendix.read_text()==bibliography,appendix
    else:appendix.write_text(bibliography)
    print(f'CASABIANCA_DIRECTORY_PASS persons={n} relations={m} public_notices={len(result)-1}')
if __name__=='__main__':main()
