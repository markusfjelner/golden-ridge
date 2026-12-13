import asyncio,json,sys
from playwright.async_api import async_playwright
V=json.loads(sys.argv[1])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await (await b.new_context(viewport={'width':852,'height':393})).new_page()
    await pg.goto('http://localhost:8765/ride.html')
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    await pg.add_style_tag(content="#menu{display:none!important}")
    for i,v in enumerate(V):
      await pg.evaluate(f"self.__MC={json.dumps(v)}");await pg.wait_for_timeout(2500)
      await pg.screenshot(path=f'out/mv_{i}.png')
    await b.close()
asyncio.run(main())
