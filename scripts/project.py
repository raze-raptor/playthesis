"""Optional local project memory. Run from a trusted workspace."""
import argparse, hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path

SECTIONS = dict(project='Platform, audience, owners and delivery target', vision='Player promise and non-goals',
    **{'art-direction':'Visual rules and approved examples', 'game-design':'Loop, player stories and current milestone'},
    decisions='Choice, rationale, alternatives and reversal condition', constraints='Performance, budget and safety limits',
    handoff='Build, last verified result, blockers and next action')
FOLDERS = ['research','user-stories','benchmarks','playtests']

def create(base):
    if not base.is_dir():
        raise ValueError('Choose an existing project directory')
    p = base/'.playthesis'
    if p.is_symlink():
        raise ValueError('Refusing linked memory directory')
    p.mkdir(exist_ok=True)
    for name in FOLDERS:
        if (p/name).is_symlink():
            raise ValueError('Refusing linked subdirectory')
        (p/name).mkdir(exist_ok=True)
    for name, hint in SECTIONS.items():
        try:
            with (p/(name+'.md')).open('x', encoding='utf8') as f:
                f.write('# '+name.replace('-',' ').title()+'\n\n<!-- '+hint+' -->\n')
        except FileExistsError:
            pass
    return p

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['init','note','brief','cache','lookup'])
    parser.add_argument('root',type=Path)
    parser.add_argument('--section',choices=SECTIONS,default='handoff')
    parser.add_argument('--text')
    parser.add_argument('--source')
    parser.add_argument('--days',type=int,default=7)
    parser.add_argument('--limit',type=int,default=1800)
    a=parser.parse_args()
    p=a.root/'.playthesis'
    if a.action=='init':
        print(create(a.root))
        return
    if not p.is_dir() or p.is_symlink() or any(f.is_symlink() for f in p.iterdir()):
        parser.error('Initialise a local memory directory without links first')
    now=datetime.now(timezone.utc)
    if a.action=='brief':
        parts=[]
        for name in dict.fromkeys(['handoff',a.section,'constraints','decisions']):
            f=p/(name+'.md')
            if f.is_file():
                parts.append(name+'\n'+f.read_text(encoding='utf8')[-max(1,a.limit//3):])
        print('\n'.join(parts)[:max(0,a.limit)])
        return
    if a.action in ['note','cache'] and not (a.text or '').strip():
        parser.error('Provide --text')
    if a.action=='note':
        with (p/(a.section+'.md')).open('a',encoding='utf8') as f:
            f.write(f'\n- {now.isoformat()} {a.text}\n')
        return
    if not a.source:
        parser.error('Provide --source as a public, non-secret source identifier')
    path=p/'research'/(hashlib.sha256(a.source.encode()).hexdigest()+'.jsonl')
    if path.is_symlink():
        parser.error('Linked cache file')
    if a.action=='cache':
        with path.open('a',encoding='utf8') as f:
            f.write(json.dumps(dict(source=a.source,time=now.isoformat(),summary=a.text))+'\n')
    else:
        if not path.exists():
            sys.exit('No cached record')
        data=json.loads(path.read_text(encoding='utf8').splitlines()[-1])
        if (now-datetime.fromisoformat(data['time'])).total_seconds()>=a.days*86400:
            sys.exit('Stale record. Recheck source.')
        print(json.dumps(data))
if __name__=='__main__':
    main()
