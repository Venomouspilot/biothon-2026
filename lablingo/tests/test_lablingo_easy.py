import sys
from playwright.sync_api import sync_playwright
html, shots = sys.argv[1], sys.argv[2]
errors = []
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto("file://" + html); pg.wait_for_timeout(700)
    print("Eval:", pg.evaluate("() => LabLingo.EV.stats"))
    print("Report hidden at start:", pg.evaluate("document.getElementById('workWrap').hidden"))
    print("Step on:", pg.inner_text("#bigsteps li.on"))
    pg.screenshot(path=f"{shots}/E1_start.png", full_page=True)
    # upload a real txt file
    pg.set_input_files("#pasteFile", "/tmp/myreport.txt"); pg.wait_for_timeout(900)
    print("After txt upload summary:", pg.inner_text(".summary").replace("\n", " "))
    print("Step on:", pg.inner_text("#bigsteps li.on"), "| title:", pg.inner_text(".shead h3"))
    pg.screenshot(path=f"{shots}/E2_uploaded.png", full_page=True)
    # pdf -> friendly error
    pg.set_input_files("#pasteFile", "/tmp/report.pdf"); pg.wait_for_timeout(300)
    print("PDF error:", pg.inner_text("#pasteErr"))
    # type/paste flow
    pg.click("#showPaste"); pg.click("#pasteExample"); pg.click("#pasteGo"); pg.wait_for_timeout(500)
    print("Paste summary:", pg.inner_text(".summary").replace("\n", " "))
    pg.click("#showPaste"); pg.fill("#pasteText", ""); pg.click("#pasteGo"); print("Empty error:", pg.inner_text("#pasteErr"))
    # example
    pg.click("[data-id='lipid']"); pg.wait_for_timeout(600)
    pg.click(".trow[data-i='2']"); pg.wait_for_timeout(400)
    print("Explain head:", pg.inner_text("#explain .ehead").replace("\n", " | "))
    pg.screenshot(path=f"{shots}/E3_example.png")
    pg.click("#again"); pg.wait_for_timeout(600); print("After again step:", pg.inner_text("#bigsteps li.on"))
    pg.click("#bigText"); pg.wait_for_timeout(200); print("Big text:", pg.evaluate("document.body.classList.contains('big')"), pg.inner_text("#bigText"))
    pg.click("#bigText")
    pg.click("#t-ask"); pg.fill("#askIn", "Do I have diabetes?"); pg.click("#askForm button"); pg.wait_for_timeout(300)
    print("Ask refuse:", pg.inner_text("#answer")[:60].replace("\n", " "))
    pg.set_viewport_size({"width": 390, "height": 844}); pg.click("#t-report"); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(400)
    print("Mobile scrollWidth:", pg.evaluate("document.documentElement.scrollWidth"))
    pg.screenshot(path=f"{shots}/E4_mobile.png")
    b.close()
print("Console errors:", errors or "none")
