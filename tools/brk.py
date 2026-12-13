import asyncio,sys
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=await (await b.new_context(viewport={'width':852,'height':393})).new_page()
    await pg.goto('http://localhost:8765/ride.html')
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    await pg.click('#startBtn')
    for s0,bt in [(2560,.6),(2560,.25),(2085,.6)]:
      await pg.evaluate("__RV()")
      r=await pg.evaluate("""([s0,bt])=>{window.__bot=1;window.__frz=1;let n=0;while(__st()!=='race'&&n<20000){__sim(1);n++;}
        __P.s=s0;__P.d=0;__P.h=0;__P.v=35;__P.air=false;const o=[];let t=0;
        for(let k=0;k<240;k++){self.__FB=(t<bt)?1:null;__sim(1);t+=1/60;if(k%6==0)o.push([Math.round(__P.s),Math.round(__P.v*3.6),__P.air?1:0,+(__P.brakeA||0).toFixed(1),+(__P.slide||0).toFixed(2),__st()[0]]);}
        self.__FB=null;return o.slice(0,22).map(x=>x.join(',')).join(' | ')}""",[s0,bt])
      print(s0,bt,r)
    await b.close()
asyncio.run(main())
