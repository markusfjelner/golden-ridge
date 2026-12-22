"""Four simulated phones: create a lobby, join by code, rename, start, bots ride the whole track, race again, drop-outs.
Needs tools/serve.sh running and a local PeerJS server: npx -p peer peerjs --port 9000 --host 0.0.0.0"""
import asyncio,json
from playwright.async_api import async_playwright
PEER="window.__PEER={host:'127.0.0.1',port:9000,path:'/',config:{iceServers:[]}};"
ARGS=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-features=WebRtcHideLocalIpsWithMdns','--disable-background-timer-throttling','--disable-renderer-backgrounding']
ERR=[]
async def phone(b,name,vp):
    c=await b.new_context(viewport=vp,device_scale_factor=1,has_touch=True,is_mobile=True);await c.add_init_script(PEER);p=await c.new_page()
    p.on('pageerror',lambda e:ERR.append(name+': '+str(e)))
    await p.goto('http://localhost:8765/ride.html');await until(p,"!document.getElementById('startBtn').disabled",240000);await p.evaluate("window.__noR=1");return p
async def until(p,js,t=60000): await p.wait_for_function(js,timeout=t)
async def typ(p,code):
    for d in code: await p.locator('#dPad button',has_text=d).first.tap()
async def lobby(host,guests):
    await host.tap('#makeBtn');await until(host,"__MP().code");code=await host.evaluate("__MP().code")
    for g in guests: await g.tap('#joinBtn');await until(g,"__MP().ready");await typ(g,code);await until(g,"__MP().slot>0&&__MP().view==='lobby'",20000)
    n=len(guests)+1;await until(host,f"__MP().ros.filter(p=>p.ok).length==={n}",20000);return code
async def shot(p,f,wait=2.5):
    await p.evaluate("window.__noR=0");await asyncio.sleep(wait);await p.screenshot(path='out/'+f+'.png');await p.evaluate("window.__noR=1")
TXT="[...document.querySelectorAll('#rStand div')].map(d=>d.innerText.replace(/\\n/g,' ')).join(' | ')"
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(args=ARGS);L={'width':844,'height':390}
    P=await asyncio.gather(phone(b,'A',L),phone(b,'B',L),phone(b,'C',{'width':390,'height':844}),phone(b,'D',L));A,B,C,D=P
    await shot(A,'l_menu',1);await shot(C,'l_menuP',1)
    await D.tap('#joinBtn');await until(D,"__MP().ready");await typ(D,'0000');await until(D,"document.getElementById('dSay').textContent.includes('No lobby')",15000);await shot(D,'l_join',1);await D.tap('#dBack')
    code=await lobby(A,[B,C]);await B.fill('#dList .me input','Mimosa <b>x</b>');await B.locator('#dList .me input').press('Enter');await asyncio.sleep(.5)
    print('names on C:',await C.evaluate("__MP().ros.map(p=>p.n)"));await A.screenshot(path='out/l_lobby3.png')
    await D.tap('#joinBtn');await until(D,"__MP().ready");await typ(D,code);await until(A,"__MP().ros.filter(p=>p.ok).length===4",20000)
    await asyncio.sleep(.4);await A.screenshot(path='out/l_lobbyA.png');await C.screenshot(path='out/l_lobbyC.png');await D.screenshot(path='out/l_lobbyD.png')
    await A.tap('#goBtn')
    for p in P: await until(p,"__st()==='countdown'&&__MP().live",20000)
    g=await asyncio.gather(*[p.evaluate("performance.timeOrigin+__MP().goAt-__MP().off") for p in P]);print('GO spread ms',round(max(g)-min(g),2))
    await asyncio.gather(*[p.evaluate(f"window.__bot={x};window.__gasbot={y}") for p,x,y in((A,1,.0),(B,.97,0),(C,1.03,0),(D,1,.5))])
    await until(A,"__st()==='race'")
    for i in range(7):
        await asyncio.sleep(10);r=await asyncio.gather(*[p.evaluate("(()=>{const m=__MP();return [__st(),Math.round(__P.s),Math.round(__P.v*3.6),'sees',m.rd.map((o,i)=>o&&o.ride&&i!==m.slot?Math.round(o.ride.s):'-').join('/'),document.getElementById('delta').textContent]})()") for p in P]);print(*r,sep='  |  ')
    await asyncio.wait([asyncio.ensure_future(until(p,"!document.getElementById('results').classList.contains('hidden')",240000)) for p in P],return_when=asyncio.FIRST_COMPLETED)
    for p,n in zip(P,'ABCD'):
        if await p.evaluate("!document.getElementById('results').classList.contains('hidden')"): print('first in:',n,await p.evaluate(TXT),'·',await p.evaluate("document.getElementById('againBtn').textContent"));break
    for p in P: await until(p,"!document.getElementById('results').classList.contains('hidden')",240000)
    await asyncio.sleep(1)
    for p,n in zip(P,'ABCD'): print(n,await p.evaluate("document.getElementById('rPB').textContent+' '+document.getElementById('rDelta').textContent+' ['+document.getElementById('againBtn').textContent+']'"),'·',await p.evaluate(TXT))
    print(await B.evaluate("JSON.stringify(JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k=>k.includes('.runs.')))).pop().duel)"))
    await shot(A,'l_resA',3);await shot(C,'l_resC',3)
    await D.tap('#leaveBtn');await asyncio.sleep(.3);print('D in lobby:',await D.evaluate("[__MP().view,document.getElementById('lSay').textContent]"))
    await A.tap('#againBtn')
    for p in P: await until(p,"__st()==='race'",20000)
    await D.close();await until(A,"__MP().ros.length===3",12000);print('D left, race goes on:',[await p.evaluate("__st()+' '+__MP().ros.length") for p in (A,B,C)])
    await A.close();await until(B,"__MP().links.length===0",12000);await asyncio.sleep(1);print('creator left, B:',await B.evaluate("[__st(),__MP().live,__MP().ros.length]"))
    print('errors',ERR);await b.close()
if __name__=="__main__": asyncio.run(main())
