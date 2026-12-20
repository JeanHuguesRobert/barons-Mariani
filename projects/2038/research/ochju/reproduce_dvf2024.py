"""Aggregate-only reproduction of the October 2026 DVF delivery, 2024 mutations."""
import collections, csv, gzip, hashlib, json, sys
from decimal import Decimal as D
from pathlib import Path
expected = {'2A':'93e9d80d1ffc0fcbd826ce7f5d8fee0768f09c754bdfa5a9c263684c76fcbb99','2B':'589683cce606ddc83a4a92e79ae321dc43e95e846afc576af9d0bbc95d5de2c3'}
all_ids = set()
for dep, sha in expected.items():
    p = Path(sys.argv[1]) / ('dvf2024-'+dep+'.csv.gz')
    assert hashlib.sha256(p.read_bytes()).hexdigest() == sha
    groups = collections.defaultdict(list)
    with gzip.open(p, 'rt', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            assert row['date_mutation'].startswith('2024-') and row['id_mutation']
            groups[row['id_mutation']].append((row['nature_mutation'], row['valeur_fonciere'], row['numero_disposition']))
    assert not all_ids.intersection(groups)
    all_ids.update(groups)
    stats = collections.defaultdict(lambda: {'count':0,'value_eur':D(0),'missing':0,'conflicting_values':0})
    for records in groups.values():
        kinds = {r[0] for r in records}; values = {D(r[1]) for r in records if r[1]}
        s = stats[next(iter(kinds)) if len(kinds)==1 else 'MIXED']; s['count'] += 1
        if len(values)==1: s['value_eur'] += next(iter(values))
        elif not values: s['missing'] += 1
        else: s['conflicting_values'] += 1
    print(json.dumps({'department':dep,'rows':sum(map(len,groups.values())),'mutations':len(groups),'multiple_dispositions':sum(len({r[2] for r in g})>1 for g in groups.values()),'by_nature':stats},default=str,ensure_ascii=False))
