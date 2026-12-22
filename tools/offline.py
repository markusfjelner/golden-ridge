"""Offline check on the real site files: load once online, cut the network, load again from the store; an update still arrives when back online."""
import asyncio,os,shutil,subprocess,sys,tempfile,time
from playwright.async_api import async_playwright
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
async def main():
  d=tempfile.mkdtemp();site=os.path.join(d,'golden-ridge');shutil.copytree(root,site,ignore=shutil.ignore_patterns('.git','tools'))
  srv=lambda:subprocess.Popen([sys.executable,'-m','http.server','8770'],cwd=d,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  s=srv();time.sleep(1);U='http://localhost:8770/golden-ridge/';R="!document.getElementById('startBtn').disabled"
  async with async_playwright() as pw:
    b=await pw.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=await b.new_context(viewport={'width':400,'height':300});p=await c.new_page();out=[]
    p.on('request',lambda r:out.append(r.url) if 'localhost' not in r.url and r.url.startswith('http') else None)
    await p.goto(U);await p.evaluate("navigator.serviceWorker.ready.then(()=>1)");await p.wait_for_function(R,timeout=240000)
    print('outside requests:',out);s.kill();s.wait()
    for u in (U,U+'?v=x'):
      await p.goto(u);await p.wait_for_function(R,timeout=240000);print('server dead, game ready:',u)
    await p.click('#startBtn');await p.wait_for_function("document.body.classList.contains('playing')");print('solo ride starts offline')
    f=os.path.join(site,'index.html');t=open(f).read().replace('<title>','<title>NEW ');open(f,'w').write(t);s=srv();time.sleep(1)
    await p.goto(U);print('after update, back online:',await p.title());await b.close();s.kill()
asyncio.run(main())
