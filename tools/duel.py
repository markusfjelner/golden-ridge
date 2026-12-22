"""Two simulated phones race each other: join by code, synced start, bots ride the whole track, rematch, drop-out.
Needs tools/serve.sh running and a local PeerJS server: npx -p peer peerjs --port 9000 --host 0.0.0.0"""
import asyncio,sys,json
from playwright.async_api import async_playwright
PEER="window.__PEER={host:'127.0.0.1',port:9000,path:'/',config:{iceServers:[]}};"
ERR=[]
async def phone(b,name,vp):
    c=await b.new_context(viewport=vp,device_scale_factor=1,has_touch=True,is_mobile=True);await c.add_init_script(PEER);p=await c.new_page()
    p.on('pageerror',lambda e:ERR.append(name+': '+str(e)))
    await p.goto('http://localhost:8765/ride.html');return p
async def until(p,js,t=60000): await p.wait_for_function(js,timeout=t)
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-features=WebRtcHideLocalIpsWithMdns','--disable-background-timer-throttling','--disable-renderer-backgrounding'])
    A=await phone(b,'A',{'width':844,'height':390});B=await phone(b,'B',{'width':390,'height':844})
    for p in (A,B): await until(p,"!document.getElementById('startBtn').disabled",240000);await p.evaluate("window.__noR=1")
    await A.screenshot(path='out/duel_menu.png')
    for p in (A,B): await p.tap('#duelBtn')
    for p in (A,B): await until(p,"__MP().code")
    code=await A.evaluate("__MP().code");await A.screenshot(path='out/duel_lobbyA.png')
    for d in code[:2]: await B.locator('#dPad button',has_text=d).first.tap()
    await B.screenshot(path='out/duel_lobbyB.png')
    for d in code[2:]: await B.locator('#dPad button',has_text=d).first.tap()
    for p in (A,B): await until(p,"__st()==='countdown'&&__MP().live",20000)
    a,bb=await asyncio.gather(*[p.evaluate("__MP().goAt+performance.timeOrigin") for p in (A,B)]);print('GO differs by ms',round(a-bb,2),'rtt',await B.evaluate("__MP().rtt"))
    await A.evaluate("window.__bot=1;window.__gasbot=1");await B.evaluate("window.__bot=1")
    await until(A,"__st()==='race'")
    for i in range(14):
        await asyncio.sleep(5);r=await asyncio.gather(*[p.evaluate("(()=>{const m=__MP(),r=m.ride||{};return [__st(),Math.round(__P.s),+__P.d.toFixed(1),Math.round(__P.v*3.6),'sees',Math.round(r.s),+(r.d||0).toFixed(1),'dr',+m.dr.toFixed(2),document.getElementById('delta').textContent]})()") for p in (A,B)]);print(*r,sep='  |  ')
        if i==1:
            for p,n in((A,'A'),(B,'B')): await p.evaluate("window.__noR=0");
            await asyncio.sleep(2)
            for p,n in((A,'A'),(B,'B')): await p.screenshot(path=f'out/duel_race{n}.png');await p.evaluate("window.__noR=1")
    for p in (A,B): await until(p,"!document.getElementById('results').classList.contains('hidden')",240000)
    await asyncio.sleep(1)
    for p,n in((A,'A'),(B,'B')):
        print(n,await p.evaluate("[document.getElementById('rPB').textContent,document.getElementById('rDelta').textContent,document.getElementById('rTime').textContent,JSON.stringify(JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k=>k.includes('.runs.')))).pop().duel),Object.keys(localStorage).filter(k=>k.includes('ghost'))]"))
        await p.evaluate("window.__noR=0");await asyncio.sleep(3);await p.screenshot(path=f'out/duel_res{n}.png');await p.evaluate("window.__noR=1")
    await A.tap('#againBtn');await asyncio.sleep(.5);print('B button:',await B.evaluate("document.getElementById('againBtn').textContent"));await B.tap('#againBtn')
    for p in (A,B): await until(p,"__st()==='race'",20000)
    print('rematch runs');await asyncio.sleep(3);await B.close();await until(A,"!__MP().conn",20000);await asyncio.sleep(2)
    print('A after drop-out:',await A.evaluate("[__st(),Math.round(__P.s),__MP().live]"))
    print('errors',ERR);await b.close()
if __name__=="__main__": asyncio.run(main())
