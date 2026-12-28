#!/usr/bin/env python3
"""The working date belongs to the committed editorial selection, not deployment config."""
import importlib.util
from pathlib import Path
import subprocess
import tempfile

spec = importlib.util.spec_from_file_location('layer', Path(__file__).with_name('living-book-working-layer.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
with tempfile.TemporaryDirectory(prefix='lbf-selection-date-') as td:
    repo = Path(td)
    def git(*args):
        return subprocess.check_output(['git','-C',str(repo),*args],stderr=subprocess.DEVNULL).decode().strip()
    git('init','-b','main'); git('config','user.name','Selection fixture'); git('config','user.email','fixture@example.invalid')
    root=repo/'projects/fixture'; (root/'projections').mkdir(parents=True)
    manifest=root/'living-book.yml'; selection=root/'projections/working.yml'
    manifest.write_text('schema: living-book/v1\nbook: {id: fixture}\nprojection: {selection: projections/working.yml}\n')
    def commit(text):
        selection.write_text(text); git('add','-A'); git('commit','-m','selection fixture'); return git('rev-parse','HEAD')
    good='status: working\nfrozen: false\nupdated: '
    first=commit(good+'"2026-11-16"\n'); second=commit(good+'2026-12-09\n')
    date,inputs=m.selection_identity(repo,first,'fixture'); assert date=='2026-11-16'
    assert set(inputs)=={'projects/fixture/living-book.yml','projects/fixture/projections/working.yml'}
    assert m.selection_identity(repo,second,'fixture')[0]=='2026-12-09'
    for value in (good+'2026-02-31\n', good+'"2026-12-09"\nupdated: "2026-12-10"\n', 'status: frozen\nfrozen: true\nupdated: "2026-12-09"\n', 'status: working\nfrozen: false\n'):
        rev=commit(value)
        try: m.selection_identity(repo,rev,'fixture')
        except (ValueError,TypeError): pass
        else: raise AssertionError('Accepted malformed or frozen selection')
print('LIVING_BOOK_WORKING_SELECTION_TEST_PASS')

# Working aliases are one projection, not independent render targets.
reader={f'candidate.{ext}':ext.encode() for ext in ('html','pdf','epub')}
reader['editions/n0.pdf']=b'frozen'
converged=m.converge_reader_routes(reader)
assert all(converged['book.'+ext]==reader['candidate.'+ext] for ext in ('html','pdf','epub'))
assert converged['editions/n0.pdf']==b'frozen'
assert m.converge_reader_routes(converged)==converged
for bad in ({k:v for k,v in reader.items() if k!='candidate.pdf'}, {**reader,'book.pdf':b'different'}):
    try: m.converge_reader_routes(bad)
    except ValueError: pass
    else: raise AssertionError('Accepted incomplete or conflicting reader trio')
print('LIVING_BOOK_WORKING_ROUTE_CONVERGENCE_TEST_PASS')
