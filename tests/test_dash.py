import sys, os
from playwright.sync_api import sync_playwright
HTML = 'file://' + os.path.abspath(sys.argv[1])
GEO = """()=>{const bad=[],clip=[];document.querySelectorAll('#view svg').forEach((s,si)=>{const sb=s.getBoundingClientRect();
 const ts=[...s.querySelectorAll('text')].filter(t=>t.textContent.trim());
 ts.forEach(t=>{const r=t.getBoundingClientRect();if(r.left<sb.left-2||r.right>sb.right+2||r.top<sb.top-2||r.bottom>sb.bottom+2)clip.push(t.textContent)});
 for(let i=0;i<ts.length;i++)for(let j=i+1;j<ts.length;j++){const a=ts[i].getBoundingClientRect(),c=ts[j].getBoundingClientRect();
  if(!(a.right<=c.left||c.right<=a.left||a.bottom<=c.top||c.bottom<=a.top))bad.push(ts[i].textContent+' x '+ts[j].textContent)}});return{bad,clip}}"""
ok = True
with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--no-sandbox', '--disable-gpu', '--single-process'])
    pg = b.new_context(viewport={'width': int(sys.argv[2]) if len(sys.argv) > 2 else 1440, 'height': 1000}).new_page()
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto(HTML); pg.wait_for_timeout(400)
    views = pg.evaluate("()=>NAV.map(n=>n[0])")
    for v in views:
        pg.evaluate("v=>go(v)", v); pg.wait_for_timeout(120)
        txt = len(pg.inner_text('#view')); g = pg.evaluate(GEO); clickable = pg.evaluate("()=>document.querySelectorAll('#view [data-ids]').length")
        flag = txt < 400 or g['bad'] or g['clip']
        ok = ok and not flag
        print('%-12s chars=%5d clickables=%3d overlaps=%s clipped=%s' % (v, txt, clickable, g['bad'][:3] or '-', g['clip'][:3] or '-'))
    # drill-down
    pg.evaluate("()=>go('compare')"); pg.wait_for_timeout(100)
    pg.click('#view .bar[data-ids]'); pg.wait_for_timeout(250)
    opened = pg.evaluate("()=>document.getElementById('drawer').classList.contains('open')"); n = pg.evaluate("()=>document.querySelectorAll('#drawer .ec').length")
    pg.click('#drawer .ec'); pg.wait_for_timeout(200)
    det = 'AIYS-' in pg.inner_text('#drawer')
    print('drawer list opens:', opened, n, 'items | detail opens:', det); ok = ok and opened and n > 0 and det
    # filter
    pg.click('.chip[data-f="loc"][data-v="Outside the US"]'); pg.wait_for_timeout(150)
    st = pg.inner_text('#status'); print('filter status:', st.split('\n')[0]); total = pg.evaluate('()=>R.length'); ok = ok and ('of %d' % total) in st and ('Showing %d' % total) not in st
    for v in views:
        pg.evaluate("v=>go(v)", v); pg.wait_for_timeout(80)
    pg.click('[data-reset]'); pg.wait_for_timeout(100)
    # explorer search with real keystrokes
    pg.evaluate("()=>go('explorer')"); pg.wait_for_timeout(150)
    pg.click('#xs'); pg.keyboard.type('companion', delay=20); pg.wait_for_timeout(200)
    val = pg.eval_on_selector('#xs', 'e=>e.value'); rows = pg.evaluate("()=>document.querySelectorAll('table.ex tr[data-e]').length")
    focus = pg.evaluate("()=>document.activeElement.id")
    print('search typed:', repr(val), 'rows:', rows, 'focus:', focus); ok = ok and val == 'companion' and 0 < rows < pg.evaluate('()=>R.length') and focus == 'xs'
    pg.click('th[data-sort="items"]'); pg.wait_for_timeout(100)
    print('console errors:', errs or 'none'); ok = ok and not errs
    b.close()
print('DASH', 'PASS' if ok else 'REVIEW')
