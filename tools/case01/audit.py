import os
SHOTS=os.environ.get('SHOTS','/tmp/shots')  # screenshots go here
for _d in ('', '/site', '/v4'): os.makedirs(SHOTS+_d, exist_ok=True)
import asyncio, re
from playwright.async_api import async_playwright
CSS=''.join(f"@import url('http://localhost:8787/__fs/{p}');" for p in ['bricolage-grotesque/500.css','bricolage-grotesque/700.css','bricolage-grotesque/800.css','noto-sans-tc/400.css','noto-sans-tc/500.css','noto-sans-tc/700.css','noto-sans-tc/900.css'])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for page in ['work01.html','prototype.html']:
      for lang in ['zh','en']:
        for w in [1440,1024,768,390,375]:
          ctx=await b.new_context(viewport={'width':w,'height':900},device_scale_factor=1)
          async def fonts(r): await r.fulfill(status=200,content_type='text/css',body=CSS)
          await ctx.route('**/fonts.googleapis.com/**',fonts)
          for pat in ['**/fonts.gstatic.com/**','**/clarity.ms/**','**/gc.zgo.at/**']: await ctx.route(pat,lambda r:r.abort())
          pg=await ctx.new_page(); errs=[]
          pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
          pg.on('pageerror', lambda e: errs.append(str(e)))
          await pg.goto(f'http://localhost:8787/{page}?lang={lang}'); await pg.wait_for_timeout(2000)
          r=await pg.evaluate("""()=>({sw:document.documentElement.scrollWidth,W:document.documentElement.clientWidth,
            fits:[...document.querySelectorAll('.mk-fit')].length,phones:document.querySelectorAll('.mk-phone').length,
            brokenImg:[...document.images].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.src)})""")
          errs=[e for e in errs if 'ERR_FAILED' not in e and 'net::' not in e]
          print(page,lang,w,r,errs[:3])
          if page=='work01.html' and w in (1440,390):
            await pg.screenshot(path=f'{SHOTS}/full-{lang}-{w}.png',full_page=True)
          await ctx.close()
    # language toggle re-render keeps scaling
    ctx=await b.new_context(viewport={'width':1440,'height':900}); pg=await ctx.new_page()
    for pat in ['**/fonts.googleapis.com/**','**/fonts.gstatic.com/**','**/clarity.ms/**','**/gc.zgo.at/**']: await ctx.route(pat,lambda r:r.abort())
    await pg.goto('http://localhost:8787/work01.html?lang=zh'); await pg.wait_for_timeout(1500)
    btn=pg.get_by_role('button',name=re.compile('^EN$'))
    n=await btn.count(); print('EN buttons',n)
    if n: await btn.first.click(); await pg.wait_for_timeout(1000)
    print(await pg.evaluate("()=>[document.documentElement.lang,[...document.querySelectorAll('.mk-fit-in')].map(i=>i.style.zoom).join(',')]"))
    await b.close()
asyncio.run(main())
