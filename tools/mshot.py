import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await (await b.new_context(viewport={'width':852,'height':393})).new_page()
    await pg.goto('http://localhost:8765/'+(sys.argv[1] if len(sys.argv)>1 else 'ride.html'))
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    await pg.wait_for_timeout(4000);await pg.screenshot(path='out/menu.png');await b.close()
asyncio.run(main())
