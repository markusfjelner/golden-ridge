"""Four linked phones, staged moments with pictures: the gate, side bump, contact from behind, slipstream, draw calls with and without friends. out/b_*.png"""
import asyncio
from playwright.async_api import async_playwright
from duel import phone,until,lobby,ERR,ARGS
SET="([s,d,v,h])=>{Object.assign(__P,{s,d,v,h,inv:0,air:false,wr:0,y:__G(s,d),vy:0,settle:3});for(const r of __MP().rd)if(r){r.bumpT=0;r.hitT=-1e9;}__MP().dr=0;}"
GET="(()=>[+__P.s.toFixed(1),+__P.d.toFixed(2),+(__P.v*3.6).toFixed(1),+__P.h.toFixed(3),+__MP().dr.toFixed(2),__st()])()"
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(args=ARGS);L={'width':844,'height':390}
    P=await asyncio.gather(*[phone(b,n,L) for n in 'ABCD']);await lobby(P[0],P[1:]);A,B,C,D=P
    async def snap(p,f):
        await p.evaluate("window.__noR=0;window.__frz=1;for(let i=0;i<4;i++)__rf(.5)");c=await p.evaluate("(()=>{const I=__R().info;I.reset();__rf(.5);return I.render.calls})()");await p.screenshot(path=f'out/{f}.png');await p.evaluate("window.__noR=1;window.__frz=0");return c
    await A.tap('#goBtn');await until(D,"__st()==='countdown'");await asyncio.sleep(4.3);await snap(D,'b_gate')
    for p in P: await until(p,"__st()==='race'")
    await asyncio.sleep(2.5)
    async def stage(name,pos,t,f=None,who=1):
        await asyncio.gather(*[p.evaluate(SET,x) for p,x in zip(P,pos)])
        for k in range(t):
            await asyncio.sleep(.2);print(name,k,*await asyncio.gather(*[p.evaluate(GET) for p in P]))
        if f:
            await asyncio.gather(*[p.evaluate(SET,x) for p,x in zip(P,pos)]);await asyncio.sleep(.15);print(' draw calls',await snap(P[who],f));await asyncio.sleep(.5)
    await stage('A leans into B, B into C',[[30,-.9,18,.10],[30,.1,18,.05],[30,1.1,18,0],[45,-2,18,0]],3,'b_pack',1)
    await stage('A rams B',[[30,0,24,0],[34,0,18,0],[60,2,18,0],[80,-2,18,0]],3)
    await stage('train at 119 km/h',[[245,0,33,0],[252,0,33,0],[259,0,33,0],[290,0,33,0]],4,'b_train',0)
    await stage('alone',[[245,0,25,0],[900,0,18,0],[1400,0,18,0],[1900,0,18,0]],1,'b_alone',0)
    print('errors',ERR);await b.close()
asyncio.run(main())
