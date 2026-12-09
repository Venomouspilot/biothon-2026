import sys
from playwright.sync_api import sync_playwright

html, shots = sys.argv[1], sys.argv[2]
errors = []
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1366, "height": 900})
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto("file://" + html)
    pg.wait_for_timeout(600)

    ev = pg.evaluate("() => LabLingo.EV.stats")
    print("Eval stats:", ev)
    fails = pg.evaluate("() => LabLingo.EV.qres.filter(x => !x.pass).map(x => [x.q, x.expect, x.got])")
    print("Question fails:", fails)
    rfails = pg.evaluate("() => LabLingo.EV.rrows.filter(r => !r.parsed || !r.hit1).map(r => [r.sample, r.name, r.term, r.parsed, r.hit1])")
    print("Report fails:", rfails)
    statuses = pg.evaluate("() => LabLingo.KB.samples.map(s => [s.id, LabLingo.parseReport(s.text).map(r => (r.term||'?') + ':' + r.status).join(' ')])")
    for s in statuses:
        print("  ", s)
    pg.screenshot(path=f"{shots}/L1_report.png", full_page=True)

    # click a normal row and a high row in lipid sample
    pg.click("[data-id='lipid']"); pg.wait_for_timeout(300)
    pg.click(".trow[data-i='2']"); pg.wait_for_timeout(300)
    print("HDL explain:", pg.inner_text("#explain")[:500].replace("\n", " | "))
    pg.screenshot(path=f"{shots}/L2_lipid.png", full_page=True)
    pg.click("[data-id='cmp']"); pg.wait_for_timeout(300)
    pg.click(".gbtn[data-g='reference_range']"); pg.wait_for_timeout(300)
    print("Glossary:", pg.inner_text("#explain")[:200].replace("\n", " | "))

    # paste
    pg.click("[data-id='paste']"); pg.click("#pasteExample"); pg.click("#pasteGo"); pg.wait_for_timeout(400)
    print("Paste summary:", pg.inner_text(".summary"))
    pg.screenshot(path=f"{shots}/L3_paste.png", full_page=True)
    pg.click("[data-id='paste']"); pg.fill("#pasteText", "hello world"); pg.click("#pasteGo"); pg.wait_for_timeout(200)
    print("Paste error:", pg.inner_text("#pasteErr"))

    # ask
    pg.click("#t-ask"); pg.wait_for_timeout(200)
    for q in ["What does eGFR mean?", "Do I have diabetes?", "What is troponin?", "What does a high white blood cell count mean?"]:
        pg.fill("#askIn", q); pg.click("#askForm button"); pg.wait_for_timeout(250)
        print("ASK", q, "->", pg.inner_text("#answer")[:220].replace("\n", " | "))
        if q.startswith("What does eGFR"):
            pg.screenshot(path=f"{shots}/L4_ask.png", full_page=True)
        if q.startswith("Do I"):
            pg.screenshot(path=f"{shots}/L5_refuse.png", full_page=True)
    pg.fill("#askIn", ""); pg.click("#askForm button"); print("Empty ask:", pg.inner_text("#askErr"))

    pg.click("#t-how"); pg.wait_for_timeout(300)
    pg.screenshot(path=f"{shots}/L6_how.png", full_page=True)
    pg.click("#t-report"); pg.set_viewport_size({"width": 390, "height": 844}); pg.click("[data-id='cbc']"); pg.wait_for_timeout(400)
    print("Mobile scrollWidth:", pg.evaluate("document.documentElement.scrollWidth"))
    pg.evaluate("window.scrollTo(0, 0)")
    pg.screenshot(path=f"{shots}/L7_mobile.png", full_page=False)
    b.close()
print("Console errors:", errors or "none")
