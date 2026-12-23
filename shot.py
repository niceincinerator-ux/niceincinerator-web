import sys, asyncio
from playwright.async_api import async_playwright
pages=sys.argv[1].split(','); w=int(sys.argv[2]); full=sys.argv[3]=='1'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':w,'height':900 if w>600 else 844}, device_scale_factor=1)
        for name in pages:
            await pg.goto(f'http://localhost:8765/{name}'); await pg.evaluate('''async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}window.scrollTo(0,0)}'''); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'/home/claude/x/s_{w}_{name}.png', full_page=full)
        await b.close()
asyncio.run(main())
