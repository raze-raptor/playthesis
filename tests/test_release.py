import csv,io,json,re,subprocess,sys,tempfile,unittest
from pathlib import Path
from scripts.inspect_game import delta,economy,frames,pixels
from scripts.funnel import analyse
from scripts.install import install
from bench.score import prepare,score

ROOT=Path(__file__).resolve().parents[1]
def run(*args,ok=True,root=ROOT):
    p=subprocess.run([sys.executable,*map(str,args)],cwd=root,text=True,capture_output=True)
    if (p.returncode==0)!=ok:
        raise AssertionError(p.stderr or p.stdout)
    return p.stdout
class Release(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.d=Path(d.name)
    def test_install(self):
        p=install(self.d)
        self.assertTrue((p/'SKILL.md').read_text(encoding='utf8').startswith('---\nname: playthesis\n'))
        self.assertIn('24.0%',run('scripts/funnel.py','examples/funnel.csv',root=p))
        self.assertEqual(len(list((p/'modules').glob('*/workflow.md'))),5)
        with self.assertRaises(FileExistsError):install(self.d)
    def test_links(self):
        for f in ROOT.rglob('*.md'):
            if '.playthesis' in f.parts: continue
            for s in re.findall(r'(?:\]\(|href="|src=")([^")]+)',f.read_text(encoding='utf8')):
                if s.startswith(('#','http:','https:')):continue
                self.assertTrue((f.parent/s.split('#')[0]).is_file(),str(f)+' '+s)
    def test_memory(self):
        tool='scripts/project.py'
        run(tool,'init',self.d)
        run(tool,'note',self.d,'--text','retain this')
        run(tool,'init',self.d)
        self.assertIn('retain this',run(tool,'brief',self.d))
        run(tool,'cache',self.d,'--source','fixture','--text','reviewed')
        self.assertIn('reviewed',run(tool,'lookup',self.d,'--source','fixture'))
        run(tool,'lookup',self.d,'--source','fixture','--days','0',ok=False)
    def test_funnel(self):
        for row in ['x,1,2','x,2,-1','x,2,1\nx,2,1']:
            with self.assertRaises(ValueError):analyse(io.StringIO('cohort,a,b\n'+row))
        self.assertIn('n/a',analyse(io.StringIO('cohort,a,b\nx,0,0')))
    def test_scene(self):
        self.assertEqual(delta([{'id':'a','x':1}],[{'id':'a','x':2}])['changed'],{'a':['x']})
        with self.assertRaises(ValueError):delta([{'id':'a'},{'id':'a'}],[])
    def test_frame_budget(self):
        self.assertEqual(frames([10,20,30],20)['over_budget'],1)
        with self.assertRaises(ValueError):frames([float('nan')],20)
    def test_economy(self):
        def sample(n):return economy(json.loads((ROOT/'examples'/n).read_text()))
        a,b=sample('economy.json'),sample('rebalanced.json')
        self.assertEqual(a['expert'],b['expert'])
        self.assertGreater(a['new']['blocked'],b['new']['blocked'])
        self.assertGreater(b['new']['ever_affordable'],a['new']['ever_affordable'])
    def test_audio(self):
        run('modules/cueprint/scripts/listen.py',self.d/'wav')
        self.assertEqual(len({x.read_bytes() for x in (self.d/'wav').glob('*.wav')}),6)
    def test_ledger(self):
        self.assertIn('2 distinct',run('modules/reelwise/scripts/check.py','modules/reelwise/examples/ledger.csv'))
    def test_images(self):
        try:from PIL import Image
        except ImportError:self.skipTest('Pillow is optional')
        a=self.d/'a.png'; b=self.d/'b.png'
        im=Image.new('L',(8,8));im.putpixel((1,2),255);im.save(a)
        im.putpixel((2,2),255);im.save(b)
        self.assertEqual(pixels(a,b,12,None)['changed_pixels'],1)
        self.assertIn('0.5000',run('modules/claylock/scripts/compare.py',a,b,self.d/'result.png'))
    def test_benchmark(self):
        p=self.d/'test.csv'
        prepare(p,1)
        with self.assertRaises(ValueError):score(p)
        with p.open() as stream:rows=list(csv.DictReader(stream))
        for r in rows:r.update(model='fixture',evidence='synthetic',checks='1110',tokens='1',seconds='2',defects='0',completed='1')
        with p.open('w',newline='') as stream:
            w=csv.DictWriter(stream,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
        self.assertEqual(score(p)['skill']['pass_pct'],75)
        self.assertEqual(score(p)['pairs'],9)
