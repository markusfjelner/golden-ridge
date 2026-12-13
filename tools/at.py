import asyncio,sys,json
from playwright.async_api import async_playwright
T=json.loads(sys.argv[1])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await (await b.new_context(viewport={'width':852,'height':393})).new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/ride.html')
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    await pg.wait_for_timeout(2500);await pg.screenshot(path='out/a_menu.png')
    await pg.click('#startBtn');await pg.evaluate("window.__bot=1;window.__frz=1")
    for i,tg in enumerate(T):
      await pg.evaluate(f"(()=>{{let n=0;while(__P.s<{tg}&&n<90000){{__sim(1);n++;if(__st()==='crash')__setst('race');}}for(let k=0;k<40;k++){{__sim(1);if(k%4==3)__rf(1/30);}}}})()")
      await pg.evaluate("__RV()");await pg.wait_for_timeout(600);await pg.screenshot(path=f"out/a_{i}.png")
    print(errs[:3]);await b.close()
asyncio.run(main())
