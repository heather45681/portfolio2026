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
    await pg.goto('http://localhost:8787/prototype.html?lang=zh'); await pg.wait_for_timeout(1500)
    dev=pg.locator('#dev'); n=[0]
    async def shot(tag):
      await dev.screenshot(path=f'{SHOTS}/q-{tag}.png')
    async def tr(k,w=1800): await pg.locator(f'.try[data-k="{k}"]').click(); await pg.wait_for_timeout(w)
    await tr('remember',2600); await shot('1zh-li-rem')
    await tr('unverified',2200); await shot('2zh-unv')
    await tr('lock',4500); await shot('3zh-lock')
    await pg.locator('[data-g="su"]').click(); await pg.wait_for_timeout(500)
    await tr('pwCheck',2200); await shot('4zh-pw')
    await tr('taken',2400); await shot('5zh-taken')
    await tr('dupPhone',2400); await shot('6zh-otp')
    for i in range(6): await pg.locator('.otp input').nth(i).fill('1')
    await pg.locator('.otp input').nth(5).dispatch_event('input'); await pg.locator('#vf').click(); await pg.wait_for_timeout(500); await shot('7zh-done')
    await pg.locator('#len').click(); await pg.wait_for_timeout(600); await shot('8en-done')
    await pg.locator('[data-g="li"]').click(); await pg.wait_for_timeout(600); await shot('9en-login')
    await pg.locator('#lzh').click(); await pg.wait_for_timeout(600); await shot('10zh-login')
    print('tries', await pg.locator('#tries').inner_text())
    print(errs); await b.close()
asyncio.run(main())
