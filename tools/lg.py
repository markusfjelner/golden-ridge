# finish one bot run and print the short and full log sizes (and the short log)
import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await (await b.new_context(viewport={'width':734,'height':315})).new_page()
    await pg.goto('http://localhost:8765/ride.html')
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    await pg.click('#startBtn');await pg.evaluate("window.__bot=1;window.__frz=1")
    await pg.evaluate("(()=>{let n=0;while(__st()!=='finished'&&n<200000){__sim(1);n++;}})()")
    await pg.wait_for_timeout(500)
    print(await pg.evaluate("[logShort().length,logText().length]"))
    print((await pg.evaluate("logShort()"))[:1500])
    await b.close()
asyncio.run(main())
