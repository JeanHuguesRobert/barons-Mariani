"""Reproduction IRCOM 2025 et contrôles internes du dossier fiscal 02. Python 3 + xlrd==2.0.2."""
import collections, decimal, hashlib, io, json, re, sys, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
D = decimal.Decimal
EXPECTED = '3df14c80f69afb76a8c6d1f13cd2fb9e861ba9e162bc1e516c6fb2ed77338b00'
raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == EXPECTED, 'Unexpected source revision'
ns = {'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    data = z.read('ircom_2025_revenus_2024/ircom_communes_complet_revenus_2024.xlsx')
rows = collections.defaultdict(dict)
with zipfile.ZipFile(io.BytesIO(data)) as z:
    strings = [''.join(t.text or '' for t in s.findall('.//m:t', ns)) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    for _, row in ET.iterparse(z.open('xl/worksheets/sheet1.xml'), events=('end',)):
        if not row.tag.endswith('}row'): continue
        v = {}
        for cell in row:
            x = cell.find('m:v', ns); value = x.text if x is not None else ''
            v[re.sub(r'\d','',cell.get('r',''))] = strings[int(value)] if cell.get('t') == 's' and value else value
        if v.get('B') in ('2A0','2B0') and v.get('E') == 'Total':
            assert v['C'] not in rows[v['B']], 'Duplicate commune'
            rows[v['B']][v['C']] = (int(v['F']) if v['F'].isdigit() else None, D(v['H']) if v['H'] != 'n.c.' else None)
        row.clear()
assert {k:len(v) for k,v in rows.items()} == {'2A0':124,'2B0':236}
result = {}
for dep, values in sorted(rows.items()):
    result[dep] = {'communes':len(values),'foyers_fiscaux_publies':sum(x[0] for x in values.values() if x[0] is not None),'impot_net_publie_eur':int((sum(x[1] for x in values.values() if x[1] is not None)*1000).quantize(D('1'))),'foyers_nc':sum(x[0] is None for x in values.values()),'impot_nc':sum(x[1] is None for x in values.values())}
result['Corse'] = {k:sum(r[k] for r in result.values()) for k in result['2A0']}
print(json.dumps(result, indent=2))
# Regional and departmental official totals, not a reconstruction of suppressed cells.
import xlrd
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    for path, label_col, count_col, tax_col in [('regional/corse.xls',1,2,4),('departemental/2A0.xls',4,5,7),('departemental/2B0.xls',4,5,7)]:
        sheet = xlrd.open_workbook(file_contents=z.read('ircom_2025_revenus_2024/'+path)).sheet_by_index(0)
        total = sheet.row_values(15)
        assert total[label_col] == 'Total'
        print(path, int(total[count_col]), int((D(str(total[tax_col]))*1000).quantize(D('1'))))
posts = list(map(D, ['420','78.24','77.47','45','42','39.81','31.63','25','18','15','7.50','7.50','2']))
print('Somme des postes publies (M EUR):',sum(posts))
print('Par foyer fiscal (EUR):', D(809150000)/D(218019))
print('Denominateur implicite:',D(809150000)/D(4919))
print('Detail fiscalite fonciere (M EUR):',sum(map(D,['26.04','12.94','1.81','2.13','35'])))
print('Scenario DCT (M EUR, inflation alleguee non verifiee):',D(187)*D('.4184'))
