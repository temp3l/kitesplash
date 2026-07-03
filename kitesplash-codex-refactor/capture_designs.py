import asyncio, subprocess, time
from pathlib import Path
from playwright.async_api import async_playwright
B=Path('/mnt/data/kitesplash-codex-refactor')
async def main():
 server=subprocess.Popen(['python','-m','http.server','8765','--bind','127.0.0.1'],cwd=B,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 time.sleep(1)
 try:
  async with async_playwright() as p:
   browser=await p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
   for f in sorted((B/'designs/html').glob('*.html')):
    url=f'http://127.0.0.1:8765/designs/html/{f.name}'
    for mode,vp in [('desktop',{'width':1440,'height':1000}),('mobile',{'width':390,'height':844})]:
     page=await browser.new_page(viewport=vp,device_scale_factor=1)
     await page.goto(url,wait_until='load')
     await page.screenshot(path=str(B/'designs/screenshots'/mode/f'{f.stem}.png'),full_page=True)
     await page.close()
   await browser.close()
 finally:
  server.terminate(); server.wait(timeout=5)
asyncio.run(main())
