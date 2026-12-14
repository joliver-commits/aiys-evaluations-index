import sys, os, json, urllib.parse
from playwright.sync_api import sync_playwright
HTML = 'file://' + os.path.abspath(sys.argv[1])
seen = {}
def oa(route):
    u = urllib.parse.unquote(route.request.url); seen['oa'] = u
    dois = u.split('filter=doi:')[1].split('|')
    res = [{'doi': 'https://doi.org/' + d, 'cited_by_count': 10 + i, 'display_name': 'x'} for i, d in enumerate(dois) if i % 3]  # drop every third
    route.fulfill(status=200, content_type='application/json', headers={'Access-Control-Allow-Origin': '*'}, body=json.dumps({'results': res}))
def s2(route):
    if route.request.method == 'OPTIONS':
        route.fulfill(status=204, headers={'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type', 'Access-Control-Allow-Methods': 'POST'}); return
    ids = json.loads(route.request.post_data)['ids']; seen['s2'] = ids
    route.fulfill(status=200, content_type='application/json', headers={'Access-Control-Allow-Origin': '*'}, body=json.dumps([{'citationCount': 3, 'title': 't'} for _ in ids]))
ok = True
with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--no-sandbox', '--disable-gpu', '--single-process'])
    ctx = b.new_context(viewport={'width': 1440, 'height': 1000}, accept_downloads=True); pg = ctx.new_page()
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('https://api.openalex.org/**', oa); pg.route('https://api.semanticscholar.org/**', s2)
    pg.goto(HTML + '#reach'); pg.wait_for_timeout(400)
    pg.click('[data-act="oa"]'); pg.wait_for_timeout(600)
    n1 = pg.evaluate("()=>R.filter(r=>citeVal(r)!=null).length"); msg = pg.inner_text('#view')
    print('OpenAlex request DOIs:', seen['oa'].count('|') + 1, '| counts filled:', n1, '|', [l for l in msg.split('\n') if 'OpenAlex returned' in l][:1])
    pg.click('[data-act="s2"]'); pg.wait_for_timeout(600)
    n2 = pg.evaluate("()=>R.filter(r=>citeVal(r)!=null).length")
    print('S2 asked for:', len(seen.get('s2', [])), '| counts after:', n2)
    withid = pg.evaluate("()=>R.filter(r=>r.pid).length"); print('rows with a paper ID:', withid); ok = ok and n1 > 0 and n2 == withid
    # manual press entry with real typing
    inp = pg.locator('input[data-press="16"]'); inp.click(); pg.keyboard.type('42', delay=30); pg.keyboard.press('Tab'); pg.wait_for_timeout(200)
    inp2 = pg.locator('input[data-cit="15"]'); inp2.click(); pg.keyboard.type('7', delay=30); pg.keyboard.press('Tab'); pg.wait_for_timeout(200)
    pg.reload(); pg.wait_for_timeout(500)
    p16 = pg.evaluate("()=>pressVal(BY['16'])"); c15 = pg.evaluate("()=>citeVal(BY['15'])"); charts = pg.evaluate("()=>document.querySelectorAll('#view .bar').length")
    print('after reload: press #16 =', p16, '| citations #15 =', c15, '| chart bars:', charts); ok = ok and p16 == 42 and c15 == 7 and charts > 0
    with pg.expect_download() as d: pg.click('[data-act="exp"]')
    path = d.value.path(); lines = open(path).read().splitlines()
    print('CSV rows:', len(lines) - 1, '| header:', lines[0]); print('  ', lines[1]); print('  ', [l for l in lines if l.startswith('16,')][0])
    order = [l.split(',')[0] for l in lines[1:]]; tracker = pg.evaluate("()=>R.map(r=>r.id)")
    ok = ok and len(lines) == len(tracker) + 1 and order == tracker
    print('CSV in tracker order:', order == tracker)
    # news link has a date window
    href = pg.get_attribute('tr:has(input[data-press="16"]) a[href*="tbm=nws"]', 'href'); print('news link:', href[:150]); ok = ok and 'cd_min' in href
    print('errors:', errs or 'none'); ok = ok and not errs
    b.close()
print('REACH', 'PASS' if ok else 'REVIEW')
