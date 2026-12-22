import os
SHOTS=os.environ.get('SHOTS','/tmp/shots')  # screenshots go here
for _d in ('', '/site', '/v4'): os.makedirs(SHOTS+_d, exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
CSS=''.join(f"@import url('http://localhost:8787/__fs/{p}');" for p in ['bricolage-grotesque/500.css','bricolage-grotesque/700.css','noto-sans-tc/400.css','noto-sans-tc/500.css','noto-sans-tc/700.css','noto-sans-tc/900.css'])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); ctx=await b.new_context(viewport={'width':1280,'height':900})
    async def fonts(r): await r.fulfill(status=200,content_type='text/css',body=CSS)
    await ctx.route('**/fonts.googleapis.com/**',fonts)
    for pat in ['**/fonts.gstatic.com/**','**/clarity.ms/**','**/gc.zgo.at/**']: await ctx.route(pat,lambda r:r.abort())
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    for L in ['zh','en']:
      await pg.goto(f'http://localhost:8787/prototype.html?lang={L}'); await pg.wait_for_timeout(1200)
      dev=pg.locator('#dev')
      await pg.locator('[data-g="su"]').click(); await pg.wait_for_timeout(400)
      await pg.locator('.try[data-k="dupPhone"]').click(); await pg.wait_for_timeout(2400)
      for i in range(6): await pg.locator('.otp input').nth(i).fill('1')
      await pg.locator('.otp input').nth(5).dispatch_event('input'); await pg.locator('#vf').click(); await pg.wait_for_timeout(400)
      await dev.screenshot(path=f'{SHOTS}/r-{L}1.png')
      await pg.locator('#savebs').click(); await pg.wait_for_timeout(400)
      await dev.screenshot(path=f'{SHOTS}/r-{L}2.png')
      await pg.locator('.bs .op[data-op="cp"]').click(); await pg.wait_for_timeout(400)
      await dev.screenshot(path=f'{SHOTS}/r-{L}3.png')
      print(L, await pg.locator('#log').inner_text())
    print(errs); await b.close()
asyncio.run(main())
