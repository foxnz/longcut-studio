import asyncio,pathlib,sys,time,base64
from playwright.async_api import async_playwright
from slides import S
H=pathlib.Path(__file__).parent
C=dict(w=1920,h=1080,n=10,cp=[.0,1.25,5.0],ct=[.0,1.22,0],fov=2.72,lens=.035,ex=1.)
M={0:dict(a=[.05,.22,1.],b=[.10,.42,1.],beam=[.35,.6,1.]),1:dict(a=[.55,.10,.75],b=[1.,.16,.42],beam=[1.,.5,.7]),2:dict(a=[.0,.50,.62],b=[.02,.36,.85],beam=[.4,.95,1.]),3:dict(a=[.95,.20,.12],b=[1.,.36,.06],beam=[1.,.7,.4])}
FR={0:dict(ct=[-.62,1.22,0],cp=[-.35,1.2,5.0],scr=[-1.75,1.78,1.22,.686]),1:dict(ct=[.66,1.22,0],cp=[.3,1.2,5.0],scr=[1.85,1.78,1.22,.686]),2:dict(ct=[-.66,1.22,0],cp=[-.8,1.25,5.0],scr=[-1.70,1.78,1.22,.686]),3:dict(ct=[.60,1.22,0],cp=[.75,1.2,5.0],scr=[1.70,1.78,1.22,.686])}
MOOD=[M[0],M[1],M[2],M[3]]
def hero(t,**o):
    # the wash moves blue > violet > teal > orange and back within the 12 second loop
    x=(t/12*4)%4; i=int(x); f=min(1,max(0,(x-i-.72)/.28)); f=f*f*(3-2*f); mix=lambda k:[a*(1-f)+b*f for a,b in zip(MOOD[i][k],MOOD[(i+1)%4][k])]
    return {**C,"a":mix("a"),"b":mix("b"),"beam":mix("beam"),"cp":[-.75,1.0,6.9],"ct":[-1.05,1.22,0],"fov":2.0,"scr":[-30,1.7,1.2,.68],"slide":0,"t":t,"lens":.05,**o}
def opt(k,t,**o): return {**C,**M[k],**FR[k],"slide":k,"t":t,**o}
ARGS=["--use-angle=metal","--enable-gpu","--ignore-gpu-blocklist"]
async def open_(b):
    q=await b.new_page(); q.on("console",lambda m:print("console",m.text[:600])); q.on("pageerror",lambda e:print("ERR",str(e)[:1500])); await q.goto((H/"stage.html").as_uri())
    for k,s in S.items(): await q.evaluate("([k,s])=>slideTex(k,s)",[k,s])
    return q
async def grab(q,o,path,q_=.93):
    d=await q.evaluate("async([o,q])=>{render(o);const b=await new Promise(r=>cv.toBlob(r,'image/jpeg',q));return await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result.split(',')[1]);f.readAsDataURL(b)})}",[o,q_]); pathlib.Path(path).write_bytes(base64.b64decode(d))
if __name__=="__main__":
    async def main():
        async with async_playwright() as p:
            b=await p.chromium.launch(channel="chrome",headless=True,args=ARGS); q=await open_(b); print(await q.evaluate("gpu()"))
            for k in range(4):
                t=time.time(); await grab(q,opt(k,1.7+k*2.3),H/f"k{k}.jpg"); print(k,round(time.time()-t,2))
            await b.close()
    asyncio.run(main())
