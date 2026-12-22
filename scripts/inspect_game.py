"""Offline diagnostics for trusted local exports. No network or engine control."""
import argparse, json, math, random, statistics
from pathlib import Path

def number(x, low=0):
    if type(x) not in (int,float) or not math.isfinite(x) or x < low:
        raise ValueError('Invalid measurement or negative parameter')
    return x

def scene(rows):
    if not isinstance(rows,list):
        raise ValueError('Expected a JSON array of scene nodes')
    result={}
    for item in rows:
        key=item['id']
        if not isinstance(key,str) or not key or key in result:
            raise ValueError('Missing or duplicate node ID')
        result[key]=item
    return result

def delta(old,new):
    a,b=scene(old),scene(new)
    return {'added':sorted(b.keys()-a.keys()),'removed':sorted(a.keys()-b.keys()),
        'changed':{k:sorted(f for f in a[k].keys()|b[k].keys() if f not in a[k] or f not in b[k] or a[k][f]!=b[k][f])
        for k in sorted(a.keys()&b.keys()) if a[k]!=b[k]}}

def frames(samples,budget):
    if not samples or not isinstance(samples,list):
        raise ValueError('Provide frame times in milliseconds')
    xs=sorted(number(t,0.000001) for t in samples)
    number(budget,0.000001)
    return {'frames':len(xs),'median_ms':statistics.median(xs),'p95_ms':xs[math.ceil(.95*len(xs))-1],
        'peak_ms':max(xs),'budget_ms':budget,'over_budget':sum(t>budget for t in xs)}

def economy(cfg):
    """Model costs paid before each action, bounded rewards and first affordability."""
    rng=random.Random(cfg.get('seed',0))
    rounds=cfg['rounds']
    trials=cfg['trials']
    if any(type(v)!=int or v<1 for v in (rounds,trials)) or rounds*trials>2000000:
        raise ValueError('Use positive whole counts and at most 2M steps per profile')
    target=number(cfg['target'],.000001)
    result={}
    for name,p in cfg['profiles'].items():
        start,cost,low,high=[number(p[k]) for k in ('start','cost','min','max')]
        if low>high or any(type(t)!=int for t in (low,high)):
            raise ValueError('Use ordered whole reward bounds')
        reached=[]; blocked=0; end=[]
        for trial in range(trials):
            rng.seed(str(cfg.get("seed",0))+"-"+str(trial))
            balance=start
            hit=0 if start>=target else None
            for i in range(1,rounds+1):
                if balance<cost:
                    blocked+=1
                    break
                balance+=rng.randint(low,high)-cost
                if hit is None and balance>=target:
                    hit=i
            if hit is not None:
                reached.append(hit)
            end.append(balance)
        result[name]={'trials':trials,'ever_affordable':len(reached),'blocked':blocked,
            'median_round_if_reached':statistics.median(reached) if reached else None,
            'median_final':statistics.median(end)}
    return result

def pixels(first,second,threshold,out):
    from PIL import Image,ImageChops
    if not 1<=threshold<=255:
        raise ValueError('Threshold must be 1..255')
    with Image.open(first) as x,Image.open(second) as y:
        if x.size!=y.size: raise ValueError('Match viewport sizes')
        d=ImageChops.difference(x.convert('RGBA'),y.convert('RGBA'))
        mask=Image.new('L',x.size)
        for band in d.split():
            mask=ImageChops.lighter(mask,band)
        mask=mask.point(lambda t:255 if t>=threshold else 0)
        if out:
            with open(out,'xb') as f: mask.save(f,'PNG')
        return {'changed_pixels':mask.histogram()[255],'total':x.width*x.height,'bounds':mask.getbbox()}

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='action',required=True)
    for key in ('scene','pixels','economy','frames'):
        p=sub.add_parser(key)
        p.add_argument('first')
        if key in ('scene','pixels'): p.add_argument('second')
        if key=='pixels':
            p.add_argument('--threshold',type=int,default=12)
            p.add_argument('--out')
        if key=='frames':p.add_argument('--budget',type=float,required=True)
    a=parser.parse_args()
    try:
        if a.action=='scene': r=delta(read(a.first),read(a.second))
        elif a.action=='frames': r=frames(read(a.first),a.budget)
        elif a.action=='pixels': r=pixels(a.first,a.second,a.threshold,a.out)
        else: r=economy(read(a.first))
        print(json.dumps(r,indent=2,allow_nan=False))
    except (OSError,KeyError,ValueError,TypeError,ImportError) as err:
        parser.error(str(err))
if __name__=='__main__':main()
