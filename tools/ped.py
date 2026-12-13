import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await (await b.new_context(viewport={'width':734,'height':315})).new_page()
    await pg.goto('http://localhost:8765/ride.html')
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    await pg.click('#startBtn')
    for hold in [0,1]:
      await pg.evaluate("__RV()")
      r=await pg.evaluate("""(hold)=>{window.__bot=0;window.__frz=1;let n=0;while(__st()!=='race'&&n<20000){__sim(1);n++;}
        __P.s=2506;__P.d=0;__P.h=0;__P.v=12;__P.fat=0;if(hold)__acts().set(99,{x:700,y:300,t:0,air:false,c0:0});const out=[];
        for(let k=0;k<12*60;k++){__sim(1);if(k%120==119)out.push([Math.round(__P.v*3.6),Math.round(__P.fat*100),Math.round(__P.s)]);}
        __acts().delete(99);return out}""",hold)
      print('hold' if hold else 'coast',r)
    await b.close()
asyncio.run(main())
