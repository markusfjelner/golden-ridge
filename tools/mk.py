#!/usr/bin/env python3
"""Build tools/serve/ride.html: the game (../index.html) with test hooks, served by serve.sh on :8765.
Hooks: __P (player), __st/__setst (state), __sim(n) (n fixed 1/60 steps), __rf(dt) (render one frame),
__RV() (finish paint reveal), __frz=1 (stop the rAF loop; drive it with __sim), __bot=1 (built-in line-following bot),
__G/__H/__T/__W/__TY/__FE (groundAt, heightAt, sampleTrack, widthAt, trackY, features), __CR (crash list),
__CR2() (roller crests), __acts() (right-thumb touches, e.g. set(99,{...}) to hold PUSH), __HG (air/trick status),
__noR=1 (run the loop without drawing), __MP() / __RV2() (duel state / rival rider), __PEER (PeerJS options for a local server),
self.__FB=1 (force full brake), self.__MC=[s,d,h, s2,d2,h2] (menu camera: from track point to track point)."""
import os,sys
here=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(here,'..','index.html')).read()
def R(a,b):
    global s
    assert s.count(a)>=1,'hook anchor missing: '+a[:60];s=s.replace(a,b,1)
s=s.replace("PEER_OPTS={}","PEER_OPTS=self.__PEER||{}").replace("register('sw.js')","register('sw.js?off')") if '--sw' not in sys.argv else s
s=s.replace("const mpNow=()=>performance.now()","self.__MP=()=>MP;self.__RV2=()=>rival;const mpNow=()=>performance.now()")
R('let last=performance.now(),ft=16,qT=0;',"window.__P=P;window.__st=()=>state;window.__setst=(x)=>{state=x};window.__R=()=>renderer;window.__rf=renderFrame;window.__cam=camera;window.__scene=scene;window.__sim=(n)=>{for(let i=0;i<n;i++)update(1/60);};window.__LG=letGo;window.__CR=[];window.__G=groundAt;window.__FE=features;window.__H=heightAt;window.__T=sampleTrack;window.__W=widthAt;window.__FS=()=>finishS;window.__TY=trackY;window.__RV=()=>{PAINT.reveal=1};window.__ps=()=>perfSummary();let last=performance.now(),ft=16,qT=0;")
R('function frame(now){requestAnimationFrame(frame);','function frame(now){if(window.__frz){requestAnimationFrame(frame);return;}requestAnimationFrame(frame);')
R('function crash(reason','function crash(reason){window.__CR&&window.__CR.push([Math.round(P.s),reason]);return crash0(reason);}\nfunction crash0(reason')
R('update(dt);renderFrame(dt);','update(dt);if(!self.__noR)renderFrame(dt);')
R('const CRESTS=[],','self.__CR2=()=>CRESTS;self.__acts=()=>acts;const CRESTS=[],')
R('const HG={cap:1','const HG=self.__HG={cap:1')
R("  const t=sampleTrack(P.s),racing=state==='race',W=widthAt(P.s)","  if(self.__FB!=null)brake=self.__FB;\n  const t=sampleTrack(P.s),racing=state==='race',W=widthAt(P.s)")
a="camLook.set(l.x+l.rx*ld,l.y+40,l.z+l.rz*ld);camera.position.copy(camPos);camera.lookAt(camLook);"
R(a,a+"if(self.__MC){const m=self.__MC,c={...sampleTrack(m[0])},l={...sampleTrack(m[3])};camPos.set(c.x+c.rx*m[1],groundAt(m[0],m[1])+m[2],c.z+c.rz*m[1]);camLook.set(l.x+l.rx*m[4],groundAt(m[3],m[4])+m[5],l.z+l.rz*m[4]);camera.position.copy(camPos);camera.lookAt(camLook);}")
R('function logShort(){','self.logShort=()=>logShort();self.logText=()=>logText();function logShort(){')
os.makedirs(os.path.join(here,'serve'),exist_ok=True);os.makedirs(os.path.join(here,'out'),exist_ok=True)
open(os.path.join(here,'serve','ride.html'),'w').write(s);
import shutil
shutil.copytree(os.path.join(here,'..','vendor'),os.path.join(here,'serve','vendor'),dirs_exist_ok=True)
print('built tools/serve/ride.html')
