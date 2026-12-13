import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await (await b.new_context(viewport={'width':852,'height':393})).new_page()
    await pg.goto('http://localhost:8765/ride.html')
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    print(await pg.evaluate("""(()=>{const o=[];__scene.traverse(m=>{if(m.geometry&&m.geometry.parameters&&m.geometry.parameters.width===1.7)o.push([m.position.x|0,m.position.y|0,m.position.z|0,m.visible]);});
      const t=[];for(const s of [1412,2092]){t.push([s,__G(s,0)|0]);}return JSON.stringify([o.length,o.slice(0,6),t])})()"""))
    await b.close()
asyncio.run(main())
