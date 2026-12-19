"""Public Milieu Centraal gas, auxiliary kWh, pump kWh and rounded savings.
See VALIDATIE.md. Pump kWh is an input for this cost-only comparison.
"""
from math import isclose

CASES = [
    (1020,260,3560,1060), (770,220,2970,840),
    (1230,290,4070,1250), (950,250,3410,1000),
    (1390,390,4440,1410), (1070,270,3680,1110),
    (1930,400,5670,1900), (1460,330,4540,1480),
]


def check_benchmarks(page):
    def run(fields):
        return page.evaluate("""fields=>{
          for(const [id,x] of Object.entries(fields)) el(id).value=x;
          render();
          if(validate()) throw Error(validate());
          return model(0)
        }""",fields)

    page.reload()
    page.click('[data-step="1"]')
    page.check('#pick0')
    differences=[]
    for gas,aux,kwh,published in CASES:
        # Set both COPs equal to reproduce the published annual electricity demand.
        cop=gas*9.77*.9/kwh
        x=run(dict(kind='Aardgas',gas=gas,cvAux=aux,
                   **{'0_cop':cop,'0_water':cop,'0_aux':0,'0_maint':0}))
        annual=x['first']['heat']-x['first']['op']
        expected=gas*1.37+360+(aux-kwh)*.21
        assert isclose(annual,expected,abs_tol=1e-7)
        differences.append(round(annual-published,2))
    print('Afwijking t.o.v. afgeronde bronbedragen',differences)
    assert max(map(abs,differences))<10

    # Independent reference schedule. Boiler due now or later, five years
    # financed over ten years. Remaining principal is settled in year five.
    for rate in [0,.04]:
        for due in [0,1,3,5,8]:
            x=run(dict(term=5,loan=60,loanYears=10,discount=3,rate=100*rate,
                       inflation=0,cvDue=due,cvMaint=100,cvCost=2000,cvLife=3,
                       **{'0_install':12000,'0_other':0,'0_sub':2000}))
            assert x['net']==10000
            start=2000 if due==0 else 0
            cash=start-10000
            financed=start-4000
            npv=cash
            fnpv=financed
            monthly=(1+rate)**(1/12)-1
            pay=6000/sum((1+monthly)**-m for m in range(1,121))
            for year in range(1,6):
                boiler=2000 if year<5 and year>=due and (year-due)%3==0 else 0
                flow=expected+100+boiler
                debt=pay*12
                if year==5:
                    debt+=sum(pay/(1+monthly)**m for m in range(1,61))
                cash+=flow
                financed+=flow-debt
                npv+=flow/1.03**year
                fnpv+=(flow-debt)/1.03**year
                assert isclose(cash,x['cash'][year],abs_tol=1e-6)
                assert isclose(financed,x['financed'][year],abs_tol=1e-6)
            assert isclose(npv,x['npv'],abs_tol=1e-6)
            assert isclose(fnpv,x['fnpv'],abs_tol=1e-6)
    print('10 onafhankelijke kasstroomschema’s geslaagd')
    page.reload()
