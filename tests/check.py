"""Run from repository root with Python Playwright and system Chromium."""
import os
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from shutil import which
from tempfile import gettempdir
from playwright.sync_api import sync_playwright

server = ThreadingHTTPServer(('127.0.0.1', 0), SimpleHTTPRequestHandler)
Thread(target=server.serve_forever, daemon=True).start()
with sync_playwright() as pw:
    engine=os.getenv('ENGINE','chromium')
    browser=getattr(pw,engine).launch(executable_path=which('chromium') if engine=='chromium' else None)
    p = browser.new_page()
    errors = []
    p.on('pageerror', lambda error: errors.append(str(error)))
    p.goto(f'http://127.0.0.1:{server.server_port}/')
    assert not p.locator('[data-website-id]').count()
    from benchmarks import check_benchmarks
    reference = browser.new_page()
    reference.goto(p.url)
    check_benchmarks(reference)
    reference.close()
    p.click('[data-step="0"]')
    p.fill('#area','120')
    assert p.input_value('#gj')=='27.94'
    p.select_option('#home',label='Appartement')
    assert p.input_value('#gj')=='23.95'
    p.select_option('#energyLabel',label='D')
    assert p.input_value('#gj')=='26.34'
    for label in 'DEFG':
        p.select_option('#energyLabel',label=label)
        assert p.locator('#insulationAdvice').is_visible()
        assert p.inner_text('#adviceLabel')==label
    for w in [320,1440]:
        p.set_viewport_size(dict(width=w,height=850))
        assert p.evaluate('document.documentElement.scrollWidth') == w
        p.locator('#heatPreview').locator('..').screenshot(path=f'/tmp/advice-{engine}-{w}.png')
    p.fill('#gj','25')
    old_preview=p.inner_text('#heatPreview')
    p.select_option('#energyLabel',label='C')
    assert p.locator('#insulationAdvice').is_hidden()
    assert p.input_value('#gj')=='25' and old_preview!=p.inner_text('#heatPreview')
    p.click('#estimateHeat')
    assert p.input_value('#gj')=='23.95'
    for kind,field in [('Aardgas','gas'),('Elektrisch','electric')]:
        p.select_option('#kind',label=kind)
        previous=p.input_value('#'+field)
        p.select_option('#energyLabel',label='A' if field=='gas' else 'B')
        assert p.input_value('#'+field)!=previous
        p.fill('#'+field,'900')
        p.select_option('#energyLabel',label='Onbekend')
        assert p.input_value('#'+field)=='900' and p.locator('#insulationAdvice').is_hidden()
    p.select_option('#kind',label='Warmtenet')
    p.fill('#extra','40')
    assert p.locator('#extraYear').is_hidden() and p.locator('#expandLater').is_visible()
    p.set_viewport_size(dict(width=320,height=850))
    p.locator('#extra').locator('xpath=ancestor::fieldset').screenshot(path=f'/tmp/simple9-{engine}.png')
    p.click('#expandLater')
    assert p.input_value('#extraYear')=='2' and p.input_value('#extra')=='40'
    assert p.get_attribute('#modeAdvanced','aria-pressed')=='true'
    p.set_viewport_size(dict(width=1280,height=800))
    p.reload()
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
    set('1_coolingType',combinedOption);
    eq(el('1_passiveShare').disabled,false);eq(el('1_seer').disabled,true);
    eq(model(1).first.passive,80);eq(model(1).first.active,60);
    eq(model(1).first.cool,140);eq(model(1).first.coolingCost,29.4);
    set('1_fan',10);eq(model(1).first.coolingCost,31.5);set('1_fan','');
    set('1_passiveShare',0);eq(model(1).first.cool,300);
    set('1_passiveShare',100);eq(model(1).first.cool,100);
    set('1_passiveShare',101);eq(!!validate(),true);
    set('1_passiveShare',-1);eq(!!validate(),true);
    set('1_passiveShare',50);set('1_activeEfficiency',0);eq(!!validate(),true);
    set('1_activeEfficiency',5);set('1_passiveEfficiency',10);
    eq(model(1).first.cool,180);set('1_cool',90);
    eq(model(1).first.passive,30);eq(model(1).first.active,60);
    set('1_cool',0);eq(model(1).first.cool,0);set('1_cool','');
    set('coolMode',coolingModes[0]);eq(model(1).first.cool,0);
    set('coolMode',coolingModes[2]);set('1_coolingType','Passief');
    eq(el('1_passiveShare').disabled,true);eq(model(1).first.cool,100);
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
    set('kind','Aardgas');set('eff',90);set('dhw',8);set('energyLabel','Onbekend');
    set('people',2);set('home','Tussenwoning');set('area',115);set('build',1980);
    el('estimateHeat').click();eq(v('gas'),1110);
    set('build',2000);eq(v('gas'),900);
    set('gas',789);set('area',155);eq(v('gas'),789);
    set('home','Vrijstaand');set('build',1970);eq(profileGas(),1850);
    set('people',1);set('home','Appartement');set('area',60);eq(profileGas(),690);
    set('build',2010);eq(profileGas(),550);
    set('coolDemand','');set('home','Onbekend');set('area',150);
    origins.acPrice='start';origins.acReplace='start';set('rooms',2);
    eq(v('acPrice'),4080);eq(demandCooling(),900);
    set('acPrice',3333);set('rooms',3);eq(v('acPrice'),3333);
    set('1_seer','');set('1_coolingType','Actief');eq(val(1,'seer'),4);
    set('1_coolingType','Passief');eq(val(1,'seer'),12);
    set('0_sub',1000000);eq(model(0).net,0);eq(model(0).sub,model(0).gross);
    eq(!!el('decision'),true);eq(!!el('coverage'),true);
    set('shared',2);eq(!!validate(),true);
    localStorage.setItem(key,stored);load();eq(validate(),'');
    const old=JSON.parse(stored);
    set('coolMode',coolingModes[0]);
    const noCooling=model(0);
    set('coolMode',coolingModes[1]);set('rooms',4);set('coolDemand',1200);
    const base=model(0);
    for(const i of [0,1,2]){
      set(i+'_emitter','Nieuwe fancoils');set(i+'_units',3);
      eq(delivery(i).cost,4625);eq(delivery(i).fan,45);eq(delivery(i).service,75);
      eq(delivery(i).renew,3000);eq(val(i,'module'),0);
      set(i+'_units',2);eq(delivery(i).cost,3250);eq(delivery(i).fan,30);
      set(i+'_emitter','Bestaande fancoils');
      eq(delivery(i).cost,0);eq(delivery(i).fan,30);eq(delivery(i).service,50);
      eq(delivery(i).renew,0);set(i+'_units','');eq(delivery(i).fan,60);
      set(i+'_emitter','Bestaande vloer');eq(delivery(i).fan,0);eq(delivery(i).service,0);
    }
    set('0_emitter','Nieuwe fancoils');
    set('0_controls',0);set('0_fan',0);set('0_service',0);
    eq(delivery(0).cost,5500);eq(delivery(0).fan,0);eq(delivery(0).service,0);
    save();set('0_fan','');load();eq(delivery(0).fan,0);
    const previousOrigins=JSON.parse(localStorage.getItem('warmtepomp-landelijk-origins'));
    previousOrigins['0_fan']='start';
    localStorage.setItem('warmtepomp-landelijk-origins',JSON.stringify(previousOrigins));
    load();eq(delivery(0).fan,60);eq(delivery(0).service,0);eq(delivery(0).cost,5500);
    set('0_fan',0);set('0_controls',500);
    set('1_emitter','Bestaande vloer');set('1_controls',500);set('1_module',1000);
    const air=model(0),ground=model(1);
    eq(air.extraCooling,6000);eq(ground.extraCooling,1500);
    eq(air.extraCooling-ground.extraCooling,4500);
    eq(air.gross-base.gross,6000);eq(air.loan-base.loan,3600);
    eq(air.npv-base.npv,-6000);eq(air.sub,base.sub);
    eq(el('results').textContent.includes('-4.500'),true);
    set('0_fan',50);set('0_service',25);set('0_interval',2);
    const active=model(0);
    eq(active.first.kwh-air.first.kwh,50);
    eq(active.first.coolingAnnual-air.first.coolingAnnual,-35.5);
    eq(active.deliveryReplacements,8000);
    eq(active.coolingTotal,active.cash.at(-1)-noCooling.cash.at(-1));
    eq(active.coolingTotal,noCooling.tco-active.tco);
    eq(active.baseline-active.ftco,active.financed.at(-1));
    set('0_interval',5);eq(model(0).deliveryReplacements,0);
    set('0_units',2);eq(model(0).extraCooling,3250);
    set('rooms',3);eq(model(0).extraCooling,3250);
    set('0_units','');eq(model(0).extraCooling,4625);
    set('0_units',.5);eq(!!validate(),true);
    set('0_emitter','Bestaande fancoils');eq(!!validate(),true);set('0_units','');eq(validate(),'');eq(model(0).extraCooling,500);
    set('0_renew',0);set('0_comfort','Nee, onvoldoende');
    eq(model(0).airco,0);eq(model(0).first.avoided,0);
    eq(model(0).first.savedMaintenance,0);eq(model(0).acReplacements,0);
    eq(el('decision').textContent.includes('Vergelijk eerst'),true);
    set('2_module',999);eq(model(2).extraCooling,999);
    set('2_fan',-1);eq(!!validate(),true);
    set('coolMode',coolingModes[0]);eq(validate(),'');eq(model(2).extraCooling,0);
    eq(model(0).coolingTotal,0);
    set('2_fan',0);set('coolMode',coolingModes[1]);save();set('2_module',0);load();
    eq(model(2).extraCooling,999);
    for(const k in old)if(k.endsWith('_module'))delete old[k];
    localStorage.setItem(key,JSON.stringify(old));load();eq(model(2).extraCooling,0);
    localStorage.setItem(key,stored);load();set('0_emitter','Nieuwe fancoils');
    set('shared',0);set('1_priceKw',6);
    for(const [level,price] of [['Laag',19871],['Midden',24090],['Hoog',28309]]){
      set('1_priceLevel',level);
      eq(model(1).install+model(1).source,price);
      eq(model(1).gross,price);
    }
    set('1_priceLevel','Midden');set('1_priceKw',4);eq(model(1).gross,20630);
    set('1_priceKw',8);eq(model(1).gross,27551);
    set('1_priceKw',0);eq(!!validate(),true);
    set('1_priceKw','');eq(v('1_priceKw'),estimatedKw(false));
    set('1_install',12000);set('1_source',7500);eq(model(1).gross,19500);
    set('1_priceLevel','Hoog');eq(model(1).gross,19500);
    set('groupDiscount',10);eq(model(1).gross,19500);
    set('participants',4);eq(model(1).gross,18300);
    set('shared',1);set('sharedCost',24000);set('sharedN','');
    eq(model(1).source,6000);eq(model(1).install,10800);
    eq(model(1).gross,16800);set('participants',6);eq(model(1).gross,14800);
    set('sharedN',3);eq(model(1).gross,18800);
    set('sharedN',1);eq(!!validate(),true);set('sharedN',3);
    set('shared',0);eq(model(1).source,7500);
    set('1_source',0);eq(model(1).gross,10800);
    set('1_install','');set('1_source','');set('1_priceKw',6);save();
    set('1_priceLevel','Midden');load();eq(el('1_priceLevel').value,'Hoog');
    eq(v('1_priceKw'),6);eq(val(1,'source'),28309-14203);
    const legacy=JSON.parse(stored);delete legacy['1_priceLevel'];delete legacy['1_priceKw'];
    Object.assign(legacy,{'1_install':'13000','1_source':'17000',shared:0});
    localStorage.setItem(key,JSON.stringify(legacy));load();eq(model(1).gross,30000);
    localStorage.setItem(key,stored);load();set('0_emitter','Nieuwe fancoils');set('shared',0);
    set('1_priceLevel','Midden');set('1_priceKw','');set('1_install','');set('1_source','');
    set('kind','Warmtenet');set('disconnect',0);set('gj',30);set('dhw',8);set('extraHeat',35);
    set('extra',40);set('extraYear',1);set('1_expCost','');
    eq(estimatedKw(false),4);eq(futurePower(),5);eq(model(1).gross,22360);
    set('extraYear',4);eq(model(1).gross,20630);eq(expansionCost(1),1730);
    const deferred=model(1);set('1_expCost',0);
    eq(model(1).cash[3],deferred.cash[3]);
    eq(model(1).cash[4]-deferred.cash[4],1730*(1+v('inflation')/100)**3);
    set('1_expCost','');set('sourcePlan','Nu al voorbereiden');
    eq(model(1).gross,22360);eq(expansionCost(1),0);
    set('prepareCost',1200);set('1_expCost',450);
    eq(model(1).gross,21830);eq(expansionCost(1),450);
    set('prepareCost',0);eq(model(1).gross,20630);
    set('extra',0);eq(expansionCost(1),0);eq(preparationCost(1),0);
    set('extra',40);set('prepareCost','');set('1_expCost','');
    set('pumpDrive','Modulerend');set('pumpMax',4);set('pumpMin',5);eq(!!validate(),true);
    set('pumpMin',1.5);eq(el('groundPlan').textContent.includes('overschrijdt'),true);
    set('boreMeters',15);eq(!!validate(),true);set('boreRate',80);set('pumpChange',500);
    eq(model(1).gross,21830);eq(expansionCost(1),500);
    set('sourcePlan','Later aanpassen');eq(expansionCost(1),1700);
    set('1_expCost',650);eq(expansionCost(1),650);set('1_expCost','');
    set('sourcePlan','Nu al voorbereiden');set('pumpMax',6);
    setMode(true);eq(v('extraYear'),1);eq(model(1).gross,22360);
    eq(el('groundPrices').textContent.includes('22.360'),true);
    el('expandLater').click();eq(v('extraYear'),4);eq(model(1).gross,21830);
    save();setMode(true);load();eq(basicMode(),false);eq(v('extraYear'),4);
    set('pumpChange',-5);eq(!!validate(),true);set('pumpChange',500);
    eq(validate(),'');
    eq(airPrice(8),12910);eq(val(0,'install'),10136);eq(expansionCost(0),694);
    eq(panels(4),10);eq(panels(5),13);eq(panelCost(6),19000);
    eq(val(2,'source'),12667);eq(expansionCost(2),3800);
    const airStart=model(0).gross,pvtStart=model(2).gross;
    setMode(true);eq(model(0).gross-airStart,694);eq(model(2).gross-pvtStart,3800);
    eq(el('2_roof').offsetWidth,0);
    setMode(false);
    set('0_pumpDrive','Modulerend');set('0_pumpMax',6);set('0_pumpMin',1.5);
    eq(expansionCost(0),0);set('0_pumpMin',7);eq(!!validate(),true);
    set('0_pumpMin',1.5);set('0_pumpMax',4);
    eq(el('capacity0').textContent.includes('te laag'),true);
    set('0_change',3300);eq(expansionCost(0),3300);
    set('0_expCost',0);eq(expansionCost(0),0);set('0_expCost','');
    set('2_roof',23);eq(el('capacity2').textContent.includes('Onvoldoende'),true);
    set('2_roof',23.4);eq(el('capacity2').textContent.includes('Onvoldoende'),false);
    set('2_density',0);eq(!!validate(),true);set('2_density',2);
    set('2_panelPrice',1100);eq(expansionCost(2),2200);
    set('2_change',300);eq(expansionCost(2),2500);
    set('2_expCost',1000);eq(expansionCost(2),1000);set('2_expCost','');
    set('2_pumpDrive','Modulerend');set('2_pumpMax',6);set('2_pumpMin',5);
    eq(el('capacity2').textContent.includes('pendelen'),true);
    set('2_pumpMin',1);set('2_source',9000);eq(model(2).source,9000);
    save();set('2_density',3);load();eq(expansionCost(2),2500);eq(validate(),'');
    set('1_coolingType',combinedOption);set('1_emitter','Nieuwe fancoils');
    set('1_passiveShare',70);set('1_passiveEfficiency',12);set('1_activeEfficiency',4);
    save();set('1_coolingType','Actief');load();eq(combined(1),true);
    eq(v('1_passiveShare'),70);eq(validate(),'');
    set('1_units',3);set('1_controls','');set('1_service','');set('1_fan','');set('1_module','');
    eq(model(1).extraCooling,4625);eq(model(1).first.fan,45);eq(model(1).first.service,75);
    set('1_module',750);eq(model(1).extraCooling,5375);set('1_module','');
    return checks;
    }"""), 'reken- en functiecontroles')
    for w in [320,390,768,1440]:
        p.set_viewport_size(dict(width=w,height=850))
        p.evaluate('window.scrollTo(0,0)')
        p.screenshot(path=str(Path(gettempdir())/f'landelijk-{w}.png'))
        assert p.evaluate('document.documentElement.scrollWidth') == w
        p.locator('#coolMode').locator('xpath=ancestor::fieldset').screenshot(path=str(Path(gettempdir())/f'cool-{w}.png'))
        for i in [0,2]:
            p.locator(f'#capacity{i}').locator('xpath=ancestor::fieldset').screenshot(path=f'/tmp/capacity-{engine}-{i}-{w}.png')
        p.locator('#groundBudget').screenshot(path=str(Path(gettempdir())/f'ground-{engine}-{w}.png'))
        p.locator('#delivery1').screenshot(path=f'/tmp/mix-{engine}-{w}.png')
        p.locator('#delivery0').screenshot(path=str(Path(gettempdir())/f'delivery-{engine}-{w}.png'))
        p.locator('#results').screenshot(path=str(Path(gettempdir())/f'result-{w}.png'))
    p.evaluate("document.querySelectorAll('details.panel').forEach(d=>d.open=false)")
    if engine=='chromium':
        from subprocess import check_output
        pdf=p.pdf(format='A4')
        Path('/tmp/beta-report.pdf').write_bytes(pdf)
        report=check_output(['pdftotext','-','-'],input=pdf).decode()
        assert 'passieve basiskoeling' in report and 'actieve piekkoeling' in report
        assert 'Netto investering' in report and 'Warmtenet' in report and 'Waarvan ruimere bron bij start' in report and 'Nieuwe fancoils' in report and 'Prijsscenario' in report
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
