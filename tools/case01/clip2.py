import asyncio
from playwright.async_api import async_playwright
CSS=''.join(f"@import url('http://localhost:8787/__fs/{p}');" for p in ['bricolage-grotesque/500.css','bricolage-grotesque/700.css','bricolage-grotesque/800.css','noto-sans-tc/400.css','noto-sans-tc/500.css','noto-sans-tc/700.css','noto-sans-tc/900.css'])
JS="""()=>{const C='.mk-phone,.mk-card,.mk-spec,.mk-flow,.mk-stage,.mk-sheet,.mk-bs,.mk-box,.mk-btn,.mk-toast,.mk-cred,.mk-result,.mk-tabs,.mk-seg,.mk-notes,.mk-col,.mk-dia';const out=[];
document.querySelectorAll('.mk-fit *, .mk-judg *').forEach(e=>{if(!e.getClientRects().length)return;const r=e.getBoundingClientRect();const c=e.parentElement&&e.parentElement.closest(C);if(c){const q=c.getBoundingClientRect();if(r.right>q.right+1.5||r.left<q.left-1.5||r.bottom>q.bottom+1.5)out.push('OUT '+(e.className||e.tagName)+' in '+c.className+' :'+(e.textContent||'').trim().slice(0,30));}
 if(e.children.length===0&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!=='visible')out.push('CLIP '+(e.className||e.tagName)+' :'+e.textContent.trim().slice(0,30));});
return [...new Set(out)].slice(0,20)}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for lang in ['zh','en']:
      for w in [1440,1024,390]:
        ctx=await b.new_context(viewport={'width':w,'height':900})
        async def fonts(r): await r.fulfill(status=200,content_type='text/css',body=CSS)
        await ctx.route('**/fonts.googleapis.com/**',fonts)
        for pat in ['**/fonts.gstatic.com/**','**/clarity.ms/**','**/gc.zgo.at/**']: await ctx.route(pat,lambda r:r.abort())
        pg=await ctx.new_page(); await pg.goto(f'http://localhost:8787/work01.html?lang={lang}'); await pg.wait_for_timeout(2500)
        print(lang,w,await pg.evaluate(JS)); await ctx.close()
    await b.close()
asyncio.run(main())
