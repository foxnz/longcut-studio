import asyncio,base64,subprocess,sys,time
from shot import *
JS="async([o,q])=>{render(o);const b=await new Promise(r=>cv.toBlob(r,'image/jpeg',q));return await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result.split(',')[1]);f.readAsDataURL(b)})}"
async def film(b,name,fn,total=12,fps=30):
    q=await open_(b); t0=time.time(); e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","mjpeg","-framerate",str(fps),"-i","-","-c:v","libx264","-crf","12","-preset","fast","-pix_fmt","yuv420p",str(H/f"{name}.mp4")],stdin=subprocess.PIPE)
    for i in range(total*fps): e.stdin.write(base64.b64decode(await q.evaluate(JS,[fn(i/fps),.96])))
    e.stdin.close(); e.wait(); await q.close(); print(name,round(time.time()-t0),"s",flush=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome",headless=True,args=ARGS); jobs={"hero":lambda t:hero(t,n=14),**{f"loop{k}":(lambda t,k=k:opt(k,t)) for k in range(4)}}
        await asyncio.gather(*[film(b,n,jobs[n]) for n in sys.argv[1:]]); await b.close()
if __name__=="__main__": asyncio.run(main())
