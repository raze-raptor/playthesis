"""Capture a local development page with Chromium. Only run trusted applications."""
import argparse, json, os
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

def capture(url,dest,steps):
    u=urlsplit(url)
    if u.scheme not in ('http','https') or u.hostname not in ('127.0.0.1','localhost','::1'):
        raise ValueError('Use a loopback development URL')
    dest.mkdir(exist_ok=False)
    with sync_playwright() as engine:
        browser=engine.chromium.launch(executable_path=os.environ.get("PLAYTHESIS_CHROMIUM"))
        page=browser.new_page(viewport={'width':1280,'height':720})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
        page.goto(url,wait_until='domcontentloaded')
        page.set_default_timeout(5000)
        page.screenshot(path=str(dest/'before.png'))
        for step in steps:
            target=page.locator(step['selector'])
            if 'click' in step and step['click'] is True:
                target.click()
            if 'text' in step:
                from playwright.sync_api import expect
                expect(target).to_have_text(step['text'])
        page.screenshot(path=str(dest/'after.png'))
        result=page.evaluate("""async () => ({
          nodes: window.playthesisScene ? window.playthesisTools.inventory(window.playthesisScene) : [],
          frames: window.playthesisTools ? await window.playthesisTools.frameTimes(60) : []
        })""")
        for name,values in dict(result,errors=errors).items():
            (dest/(name+'.json')).write_text(json.dumps(values),encoding='utf8')
        browser.close()
        if errors:
            raise RuntimeError('Browser errors recorded in errors.json')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('url')
    p.add_argument('dest',type=Path)
    p.add_argument('steps',type=Path)
    a=p.parse_args()
    capture(a.url,a.dest,json.loads(a.steps.read_text(encoding='utf8')))
