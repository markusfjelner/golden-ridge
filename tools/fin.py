import asyncio,sys
from playwright.async_api import async_playwright
W,H=(852,393) if len(sys.argv)<2 else (393,852)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await (await b.new_context(viewport={'width':W,'height':H})).new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/ride.html')
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    await pg.wait_for_timeout(3000);await pg.screenshot(path='out/f_menu.png')
    await pg.click('#startBtn');await pg.evaluate("window.__bot=1;window.__frz=1")
    await pg.evaluate("(()=>{let n=0;while(__st()!=='finished'&&n<200000){__sim(1);n++;if(__st()==='crash'){}}})()")
    await pg.evaluate("window.__frz=0")
    await pg.wait_for_timeout(4000);await pg.screenshot(path='out/f_res1.png')
    await pg.wait_for_timeout(5000);await pg.screenshot(path='out/f_res2.png')
    print(errs[:4]);await b.close()
asyncio.run(main())
