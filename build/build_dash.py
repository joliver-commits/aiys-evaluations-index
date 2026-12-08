#!/usr/bin/env python3
"""Merge tracker rows + both coding passes into one data object, then inline it into dash_template.html."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, HERE)
from coding import E, EVALUATORS
import coding2 as K
PID = json.load(open('paper_ids.json'))

ev = json.load(open('evals.json', encoding='utf-8'))
def clean(t): return re.sub(r'\s+', ' ', (t or '').strip())
rows = []
for e in ev:
    a, b = E[e['num']], K.C[e['num']]
    rows.append({
        'id': e['num'], 's': a['s'], 'name': clean(e['name']), 'who': EVALUATORS[a['ev']][0], 'authors': clean(e['who']),
        'fmt': a['fmt'], 'year': int(a['d'][:4]) if a['d'] else None, 'date': a['d'], 'age': a['age'],
        'agestated': clean(e['agestated']), 'judge': a['judge'], 'rel': a['rel'],
        'n': b['n'], 'fam': b['fam'], 'tgt': b['tgt'], 'out': b['out'], 'risk': b['risk'], 'items': b['items'], 'turns': b['turns'],
        'ind': b['ind'], 'fund': b['fund'], 'team': b['team'], 'res': b['res'], 'loc': b['loc'], 'sum': b['sum'],
        'systems': clean(e['systems']), 'sample': clean(e['n']), 'url': clean(e['url']), 'pid': PID.get(e['num'], [None])[:2] if e['num'] in PID else None,
    })
D = {'rows': rows, 'risks': {k: {'label': v[0], 'tier': v[1]} for k, v in K.RISKS.items()}, 'tierLabel': K.TIER_LABEL,
     'out': K.OUT, 'tgt': K.TGT, 'ind': K.IND, 'formats': ['Benchmark','Risk assessment','Audit','Red-teaming','Internal company eval','Panel review','Other'],
     'edges': K.EDGES, 'methods': K.METHODS, 'notes': K.CODING_NOTES}
tpl = open('dash_template.html', encoding='utf-8').read()
out = tpl.replace('/*__DATA__*/', 'var D=' + json.dumps(D, ensure_ascii=False) + ';')
open(os.path.join(HERE, '..', 'index.html'), 'w', encoding='utf-8').write(out)
print('wrote', len(out) // 1024, 'KB;', 'external:', re.findall(r'(?:src|href)=["\']https?://', out) or 'none')
