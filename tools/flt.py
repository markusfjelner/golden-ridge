import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await (await b.new_context(viewport={'width':734,'height':315})).new_page()
    await pg.goto('http://localhost:8765/ride.html')
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    await pg.click('#startBtn')
    for mode in ['coast','pump']:
      await pg.evaluate("__RV()")
      r=await pg.evaluate("""(mode)=>{window.__bot=1;window.__frz=1;let n=0;while(__P.s<330&&n<60000){__sim(1);n++;if(__st()==='crash')__setst('race');}
        const out=[];let air=0,wasA=false,st=0,v0=__P.v;
        while(__P.s<480&&n<90000){
          if(mode==='pump'){const cr=__CR2().find(c=>c.s>__P.s);if(cr&&cr.s-__P.s<Math.max(3,__P.v*.25)&&__P.ext<=0&&!__P.air)__LG(1);}
          __sim(1);n++;if(__P.air&&!wasA){st=__P.s;}if(!__P.air&&wasA)out.push([Math.round(st),+__P.airT.toFixed(2)]);wasA=__P.air;}
        return [mode,Math.round(v0*3.6),Math.round(__P.v*3.6),out,__st()]}""",mode)
      print(r)
      await pg.evaluate("document.getElementById('againBtn').click&&0")
      await pg.reload();await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000);await pg.click('#startBtn')
    await b.close()
asyncio.run(main())
