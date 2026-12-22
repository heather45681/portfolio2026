import asyncio, sys
from playwright.async_api import async_playwright
CSS=''.join(f"@import url('http://localhost:8787/__fs/{p}');" for p in ['bricolage-grotesque/500.css','bricolage-grotesque/700.css','bricolage-grotesque/800.css','noto-sans-tc/400.css','noto-sans-tc/500.css','noto-sans-tc/700.css','noto-sans-tc/900.css'])
SEL={'hero':'.mk-stage.hero','flow':'.mk-flow','s02':None,'s05':'.mk-judg'}
async def main(lang, width, out):
  async with async_playwright() as p:
    b=await p.chromium.launch()
    ctx=await b.new_context(viewport={'width':width,'height':900},device_scale_factor=1 if width>800 else 2)
    async def fonts(r): await r.fulfill(status=200,content_type='text/css',body=CSS)
    await ctx.route('**/fonts.googleapis.com/**',fonts)
    for pat in ['**/fonts.gstatic.com/**','**/clarity.ms/**','**/gc.zgo.at/**']: await ctx.route(pat,lambda r:r.abort())
    pg=await ctx.new_page()
    await pg.goto(f'http://localhost:8787/work01.html?lang={lang}'); await pg.wait_for_timeout(2500)
    await pg.evaluate("document.fonts.ready")
    i=0
    for el in await pg.query_selector_all('article:has(.mk-fit), .mk-stage.hero, .mk-spec'):
      await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(200)
      await el.screenshot(path=f'{out}-{i:02d}.png'); i+=1
    await b.close(); print(lang,width,i)
asyncio.run(main(sys.argv[1], int(sys.argv[2]), sys.argv[3]))
