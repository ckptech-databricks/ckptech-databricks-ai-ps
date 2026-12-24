import csv, sys
from decimal import Decimal as D
with open(sys.argv[1], newline='') as f:
    for r in csv.DictReader(f):
        annual=sum(D(r[k]) for k in ('year1_compute','year1_separate_infra','year1_storage_network','year1_operations_support','year1_ai_other'))
        growth=D(r['annual_growth']); migration=D(r['migration_dualrun']); units=D(r['year1_successful_workloads'])
        if units<=0 or growth<=-1 or annual<0 or migration<0: raise ValueError('Invalid inputs')
        years=[annual*(1+growth)**i+(migration if i==0 else 0) for i in range(3)]
        total=sum(years); completed=sum(units*(1+growth)**i for i in range(3))
        print(r['platform'],r['scenario'],r['currency'],'years',*[f'{v:.2f}' for v in years],'TCO',f'{total:.2f}','cost/success',f'{total/completed:.2f}')
