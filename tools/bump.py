"""Two linked phones, staged moments: side bump, lean-in, rear contact, slipstream gain, both-join-at-once. Prints what each phone did; pictures in out/."""
import asyncio
from playwright.async_api import async_playwright
from duel import phone,until,ERR
SET="([s,d,v,h])=>{Object.assign(__P,{s,d,v,h,inv:0,air:false,wr:0,y:__G(s,d),vy:0,settle:3});__MP().bumpT=0;__MP().feltT=0;__MP().dr=0;}"
GET="(()=>[+__P.s.toFixed(1),+__P.d.toFixed(2),+(__P.v*3.6).toFixed(1),+__P.h.toFixed(3),+__MP().dr.toFixed(2),__st()])()"
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-features=WebRtcHideLocalIpsWithMdns','--disable-background-timer-throttling','--disable-renderer-backgrounding'])
    A=await phone(b,'A',{'width':844,'height':390});B=await phone(b,'B',{'width':844,'height':390});PP=(A,B)
    for p in PP: await until(p,"!document.getElementById('startBtn').disabled",240000);await p.evaluate("window.__noR=1");await p.tap('#duelBtn')
    for p in PP: await until(p,"__MP().code")
    ca,cb=[await p.evaluate("__MP().code") for p in PP]
    async def ty(p,c):
        for d in c: await p.locator('#dPad button',has_text=d).first.tap()
    await ty(A,cb[:3]);await ty(B,ca[:3]);await asyncio.gather(ty(A,cb[3]),ty(B,ca[3]))   # both at once
    for p in PP: await until(p,"__st()==='countdown'&&__MP().live",20000)
    print('both joined at once: ok, hosts',[await p.evaluate("__MP().host") for p in PP])
    await asyncio.sleep(2.8)
    for p in PP: await p.evaluate("window.__noR=0")
    await asyncio.sleep(1);await A.screenshot(path='out/b_gate.png')
    for p in PP: await p.evaluate("window.__noR=1")
    for p in PP: await until(p,"__st()==='race'&&__MP().ride",20000)
    await asyncio.sleep(1.8)
    async def stage(name,a,bb,t,shot=None):
        await asyncio.gather(A.evaluate(SET,a),B.evaluate(SET,bb))
        for k in range(t):
            await asyncio.sleep(.2);r=await asyncio.gather(*[p.evaluate(GET) for p in PP]);print(name,k,*r)
        if shot:
            await asyncio.gather(A.evaluate(SET,a),B.evaluate(SET,bb));await asyncio.sleep(.15)
            for p in PP: await p.evaluate("window.__noR=0;window.__frz=1;for(let i=0;i<4;i++)__rf(.5)")
            for p,n in((A,'A'),(B,'B')): await p.screenshot(path=f'out/b_{shot}{n}.png');await p.evaluate("window.__noR=1;window.__frz=0")
            await asyncio.sleep(.5)
    S=1880   # straight in Birch / open
    await stage('A leans into B',[30,-.9,18,.10],[30,.5,18,0],3,'side')
    await stage('A rams from behind',[30,0,24,0],[34,0,18,0],3)
    for v in (15,25,33): await stage(f'draft {v*3.6:.0f}',[245,0,v,0],[252,0,v,0],4,'draft' if v==25 else None)
    for p in PP: print(await p.evaluate("JSON.stringify(__MP().last&&__MP().hist.length)"))
    print('errors',ERR);await b.close()
asyncio.run(main())
