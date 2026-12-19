"""Run from repository root with Python Playwright and system Chromium."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from shutil import which
from tempfile import gettempdir
from playwright.sync_api import sync_playwright

server = ThreadingHTTPServer(('127.0.0.1', 0), SimpleHTTPRequestHandler)
Thread(target=server.serve_forever, daemon=True).start()
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which('chromium'))
    p = browser.new_page()
    errors = []
    p.on('pageerror', lambda error: errors.append(str(error)))
    p.goto(f'http://127.0.0.1:{server.server_port}/')
    assert not p.locator('[data-website-id]').count()
    p.click('#modeAdvanced')
    for summary in p.locator('details.panel > summary').all():
        summary.click()
    for i in range(3):
        p.check(f'#pick{i}')
    assert p.locator('#results table').count()
    print(p.evaluate("""()=>{
    let checks=0;
    function eq(actual,expected){
      if(actual!==expected && !(Math.abs(actual-expected)<1e-6))
        throw Error(checks+' got '+actual+' expected '+expected);
      checks++;
    }
    function set(id,x){
      el(id).value=x;
      el(id).dispatchEvent(new Event('input',{bubbles:true}));
    }
    eq(validate(),'');
    eq(model(0).first.heat,32.92*59.31+903.54);
    set('heatPrice','45,25');
    set('districtChoice','Pascalkwartier (Rotterdam)');
    eq(v('heatPrice'),56.499982);
    set('year',2026);
    eq(v('fixed'),487.28);
    set('year',2027);
    el('districtChoice').selectedIndex=0;
    set('districtChoice',el('districtChoice').value);
    eq(v('heatPrice'),45.25);
    set('kind','Aardgas');
    eq(model(0).first.heat,1040*1.37+360);
    eq(v('gj'),1040*9.77*.9*.0036);
    set('eff',0);eq(!!validate(),true);
    set('kind','Elektrisch');
    eq(validate(),'');
    set('electric',5000);set('factor',2);
    eq(v('gj'),36);
    eq(model(0).first.heat,1050);
    set('extra',10);set('extraHeat',40);
    eq(model(1).first.heat,1092);
    set('extra',0);
    set('kind','Warmtenet');
    set('gj',25);
    set('home','Appartement');eq(v('gj'),25);
    el('estimateHeat').click();eq(v('gj'),27.94);
    set('home','Onbekend');set('energyLabel','A');
    el('estimateHeat').click();eq(v('gj'),25.44);
    set('energyLabel','Onbekend');el('estimateHeat').click();eq(v('gj'),32.92);
    set('0_kw',4);el('0_smart').click();eq(subsidy(0),1955);
    eq(subsidy(1),4425);
    set('0_subYear',2026);eq(subsidy(0),2125);
    set('0_sub',1234);eq(subsidy(0),1234);
    set('build',2020);eq(subsidy(0),0);set('build',2018);
    set('loan',60);set('term',5);set('loanYears',10);
    set('inflation',0);const dry=model(0);
    eq(dry.first.cool,0);
    set('coolMode',coolingModes[1]);
    eq(demandCooling(),400);eq(model(0).airco,2100);
    eq(model(1).first.savedMaintenance,143.76);
    eq(model(0).first.avoided,16.8);
    eq(model(0).loan,dry.loan);
    set('area',75);eq(demandCooling(),200);
    set('home','Appartement');eq(demandCooling(),180);
    set('energyLabel','A');eq(demandCooling(),171);
    set('home','Onbekend');set('energyLabel','Onbekend');set('area',150);
    set('coolDemand',2);eq(model(0).first.cool,.5);
    eq(el('coolNote').textContent.includes('kW?'),true);
    eq(euro(-.02),euro(0));
    set('coolDemand','');set('inflation',0);set('acLife',2);
    eq(model(0).acReplacements,4200);
    set('coolMode',coolingModes[2]);set('acLeft',1);
    eq(model(0).airco,0);eq(model(0).acReplacements,4200);
    set('acLeft',3);eq(!!validate(),true);
    set('acLeft',2);set('acLife',15);set('acReplace',0);set('acMaint',0);
    set('coolMode',coolingModes[3]);eq(model(0).first.savedMaintenance,0);
    set('coolDemand',1200);
    eq(model(0).first.avoided,0);
    eq(model(0).first.op-dry.first.op,63);
    set('coolMode',coolingModes[2]);
    eq(model(0).first.avoided,50.4);
    eq(model(0).first.op-dry.first.op,12.6);
    eq(model(1).first.cool,100);
    eq(model(1).first.coolingCost,21);
    eq(model(2).first.cool,240);
    set('1_seer',6);eq(model(1).first.cool,200);
    set('1_seer',0);eq(!!validate(),true);set('1_seer','');
    set('acSeer',0);eq(!!validate(),true);set('acSeer',5);
    set('power',.3);eq(model(0).first.avoided,72);
    set('pv',10000);set('feed',.05);
    eq(model(0).first.coolingCost,15);
    set('0_cool',0);set('0_coolValue',0);
    eq(model(0).first.cool,0);eq(model(0).first.avoided,0);
    set('0_cool','');set('0_coolValue','');
    eq(model(0).first.cool,300);
    set('pv',0);set('power',.21);set('coolDemand',0);
    eq(model(0).npv,dry.npv);
    set('coolMode',coolingModes[1]);set('acPrice',0);const before=model(0);set('0_airco',2400);
    eq(model(0).loan,before.loan);eq(model(0).npv-before.npv,2400);
    eq(model(0).fnpv-before.fnpv,2400);
    set('0_coolValue',100);set('0_cool',200);
    eq(model(0).first.op-before.first.op,-58);
    set('pv',100);set('battery',100);set('batteryEff',80);set('feed',.05);
    eq(model(0).first.electricity,(model(0).first.kwh-200)*.21+225*.05);
    set('shared',1);set('sharedN',4);set('sharedCost',8000);
    for(const kind of ['Warmtenet','Aardgas','Elektrisch']){
      set('eff',90);set('kind',kind);
      for(let i=0;i<3;i++)for(let sc of [-1,0,1]){
        const x=model(i,sc);
        eq(x.baseline-x.tco,x.cash.at(-1));
        eq(x.baseline-x.ftco,x.financed.at(-1));
        eq(Number.isFinite(x.fnpv),true);
      }
    }
    save();set('kind','Aardgas');set('0_airco',0);load();
    eq(el('kind').value,'Elektrisch');eq(val(0,'airco'),2400);
    eq(validate(),'');
    eq(mode(),1);eq(model(0).airco,2400);
    const key='warmtepomp-landelijk-v30',stored=localStorage.getItem(key);
    localStorage.setItem(key,JSON.stringify({coolMode:'Airco gebruiken',coolDemand:'2', '0_airco':'','0_cool':'','0_coolValue':''}));
    load();eq(mode(),2);eq(model(0).airco,0);eq(demandCooling(),2);
    eq(model(0).first.savedMaintenance,0);eq(coolingEuro(-.021).includes('0,02'),true);
    set('coolMode',coolingModes[1]);eq(model(0).airco,2100);
    set('coolMode',coolingModes[0]);eq(model(0).first.cool,0);
    localStorage.setItem(key,stored);load();
    return checks;
    }"""), 'reken- en functiecontroles')
    for w in [320,390,768,1440]:
        p.set_viewport_size(dict(width=w,height=850))
        p.evaluate('window.scrollTo(0,0)')
        p.screenshot(path=str(Path(gettempdir())/f'landelijk-{w}.png'))
        assert p.evaluate('document.documentElement.scrollWidth') == w
        p.locator('#coolMode').locator('xpath=ancestor::fieldset').screenshot(path=str(Path(gettempdir())/f'cool-{w}.png'))
        p.locator('#results').screenshot(path=str(Path(gettempdir())/f'result-{w}.png'))
    p.evaluate("document.querySelectorAll('details.panel').forEach(d=>d.open=false)")
    from subprocess import check_output
    pdf=p.pdf(format='A4')
    report=check_output(['pdftotext','-','-'],input=pdf).decode()
    assert 'Netto investering' in report and 'Elektrisch' in report
    assert not p.locator('details.panel[open]').count()
    # Intercept all requests, including the production URL and analytics.
    def mock(route):
        url=route.request.url
        if url.endswith('/'):
            route.fulfill(path='index.html')
        elif url.endswith('/isde.js'):
            route.fulfill(path='isde.js')
        elif url=='https://cloud.umami.is/script.js':
            route.fulfill(content_type='application/javascript',body='window.events=[];window.umami={track:(...a)=>events.push(a)}')
        else:
            route.abort()
    p.route('**/*',mock)
    p.goto('https://ahbouzidi-ai.github.io/warmtepomp-bespaarcalculator/')
    p.click('#modeAdvanced')
    p.locator('details.panel > summary').nth(1).click()
    p.check('#pick0')
    events=p.evaluate('events')
    assert ['landelijk_type_lucht_water'] in events
    assert all(len(e)==1 and e[0].startswith('landelijk_') for e in events)
    assert not errors,errors
    print(browser.version,events)
    browser.close()
server.shutdown()
