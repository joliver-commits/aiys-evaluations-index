#!/usr/bin/env python3
"""Merge tracker rows, the Dec 2026 additions, both coding passes and the rubric coding into one
data object, then inline it into dash_template.html."""
import csv, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, HERE)
from coding import E, EVALUATORS
import coding2 as K
PID = json.load(open('paper_ids.json'))

ev = json.load(open('evals.json', encoding='utf-8'))            # tracker snapshot (57 rows)
added = json.load(open('new_entries.json', encoding='utf-8'))   # Dec 2026 additions (18 rows)
def clean(t): return re.sub(r'\s+', ' ', (t or '').strip())

# ---- rubric coding (aiys_coding pipeline output) ----
idx = list(csv.DictReader(open('rubric/study_index.csv', encoding='utf-8')))
coded = {r['study_id']: r for r in csv.DictReader(open('rubric/aiys_coded.csv', encoding='utf-8'))}
metrics = json.load(open('rubric/metrics.json', encoding='utf-8'))
flags = {}
for r in csv.DictReader(open('rubric/flags.csv', encoding='utf-8')):
    flags.setdefault(r['origin'], []).append(r['flag'])
key2id = {a['key']: a['num'] for a in added}
def row_id(origin):
    return origin.split('#')[1] if origin.startswith('tracker #') else key2id[origin.split(':', 1)[1]]
RB, CIT, AIYS, FLAGS = {}, {}, {}, {}
for s in idx:
    rid, c = row_id(s['origin']), coded[s['study_id']]
    AIYS[rid] = int(s['study_id'].split('-')[1])
    FLAGS[rid] = flags.get(s['origin'], [])
    ac = c['academic_citations']
    RB[rid] = {
        'sys': c['system_type'].split(':')[0], 'sysx': c['system_type'], 'stage': c['testing_stage'],
        'target': c['evaluation_target'], 'safety': c['safety_defined'], 'ydef': c['youth_definition'].split(' - ')[0],
        'rel': c['evaluator_relationship'], 'inst': c['running_institution_type'], 'team': c['team_composition'],
        'geo': c['geographic_origin'], 'built': 'Yes' if c['built_on_by_others'].startswith('Yes') else 'Too recent' if c['built_on_by_others'].startswith('Too recent') else 'No',
        'peer': 'Peer-reviewed' if 'Peer-reviewed' in ac else 'Preprint' if 'Preprint' in ac else 'Grey literature',
        'age': c['bias_age_fidelity'], 'rig': c['bias_evaluator_rigor'], 'tra': c['bias_system_transparency'],
        'ind': c['bias_independence'], 'real': c['simulation_realism_score'], 'press': c['press_and_policy_coverage'],
    }
    m = metrics.get(s['paper_id'] or '-')
    if m:
        CIT[rid] = {'n': m['citations'], 'src': m['source'], 'date': m['date']}

rows = []
for e, src in [(x, 'tracker') for x in ev] + [(x, 'added') for x in added]:
    a, b = E[e['num']], K.C[e['num']]
    rows.append({
        'id': e['num'], 'aiys': AIYS[e['num']], 'src': src, 's': a['s'], 'name': clean(e['name']), 'who': EVALUATORS[a['ev']][0], 'authors': clean(e['who']),
        'fmt': a['fmt'], 'year': int(a['d'][:4]) if a['d'] else None, 'date': a['d'], 'age': a['age'],
        'agestated': clean(e['agestated']), 'judge': a['judge'], 'rel': a['rel'],
        'n': b['n'], 'fam': b['fam'], 'tgt': b['tgt'], 'out': b['out'], 'risk': b['risk'], 'items': b['items'], 'turns': b['turns'],
        'ind': b['ind'], 'fund': b['fund'], 'team': b['team'], 'res': b['res'], 'loc': b['loc'], 'sum': b['sum'],
        'systems': clean(e['systems']), 'sample': clean(e['n']), 'url': clean(e['url']), 'pid': PID[e['num']][:2] if e['num'] in PID else None,
        'rb': RB[e['num']], 'cit0': CIT.get(e['num']), 'flags': FLAGS.get(e['num'], []),
    })
rows.sort(key=lambda r: r['aiys'])
RBK = {
    'sys': ['Base model', 'Consumer app', 'Companion app', 'AI toy / hardware', 'Classifier / guardrail', 'Governance / age-assurance layer', 'Multiple / hybrid', 'N/A - no system under test'],
    'stage': ['Pre-release', 'Post-release', 'Pre/Post comparative', 'Unspecified'],
    'target': ['Model output safety', 'Relational / behavioral dynamics', 'Classifier / guardrail performance', 'Governance / teen-mode enforcement', 'Youth exposure / real-world prevalence & well-being'],
    'safety': ['Yes - Operationalized', 'Yes - Conceptual only', 'No - Implicit as absence of risk'],
    'ydef': ['Verified youth participants', 'Developmental stage', 'School grade or role', 'Self-declared age (test account or persona)', 'Legal / policy age threshold', 'Numeric age range only', 'Undefined'],
    'rel': ['Independent third-party', 'Multi-stakeholder / Consortium', 'Second-party / Commissioned', 'First-party / Internal'],
    'inst': ['University / Academic Lab', 'Nonprofit / Child-Safety Advocacy Org', 'Independent AI Eval Org', 'AI Lab / Industry', 'Government / Regulatory / UN Body', 'Consortium', 'Not stated'],
    'peer': ['Peer-reviewed', 'Preprint', 'Grey literature'],
    'bias': ['Low', 'Moderate', 'High', 'Unclear', 'N/A'],
    'real': ['3', '2', '1', 'Not stated', 'N/A'],
}
D = {'rows': rows, 'risks': {k: {'label': v[0], 'tier': v[1]} for k, v in K.RISKS.items()}, 'tierLabel': K.TIER_LABEL,
     'out': K.OUT, 'tgt': K.TGT, 'ind': K.IND, 'formats': ['Benchmark','Risk assessment','Audit','Red-teaming','Internal company eval','Panel review','Other'],
     'edges': K.EDGES, 'methods': K.METHODS, 'notes': K.CODING_NOTES, 'rbk': RBK, 'citDate': '2026-12-14'}
missing = [r['id'] for r in rows if not r['rb']]
assert not missing, missing
tpl = open('dash_template.html', encoding='utf-8').read()
out = tpl.replace('/*__DATA__*/', 'var D=' + json.dumps(D, ensure_ascii=False) + ';')
open(os.path.join(HERE, '..', 'index.html'), 'w', encoding='utf-8').write(out)
print('wrote', len(out) // 1024, 'KB;', len(rows), 'rows;', 'external:', re.findall(r'(?:src|href)=["\']https?://', out) or 'none')
