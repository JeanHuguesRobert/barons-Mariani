#!/usr/bin/env python3
"""Check participation projections against actual institutional manifests."""
import importlib.util
import json
from pathlib import Path
import tempfile
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('participation',Path(__file__).with_name('render-living-book-participation.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
config=ROOT/'projects/capable/site/participation.json'
subprocess.run([sys.executable,str(Path(__file__).with_name('render-living-book-participation.py')),str(config),'--check'],check=True)
cfg,manifest,home,project=m.load(config)
pages=m.render(config)
mentions=pages[config.parent/'mentions.html']
contribution=pages[config.parent/'contribuer.html']
assert manifest['institution']['research_unit']=='Institut Mariani'
assert 'véhicule électoral assurant' not in mentions
assert 'candidature présidentielle personnelle reste juridiquement' in mentions
assert 'contact@lepp.fr' not in contribution and 'href="mailto:' not in contribution
assert 'id="meet"' in contribution and 'id="cooperation"' in contribution
for group in cfg['groups']:
    for option in group['options']:
        assert 'value="'+option['value']+'"' in contribution
assert 'id="reference"' in contribution and 'id="confidence"' in contribution
assert 'fetch(' not in m.FORM_SCRIPT and 'sendBeacon' not in m.FORM_SCRIPT
with tempfile.TemporaryDirectory(prefix='living-book-participation-orta-') as td:
    project=Path(td)/'orta';site=project/'site';site.mkdir(parents=True)
    shutil.copyfile(ROOT/'projects/orta/living-book.yml',project/'living-book.yml')
    p=site/'participation.json'
    data={'schema':'living-book.participation/v1','source_repository':cfg['source_repository'],
          'source_path':'projects/orta','source_manifest':'living-book.yml'}
    p.write_text(json.dumps(data))
    (site/'homepage.json').write_text(json.dumps({'name':"L'Orta",'canonical_base':'https://orta.acorsica.org',
       'navigation':[{'label':'Accueil','href':'index.html'},{'label':'Mentions','href':'mentions.html'},{'label':'Contribuer','href':'contribuer.html'}]}))
    result=m.render(p)
    assert set(result)=={site/'mentions.html',site/'contribuer.html'}
    for text in result.values():
        assert 'Capable' not in text and 'contact@' not in text and 'D1–D10' not in text
    assert 'Guide conversationnel' not in result[site/'mentions.html']
    assert 'Institut Mariani' in result[site/'mentions.html']
    assert '<option value="GENERAL">' in result[site/'contribuer.html']
    # Mismatched source identity cannot silently reuse another book's data.
    data['source_path']='projects/capable';p.write_text(json.dumps(data))
    try: m.render(p)
    except ValueError: pass
    else: raise AssertionError('Mismatched book identity accepted')
print('LIVING_BOOK_PARTICIPATION_TEST_PASS (Capable + Orta manifests)')
