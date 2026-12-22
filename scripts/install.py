"""Copy one complete local Playthesis install without overwriting an existing skill."""
from pathlib import Path
import argparse, shutil, tempfile

ROOT=Path(__file__).resolve().parents[1]
def install(dest):
    base=Path(dest).resolve()
    if base==ROOT or ROOT in base.parents:
        raise ValueError('Choose a skills directory outside the source tree')
    base.mkdir(parents=True,exist_ok=True)
    target=base/'playthesis'
    if target.exists() or target.is_symlink():
        raise FileExistsError('Move the previous playthesis folder aside first')
    with tempfile.TemporaryDirectory(dir=base) as stage:
        draft=Path(stage)/'playthesis'
        ignore=shutil.ignore_patterns('.git','.github','.godot','.playthesis','__pycache__','*.pyc','.env*','results.csv','capture','listening-test')
        shutil.copytree(ROOT,draft,ignore=ignore,symlinks=True)
        if any(f.is_symlink() for f in draft.rglob('*')):
            raise ValueError('Refusing a package with symbolic links')
        if list(draft.rglob('SKILL.md'))!=[draft/'SKILL.md']:
            raise ValueError('Expected one top-level skill')
        draft.rename(target)
    return target
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('directory',type=Path)
    print(install(p.parse_args().directory))
