import os
SHOTS=os.environ.get('SHOTS','/tmp/shots')  # screenshots go here
for _d in ('', '/site', '/v4'): os.makedirs(SHOTS+_d, exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
CSS=''.join(f"@import url('http://localhost:8787/__fs/{p}');" for p in ['bricolage-grotesque/500.css','bricolage-grotesque/700.css','bricolage-grotesque/800.css','noto-sans-tc/400.css','noto-sans-tc/500.css','noto-sans-tc/700.css','noto-sans-tc/900.css'])
O=SHOTS+'/v4'
async def ctxf(b,w,h=900,dsf=1):
  ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=dsf)
  async def fonts(r): await r.fulfill(status=200,content_type='text/css',body=CSS)
  await ctx.route('**/fonts.googleapis.com/**',fonts)
  for pat in ['**/fonts.gstatic.com/**','**/clarity.ms/**','**/gc.zgo.at/**']: await ctx.route(pat,lambda r:r.abort())
  return ctx
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    # results row
    for w in [1440,1024,768,390]:
      for L in ['zh','en']:
        ctx=await ctxf(b,w); pg=await ctx.new_page(); await pg.goto(f'http://localhost:8787/work01.html?lang={L}'); await pg.wait_for_timeout(1300)
        el=pg.locator('span:has(> .mk-from)').last
        sec=el.locator('xpath=ancestor::section[1]')
        await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(200)
        r=await pg.evaluate('''()=>[...document.querySelectorAll('span')].filter(s=>s.querySelector(':scope > .mk-from')||/^\\+18/.test(s.textContent)).filter(s=>s.offsetParent).map(s=>{const r=s.getBoundingClientRect(),p=s.parentElement.getBoundingClientRect();return [s.textContent,Math.round(r.width),Math.round(p.width),r.right<=p.right+1]})''')
        print('results',w,L,r,await pg.evaluate('document.documentElement.scrollWidth'))
        if L=='zh' and w in (1440,390):
          await sec.screenshot(path=f'{O}/results-{w}.png')
        await ctx.close()
    # language toggle on work pages
    ctx=await ctxf(b,1100,140); pg=await ctx.new_page()
    for f in ['index','work01','work02','work03','side-project']:
      await pg.goto(f'http://localhost:8787/{f}.html?lang=zh'); await pg.wait_for_timeout(900)
      await pg.screenshot(path=f'{O}/lg-{f}.png',clip={'x':0,'y':0,'width':1100,'height':90})
    await ctx.close()
    # cover on index & services
    for f in ['index','services']:
      for L in ['zh','en']:
        ctx=await ctxf(b,1440); pg=await ctx.new_page(); await pg.goto(f'http://localhost:8787/{f}.html?lang={L}'); await pg.wait_for_timeout(1200)
        im=pg.locator('img[src*="case01-cover"]').locator('visible=true').first
        await im.scroll_into_view_if_needed(); await pg.wait_for_timeout(400)
        print('cover',f,L,await im.get_attribute('src'), await im.evaluate('i=>i.naturalWidth'))
        await im.screenshot(path=f'{O}/cover-{f}-{L}.png'); await ctx.close()
    # tap to zoom
    ctx=await ctxf(b,390,844,2); pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8787/work01.html?lang=zh'); await pg.wait_for_timeout(1400)
    f=pg.locator('.mk-fit').nth(3); await f.scroll_into_view_if_needed(); await pg.wait_for_timeout(300)
    await pg.screenshot(path=f'{O}/zoom-0.png')
    await f.click(); await pg.wait_for_timeout(400)
    print('overlay on', await pg.locator('.mk-zoom.on').count(), await pg.evaluate("document.querySelector('.mk-zoom .sc').scrollWidth"))
    await pg.screenshot(path=f'{O}/zoom-1.png')
    await pg.locator('.mk-zoom .sc').evaluate('e=>e.scrollLeft=320'); await pg.wait_for_timeout(200)
    await pg.screenshot(path=f'{O}/zoom-2.png')
    await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
    print('overlay closed', await pg.locator('.mk-zoom.on').count(), await pg.evaluate('document.documentElement.style.overflow'))
    await pg.locator('.lg button').nth(1).click(); await pg.wait_for_timeout(600)
    f=pg.locator('.mk-fit').nth(3); await f.scroll_into_view_if_needed(); await f.click(); await pg.wait_for_timeout(400)
    print('en bar', await pg.locator('.mk-zoom .bar span').inner_text()); await pg.screenshot(path=f'{O}/zoom-en.png')
    print('errs',errs)
    # desktop: click should do nothing
    ctx2=await ctxf(b,1440); pg2=await ctx2.new_page(); await pg2.goto('http://localhost:8787/work01.html?lang=zh'); await pg2.wait_for_timeout(1200)
    await pg2.locator('.mk-fit').nth(3).click(); print('desktop overlay', await pg2.locator('.mk-zoom.on').count())
    await b.close()
asyncio.run(main())
