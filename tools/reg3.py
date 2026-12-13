import asyncio
from playwright.async_api import async_playwright
async def run(b,vp):
    ctx=await b.new_context(viewport=vp,device_scale_factor=1,has_touch=True,is_mobile=True)
    pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/ride.html')
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    await pg.tap('#startBtn');await pg.evaluate("window.__bot=1;window.__frz=1")
    r=await pg.evaluate("(()=>{let n=0,cr=0;while(__st()!=='finished'&&n<60000){__sim(1);n++;if(__st()==='crash'){cr++;window.__cs=(window.__cs||[]).concat(Math.round(__P.s));__setst('race');}if(n%600==0)__rf(1/60);}return [__st(),n/60,cr,JSON.stringify(window.__CR)]})()")
    await pg.wait_for_timeout(4000);await pg.screenshot(path=f"out/reg_{vp['width']}.png")
    print(vp,r,errs[:3],await pg.evaluate("(()=>{const k=Object.keys(localStorage).find(k=>k.includes(\".runs.\"));const v=JSON.parse(localStorage.getItem(k));const x=Array.isArray(v)?v[v.length-1]:v;return JSON.stringify([k,x.perf&&x.perf.work_ms_per_10s,x.perf&&x.perf.work_ms_by_quality]).slice(0,400)})()"))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    await run(b,{'width':734,'height':315});await run(b,{'width':390,'height':844});await b.close()
asyncio.run(main())
