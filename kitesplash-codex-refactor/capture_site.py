import asyncio, os, json, re
from urllib.parse import urlparse
from playwright.async_api import async_playwright

BASE='/mnt/data/kitesplash-codex-refactor'
PAGES={
 'home':'https://www.kitesplash.com/',
 'preise':'https://www.kitesplash.com/preise',
 'kurse':'https://www.kitesplash.com/kurse',
 'angebote':'https://www.kitesplash.com/angebote',
 'gutscheine':'https://www.kitesplash.com/gutscheine',
 'bewertungen':'https://www.kitesplash.com/bewertungen',
 'faq':'https://www.kitesplash.com/faq',
 'kontakt':'https://www.kitesplash.com/kontakt',
 'galerie':'https://www.kitesplash.com/galerie',
}

async def main():
  async with async_playwright() as p:
    browser=await p.chromium.launch(executable_path='/usr/bin/chromium', headless=True, args=['--no-sandbox'])
    asset_urls=set()
    metadata=[]
    for name,url in PAGES.items():
      for mode,viewport in [('desktop',{'width':1440,'height':1000}),('mobile',{'width':390,'height':844})]:
        page=await browser.new_page(viewport=viewport, device_scale_factor=1)
        await page.goto(url, wait_until='networkidle', timeout=90000)
        await page.wait_for_timeout(2500)
        # hide cookie/dialog overlays if found
        for selector in ['button:has-text("Alle akzeptieren")','button:has-text("Akzeptieren")','[aria-label="Close"]']:
          try:
            loc=page.locator(selector)
            if await loc.count(): await loc.first.click(timeout=1000)
          except: pass
        path=f'{BASE}/current-site/screenshots/{mode}/{name}.png'
        await page.screenshot(path=path, full_page=True)
        if mode=='desktop':
          title=await page.title()
          desc=await page.locator('meta[name="description"]').get_attribute('content') if await page.locator('meta[name="description"]').count() else None
          h1=await page.locator('h1').all_inner_texts()
          imgs=await page.locator('img').evaluate_all('(els)=>els.map(e=>({src:e.currentSrc||e.src,alt:e.alt,width:e.naturalWidth,height:e.naturalHeight})).filter(x=>x.src)')
          for i in imgs:
            if i['src'].startswith('http'): asset_urls.add(i['src'])
          metadata.append({'name':name,'url':url,'title':title,'description':desc,'h1':h1,'images':imgs})
        await page.close()
    with open(f'{BASE}/current-site/page-metadata.json','w') as f: json.dump(metadata,f,indent=2,ensure_ascii=False)
    with open(f'{BASE}/current-site/asset-urls.txt','w') as f: f.write('\n'.join(sorted(asset_urls)))
    await browser.close()

asyncio.run(main())
