import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    ctx=await b.new_context(viewport={'width':852,'height':393},device_scale_factor=1,has_touch=True,is_mobile=True)
    pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8765/ride.html')
    await pg.wait_for_function("document.getElementById('startBtn').disabled===false",timeout=180000)
    await pg.tap('#startBtn');await pg.evaluate("window.__bot=1;window.__frz=1;__RV()")
    cr=await pg.evaluate("__CR2().map(c=>Math.round(c.s))");print(cr)
    rs=await pg.evaluate("__FE.filter(f=>f.type==='rollers').map(f=>[Math.round(f.s0),Math.round(f.s1),f.P])");print(rs)
    for i,(s0,s1,P) in enumerate([r for r in rs if r[0] in (364,1469,2554)] or rs[:3]):
      tgt=s0-6; hold = False
      await pg.evaluate(f"(()=>{{let n=0;while(__P.s<{tgt}&&n<60000){{__sim(1);n++;if(__st()==='crash')__setst('race');}}}})()")
      if hold: await pg.evaluate("__acts().set(99,{x:700,y:300,t:0,air:false,c0:0})")
      await pg.evaluate("for(let k=0;k<30;k++){__sim(1);if(k%5==4)__rf(1/30);}")
      await pg.wait_for_timeout(200);await pg.screenshot(path=f'out/rl_{i}.png')
      if hold: await pg.evaluate("__acts().delete(99)")
    print(errs[:3]);await b.close()
asyncio.run(main())
