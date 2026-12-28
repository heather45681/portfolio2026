import asyncio
from playwright.async_api import async_playwright
async def m():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1800,'height':1800},device_scale_factor=2)
    await pg.goto('http://localhost:8790/kv.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(800)
    await pg.evaluate("document.body.style.background='transparent'")
    for i in ['dl','dd','ml','md']: await pg.locator('#'+i).screenshot(path=f'x-{i}.png',omit_background=True)
    await b.close()
asyncio.run(m())
