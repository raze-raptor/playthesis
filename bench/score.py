"""Prepare paired runs or score a completely reviewed benchmark CSV."""
import argparse,csv,json,math,statistics
from pathlib import Path
CASES=json.loads(Path(__file__).with_name('cases.json').read_text(encoding='utf8'))
REGRESSIONS=json.loads(Path(__file__).with_name('regressions.json').read_text(encoding='utf8'))
FIELDS=['id','run','arm','model','evidence','checks','tokens','seconds','defects','completed']
def prepare(path,n,cases=CASES):
    if n<1: raise ValueError('Need at least one repetition')
    with path.open('x',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS)
        w.writeheader()
        for c in cases:
            for i in range(1,n+1):
                for arm in ('baseline','skill'):
                    w.writerow(dict(id=c['id'],run=i,arm=arm))
def score(path,cases=CASES):
    arms=['baseline','skill']
    ids={c['id'] for c in cases}
    runs=set()
    data={}
    with path.open(encoding='utf-8-sig',newline='') as f:
        for r in csv.DictReader(f):
            k=(r['id'],int(r['run']),r['arm'])
            if k[0] not in ids or k[1]<1 or k[2] not in arms or k in data:
                raise ValueError('Unknown or duplicate case, repetition or arm')
            if not r['model'].strip() or not r['evidence'].strip():
                raise ValueError('Supply model and evidence reference')
            bits=r['checks'].strip()
            if len(bits)!=4 or set(bits)-set('01') or r['completed'] not in ('0','1'):
                raise ValueError('Use four binary checks and a binary completion flag')
            nums=[bits.count('1')*25,int(r['tokens']),float(r['seconds']),int(r['defects']),int(r['completed'])]
            if any(not math.isfinite(x) or x<0 for x in nums):raise ValueError('Invalid measurement')
            data[k]=(r['model'],nums)
            runs.add(k[1])
    if not runs or runs!=set(range(1,len(runs)+1)) or len(data)!=len(runs)*2*len(ids):
        raise ValueError('Missing pairs or cases')
    if len({m for m,v in data.values()})!=1:raise ValueError('Use one model configuration per file')
    result={'pairs':len(data)//2,'model':next(iter(data.values()))[0]}
    for arm in arms:
        values=[v for k,(m,v) in data.items() if k[2]==arm]
        result[arm]=dict(zip(['pass_pct','tokens','seconds','defects','completion_fraction'],
                         [round(statistics.mean(col),4) for col in zip(*values)]))
    result['change_in_percentage_points_by_case']={c:statistics.mean(
        data[c,i,'skill'][1][0]-data[c,i,'baseline'][1][0] for i in runs) for c in sorted(ids)}
    base=result['baseline']['tokens']
    result['token_overhead_pct']=round(100*(result['skill']['tokens']/base-1),3) if base else None
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['prepare','score'])
    p.add_argument('path',type=Path)
    p.add_argument('--runs',type=int,default=3)
    p.add_argument('--suite',choices=['original','regression'],default='original')
    a=p.parse_args()
    cases=REGRESSIONS if a.suite=='regression' else CASES
    try:
        if a.action=='prepare':prepare(a.path,a.runs,cases)
        else:print(json.dumps(score(a.path,cases),indent=2))
    except (ValueError,KeyError,OSError,AttributeError,TypeError) as e:p.error(str(e))
