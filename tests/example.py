"""Generate a fictional demonstration report without saving visitor data."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from shutil import which
from playwright.sync_api import sync_playwright

server = ThreadingHTTPServer(('127.0.0.1', 0), SimpleHTTPRequestHandler)
Thread(target=server.serve_forever, daemon=True).start()
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    p = browser.new_page()
    p.goto(f'http://127.0.0.1:{server.server_port}/')
    p.select_option('#kind',label='Aardgas')
    p.click('#modeAdvanced')
    p.click('[data-step="0"]')
    p.select_option('#home',label='Tussenwoning')
    p.select_option('#energyLabel',label='C')
    for key, value in dict(area=120, people=2, build=1990, gas=1110, cvAux=250,
                           cvMaint=110, cvDue=3, cvCost=2200, term=20).items():
        p.fill('#'+key,str(value))
    p.select_option('#coolMode',label='Anders koop ik een airco')
    p.fill('#rooms','4')
    p.fill('#acPrice','5000')
    p.fill('#acReplace','5000')
    p.click('[data-step="1"]')
    for i in range(3):
        p.check(f'#pick{i}')
        p.select_option(f'[id="{i}_comfort"]',label='Ja, gelijkwaardig')
        p.select_option(f'[id="{i}_emitter"]',label='Nieuwe fancoils' if i==0 else 'Bestaande vloer')
        p.fill(f'[id="{i}_controls"]','500')
        p.fill(f'[id="{i}_module"]','0' if i==0 else '1000')
    p.select_option('[id="1_coolingType"]',label='Passief + actief')
    p.select_option('[id="1_emitter"]',label='Nieuwe fancoils')
    p.fill('[id="1_fan"]','50')
    p.fill('[id="0_fan"]','50')
    p.fill('[id="0_service"]','25')
    p.click('[data-step="2"]')
    assert p.locator('#decision').is_visible()
    p.locator('header small').evaluate("""e=>e.textContent+=' · FICTIEF REKENVOORBEELD'""")
    p.pdf(path='Voorbeeldrapport.pdf', format='A4', print_background=True)
    browser.close()
server.shutdown()
