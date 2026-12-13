import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await (await b.new_context(viewport={'width':734,'height':315})).new_page()
    await pg.goto('http://localhost:8765/ride.html')
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    await pg.click('#startBtn')
    r=await pg.evaluate("""(()=>{window.__bot=1;window.__frz=1;let n=0,wasA=false,st=0,v0=0;const out=[];let hmax=0;
      while(__st()!=='finished'&&n<200000){__sim(1);n++;if(__P.s>2660&&__P.s<2800){if(__P.air&&!wasA){st=__P.s;v0=__P.v;}if(!__P.air&&wasA)out.push([Math.round(st),Math.round(__P.s),Math.round(v0*3.6),+__P.airT.toFixed(2),+__P.h.toFixed(2)]);}
        if(__P.s>2940&&__P.s<3010)hmax=Math.max(hmax,Math.abs(__P.aLat||0));wasA=__P.air;}
      return JSON.stringify([out,hmax.toFixed(1),__st()])})()""")
    print(r);await b.close()
asyncio.run(main())
