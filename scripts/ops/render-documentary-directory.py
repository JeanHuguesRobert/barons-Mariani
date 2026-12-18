#!/usr/bin/env python3
"""Deterministic public Markdown projection of reviewed documentary register batches."""
import argparse
import json
from pathlib import Path
import re
import hashlib
import subprocess

ROOT=Path(__file__).resolve().parents[2]
BASE=Path("musee-mariani/lieux/couvent-des-capucins")
OUT=Path("projects/rise-and-fall/projections/gaffory-personnes")
SELECTION=Path("projects/rise-and-fall/projections/resources-working.yml")
INPUTS=[BASE/"gaffory-register.json",BASE/"gaffory-register-descendance.json"]
RECEIPTS={
 "gaffory-register.json":("4855d97370a240855fef211fb2f8cbf6cca2fc9f","5e48ad39-6f51-46ce-8c0e-ef4a279e2f63"),
 "gaffory-register-descendance.json":("ccbfd14fcf9dd3f2c2bbbe5c585334e4a1c7dd80","3eef5e23-5d8a-4512-b1b6-ce6441160660"),
}
TOKEN=re.compile(r"[a-z0-9][a-z0-9-]*\Z")
PIN=re.compile(r"https://github\.com/JeanHuguesRobert/barons-Mariani/blob/[0-9a-f]{40}/[^\s]+\Z")
STATUS={"disputed":"Discordant — à arbitrer","better_documented_not_final":"Mieux documenté, non définitif","reported_not_located":"Sépulture rapportée, restes non localisés","reported":"Rapporté","historiographical":"Attestation historiographique","secondary":"Source secondaire","secondary_convergent":"Sources secondaires convergentes","working_reading":"Lecture de travail d’acte","unresolved":"Non résolu","probable":"Probable","provisional":"Provisoire","hypothesis":"Hypothèse à vérifier","historiographical_decree_not_seen":"Décret rapporté, original non consulté","reported_in_notarial_reproduction":"Rapporté dans une reproduction notariale"}
KINDS={"birth":"Naissance","birth_date_alternative":"Variantes de date de naissance","death":"Décès","baptism":"Baptême","burial":"Inhumation","identity":"Identification","identity_candidate":"Rapprochement d’identité proposé","name_candidate":"Patronyme proposé","name_change":"Relèvement de nom","external_identifier":"Identifiant externe"}
REL={"parent_of":("Parent proposé ou attesté de","Enfant proposé ou attesté de"),"spouse_of":("Union avec","Union avec"),"godparent_of":("Parrainage de","Parrain ou marraine proposé de")}
MISSIONS={
 "gaffori-jean-pierre":["Retrouver le registre baptismal de Corte (1704–1710), en priorité autour du 23 septembre 1704, date rapportée sans acte vérifié. Confirmer sa conservation auprès de la mairie ou des Archives de Haute-Corse ; relever la cote, la naissance, le baptême et la filiation. [État de l’enquête et références](https://github.com/JeanHuguesRobert/barons-Mariani/blob/main/projects/1755/sources/notice-jean-pierre-gaffori.md).","Retrouver la preuve familiale signalée de l’inhumation, les registres conventuels et les rapports archéologiques des Capucins."],
 "gaffori-francois-antoine":["Retrouver l’acte de naissance (14 ou 17 août 1744).","Vérifier le parrainage de 1776 et distinguer les homonymes."],
 "gaffori-giovan-pietro-1782":["Retrouver les actes de naissance, mariage et filiation avec François-Antoine."],
 "gaffori-francois-marie-1803":["Retrouver la naissance de Corte (27 ou 28 octobre 1803) et le mariage du 24 avril 1827."],
 "gaffori-ange-michel-1832":["Retrouver l’acte de naissance de 1832 et le mariage avec Apollonie."],
 "gaffori-madeleine-1886":["Retrouver le mariage de 1886 et les actes de filiation de Madeleine."],
 "orenga-joseph-1858":["Retrouver le décret du 10 décembre 1910 et le dossier préparatoire, puis l’acte de mariage de 1886."],
 "orenga-louis-1887":["Retrouver la naissance à Bastia en 1887 et le mariage avec Marie-Louise Blanc."],
 "orenga-anne-marie-madeleine-1924":["Retrouver l’acte de naissance à Lyon en 1924 et vérifier la filiation Louis–Blanc."],
 "gaffori-francesco-antonio-1801":["Contrôler la qualité du signataire de 1801 et retrouver le mariage parental ; ne pas fusionner avec le fils du général."],
 "gaffori-maria-vincenza-1777":["Collationner les actes de 1777, 1801 et 1833 et préciser les cotes."],
 "mariani-antoine-dominique":["Retrouver l’acte baptismal de Muracciole de 1776."],
}
def text(x):
    return str(x).replace("\n"," ").replace("|","\\|").replace("[","\\[").replace("]","\\]").replace("<","&lt;").replace(">","&gt;")
def value(v):
    labels={"year":"Année","date":"Date","dates":"Dates","month":"Mois","place":"Lieu","precision":"Précision","role":"Rôle","surname":"Patronyme","authorized_name":"Nom autorisé","source_id":"Identifiant source","distinct_from_candidate":"À distinguer de"}
    if isinstance(v,dict):return " ; ".join(f"{labels.get(k,k)} : {value(x)}" for k,x in v.items())
    if isinstance(v,list):return " / ".join(value(x) for x in v)
    return text(v)
def fm(title,name):
    return "---\n"+ "\n".join(f"{k}: {json.dumps(v,ensure_ascii=False)}" for k,v in {
      "title":title,"author":"unknown","affiliation":"Institut Mariani / C.O.R.S.I.C.A.","license":"CC BY-SA 4.0","update_policy":"UP-DEFAULT-REVIEWED","date":"2026-12-12","language":"fr","document_role":"derived","document_kind":"documentary-directory","visibility":"public","lifecycle_state":"working","status":"working-paper","canonical_url":f"https://riseandfall.baronsmariani.org/ressources/{name}.html"}.items())+"\nprovenance:\n  origin_type: repository\n  origin_repository: JeanHuguesRobert/barons-Mariani\n  origin_ref: musee-mariani/lieux/couvent-des-capucins/gaffory-register.json\n  origin_date: 2026-12-10\n  derived_from:\n    - musee-mariani/lieux/couvent-des-capucins/gaffory-register-descendance.json\nreview:\n  status: unreviewed\n  reviewed_by: []\n---\n\n"
def route(i):return "gaffory-personne-"+i
def read(root):
    people={}; edges={}; batches=[]
    for path in INPUTS:
        raw=(root/path).read_bytes()
        rev,_=RECEIPTS[path.name]
        if subprocess.check_output(["git","-C",str(root),"show",rev+":"+path.as_posix()])!=raw:
            raise ValueError("register differs from recorded immutable batch; add a new verified receipt")
        seed=json.loads(raw)
        if seed["schema"]!="subject-directory.seed/v1" or seed["visibility"]!="open" or seed["namespace"]!="corpus-mariani" or seed["register"]!="gaffory":raise ValueError("unapproved scope")
        for src in seed["sources"].values():
            if not PIN.fullmatch(src["uri"]):raise ValueError("unpinned public source")
        for p in seed["subjects"]:
            if not TOKEN.fullmatch(p["id"]) or p["id"] in people or p["subject_kind"]!="deceased_person":raise ValueError("invalid historical subject")
            people[p["id"]]=(p,seed["sources"])
        for r in seed["relationships"]:
            if r["id"] in edges or r["kind"] not in REL:raise ValueError("duplicate or unknown relation")
            edges[r["id"]]=(r,seed["sources"])
        batches.append((path,hashlib.sha256(raw).hexdigest(),{p["id"] for p in seed["subjects"]}))
    for r,_ in edges.values():
        if r["subject"] not in people or r["object"] not in people:raise ValueError("missing relation endpoint")
    return people,edges,batches
def cite(a,sources):
    if a["status"] not in STATUS or not a["locator"]:raise ValueError("missing qualification")
    return f"[{text(a['locator'])}]({sources[a['source']]['uri']})"
# Explicit documentary display-name decomposition, not an identity assertion.
# Unknown surname is deliberately not inferred from Maria Catarina's given names.
NAME_PARTS = {
 "gaffori-jean-pierre":("Gaffori","Jean-Pierre"),
 "gaffori-francois-antoine":("Gaffori","François-Antoine"),
 "matra-faustina":("Matra","Faustina"),
 "sansonetti-marie-apollonie":("Sansonetti","Marie-Apollonie"),
 "gaffori-francesco-antonio-1801":("Gaffori","Francesco Antonio"),
 "maria-catarina-1777":("","Maria Catarina"),
 "gaffori-maria-vincenza-1777":("Gafforio","Maria Vincenza Luigia"),
 "mariani-hyacinthe-1778":("Mariani","Hyacinthe"),
 "mariani-antoine-dominique":("Mariani","Antoine-Dominique"),
 "gaffori-giovan-pietro-1782":("Gaffori","Giovan Pietro"),
 "biguglia-nobilia":("Biguglia","Nobilia"),
 "gaffori-francois-marie-1803":("Gaffori","François-Marie"),
 "filippini-marie-madeleine-1811":("Filippini","Marie-Madeleine"),
 "gaffori-ange-michel-1832":("Gaffori","Ange-Michel"),
 "gaffori-apollonie-1837":("Gaffori","Apollonie"),
 "gaffori-madeleine-1886":("de Gaffory","Madeleine"),
 "orenga-joseph-1858":("Orenga","Jean Louis Joseph"),
 "orenga-etienne-louis-1818":("Orenga","Etienne-Louis"),
 "orenga-louis-1887":("Orenga de Gafforj","Louis"),
 "blanc-marie-louise":("Blanc","Marie-Louise"),
 "orenga-anne-marie-madeleine-1924":("Orenga de Gafforj","Anne-Marie Madeleine"),
 "luisi-jean-francois-1910":("Luisi","Jean François"),
 "mariani-maria-scolastica":("Mariani","Maria Scolastica"),
 "filippini-michelangelo":("Filippini","Michelangelo"),
 "gaffori-giulia-mattea":("Gafforj","Giulia Mattea"),
 "colonna-ceccaldi-andre":("Colonna-Ceccaldi","André"),
}
def dates(p,kind):
    assertions=[a for a in p["assertions"] if a["kind"] in (kind,kind+"_date_alternative")]
    years=set()
    for a in assertions:
        v=a["value"]
        if "year" in v: years.add(str(v["year"]))
        if "date" in v: years.add(v["date"][:4])
        for d in v.get("dates",[]):years.add(d[:4])
    if not years:return "—"
    display=" / ".join(sorted(years))
    if any(a["value"].get("precision")=="estimated" for a in assertions): display+=" (env.)"
    if any(a["status"]=="disputed" for a in assertions):display+=" (?)"
    return display
def table_model(people,extension="md"):
    import unicodedata
    def key(s):return "".join(c for c in unicodedata.normalize("NFD",s.casefold()) if not unicodedata.combining(c))
    if set(NAME_PARTS)!=set(people):raise ValueError("review explicit name decomposition")
    rows=[]
    for i,(p,_) in sorted(people.items(),key=lambda x:(not NAME_PARTS[x[0]][0],key(NAME_PARTS[x[0]][0]),key(NAME_PARTS[x[0]][1]))):
        surname,given=NAME_PARTS[i]
        rows.append([surname or "—",{"label":given,"href":route(i)+"."+extension},dates(p,"birth"),dates(p,"death")])
    return {"columns":["Patronyme","Prénoms (fiche)","Naissance","Décès"],"rows":rows}
def inox_table(people,format="md"):
    import os
    runtime=Path(os.environ.get("INOX_REPO",str(ROOT.parent/"Inox")))
    if not runtime.is_dir() and "INOX_REPO" not in os.environ:
        runtime=Path("/srv/cogentia/repos/Inox")
    revision="f51b88734c1a274adaff38926b5cd734d56d20b7"
    # Like factory-site.py, consume the declared Git revision rather than
    # forcing an independently evolving canonical checkout to stay pinned.
    # This is a bounded dependency bundle, removed immediately after rendering.
    import tempfile
    paths=("tools/web-table/render.mjs","lib/web-table.nox","experiments/javascript-inox/toy-runner.js","package.json")
    with tempfile.TemporaryDirectory(prefix="inox-table-") as td:
        bundle=Path(td)
        for name in paths:
            target=bundle/name;target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(subprocess.check_output(["git","-C",str(runtime),"show",revision+":"+name]))
        runner=bundle/"tools/web-table/render.mjs"
        return subprocess.check_output(["node",str(runner),format],input=json.dumps(table_model(people,format),ensure_ascii=False),text=True)

def documentary_metadata(batches, subject=None):
    """Machine-readable provenance, excluded from the reader's body."""
    records=[]
    for path,sha,ids in batches:
        if subject is not None and subject not in ids:continue
        rev,receipt=RECEIPTS[path.name]
        records.append({"source":path.as_posix(),"revision":rev,"sha256":sha,
                        "fractalog_act":receipt})
    metadata={"register_batches":records}
    if subject is not None:metadata["subject_id"]="subject:corpus-mariani:"+subject
    return "documentary_provenance: "+json.dumps(metadata,ensure_ascii=False)+"\n"

def generate(root):
    people,edges,batches=read(root)
    out={}
    index="gaffory-annuaire"
    back=f"[Retour à l’annuaire]({index}.md) · [Looking for Gaffory](https://riseandfall.baronsmariani.org/revolutions-lumineuses.html) · [Contribuer à l’enquête](https://riseandfall.baronsmariani.org/contribuer.html)\n\n"
    body=f"# Looking for Gaffory — annuaire documentaire\n\nParcourez les fiches de {len(people)} personnes liées à Jean-Pierre Gaffori, à sa famille et à son histoire. Retrouvez leurs dates, leurs liens familiaux, les sources de notre enquête et les pistes de recherche encore ouvertes. L’une de ces recherches concerne la sépulture de Jean-Pierre Gaffori, dont les restes n’ont pas encore été localisés.\n\n"
    body+="[Consulter le dossier de l’enquête](https://riseandfall.baronsmariani.org/revolutions-lumineuses.html) · [Apporter une source ou une correction](https://riseandfall.baronsmariani.org/contribuer.html)\n\n## Personnes\n\n"
    body+="Les personnes sont classées par nom de famille. (?) : date discordante ; (env.) : estimation ; — : non renseigné. Cliquez sur un prénom pour consulter sa fiche.\n\n"
    body+=inox_table(people)
    body+="\n## Pièces recherchées\n\n"
    for i,missions in MISSIONS.items():
        body+=f"- [{text(people[i][0]['name'])}]({route(i)}.md) : "+ " ".join(missions)+"\n"
    body+="\n## Sources et méthode\n\nLes fiches rassemblent les informations recueillies au cours de notre enquête. Elles renvoient aux sources utilisées et signalent les divergences qui restent à résoudre. Vous pouvez également consulter les données de l’annuaire :\n\n"
    for path,sha,_ in batches:
        rev,receipt=RECEIPTS[path.name]
        label="Premières recherches sur Gaffory et sa famille" if path.name=="gaffory-register.json" else "Recherches complémentaires sur la descendance"
        body+=f"- [{label} — données au format JSON](https://github.com/JeanHuguesRobert/barons-Mariani/blob/{rev}/{path.as_posix()})\n"
    help_topics=[
        {"id":"search","label":"Comment trouver une personne ?","description":"Saisissez un nom, un prénom ou une année dans le champ Rechercher. Cliquez sur un en-tête pour changer l’ordre du tableau. Cliquez sur un prénom pour ouvrir la fiche et ses sources. Si rien ne correspond, essayez une autre graphie du nom."},
        {"id":"dates","label":"Que signifient les dates incertaines ?","description":"(?) signale une divergence documentaire ; (env.) une estimation ; — une donnée non renseignée. Plusieurs années séparées par une barre oblique correspondent aux variantes recensées. Consultez la fiche de la personne pour retrouver les sources et les pièces encore recherchées."},
    ]
    metadata="visibility: \"public\"\ninteractive_table: true\ncontextual_help: "+json.dumps(help_topics,ensure_ascii=False)+"\n"+documentary_metadata(batches)
    out[index+".md"]=fm("Looking for Gaffory — annuaire des personnes",index).replace("visibility: \"public\"\n",metadata,1)+body
    for i,(p,src) in people.items():
        name=route(i)
        b=f"# {text(p['name'])}\n\n"+back
        if p.get("aliases"):b+="Autres graphies du nom : "+", ".join(text(x) for x in p["aliases"])+".\n\n"
        b+="## Informations et sources\n\n"
        for a in p["assertions"]:
            b+=f"- **{KINDS[a['kind']]} :** {value(a['value'])}. *{STATUS[a['status']]}.* Source : {cite(a,src)}.\n"
        b+="\n## Liens familiaux et parrainages\n\n"
        for r,rsrc in edges.values():
            if i not in (r["subject"],r["object"]):continue
            direct=i==r["subject"]; other=r["object"] if direct else r["subject"]
            extra={k:r[k] for k in ("date","year","original_date","place") if k in r}
            b+=f"- {REL[r['kind']][0 if direct else 1]} [{text(people[other][0]['name'])}]({route(other)}.md) — {STATUS[r['status']]}"+(f" ; {value(extra)}" if extra else "")+f". Source : {cite(r,rsrc)}.\n"
        b+="\n## Contribuer à la recherche\n\n"
        for m in MISSIONS.get(i,["Proposer une référence d’acte, une correction de nom, de date ou de relation, avec sa provenance."]):b+="- "+m+"\n"
        b+="\n[Transmettre une contribution](https://riseandfall.baronsmariani.org/contribuer.html) en indiquant le nom de la personne concernée et, si possible, la référence du document.\n"
        out[name+".md"]=fm(p["name"]+" — Looking for Gaffory",name).replace("visibility: \"public\"\n","visibility: \"public\"\n"+documentary_metadata(batches,i),1)+b
    return out
def main():
    parser=argparse.ArgumentParser();parser.add_argument("--check",action="store_true");args=parser.parse_args()
    output=generate(ROOT); dest=ROOT/OUT
    start="  # BEGIN generated documentary directory\n";end="  # END generated documentary directory\n"
    entries=start
    for filename in output:
        stem=filename[:-3]
        entries+=f"  - id: {stem}\n    route: /ressources/{stem}.html\n    source: {OUT.as_posix()}/{filename}\n"
        if stem=="gaffory-annuaire":entries+="    editorial_edit: true\n    editorial_generator: scripts/ops/render-documentary-directory.py\n"
    entries+=end
    p=ROOT/SELECTION;old=p.read_text()
    if start in old:
        left,tail=old.split(start,1);_,right=tail.split(end,1);new=left+entries+right
    else:new=old.replace("resources:\n","resources:\n"+entries,1)
    if args.check:
        if old!=new or not dest.is_dir() or {x.name for x in dest.iterdir()}!=set(output) or any((dest/k).read_text()!=v for k,v in output.items()):raise SystemExit("Directory projection stale")
    else:
        dest.mkdir(parents=True,exist_ok=True)
        if set(x.name for x in dest.iterdir())-set(output):raise SystemExit("Unexpected existing output; refusing removal")
        for k,v in output.items():
            if not (dest/k).exists() or (dest/k).read_text()!=v:(dest/k).write_text(v)
        p.write_text(new)
    print(f"{len(output)} directory pages verified")
if __name__=="__main__":main()
