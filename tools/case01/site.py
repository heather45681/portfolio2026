import os
SHOTS=os.environ.get('SHOTS','/tmp/shots')  # screenshots go here
for _d in ('', '/site', '/v4'): os.makedirs(SHOTS+_d, exist_ok=True)
import asyncio,json
from playwright.async_api import async_playwright
CSS=''.join(f"@import url('http://localhost:8787/__fs/{p}');" for p in ['bricolage-grotesque/500.css','bricolage-grotesque/700.css','bricolage-grotesque/800.css','noto-sans-tc/400.css','noto-sans-tc/500.css','noto-sans-tc/700.css','noto-sans-tc/900.css'])
PAGES=['index','work01','work02','work03','side-project','prototype']
JS='''()=>{const W=document.documentElement.clientWidth;
const imgs=[...document.images].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.getAttribute('src'));
const tpl=document.body.innerText.match(/\\{\\{[^}]*\\}\\}/g)||[];
const hrefs=[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(h=>h.includes('{{'));
const wide=[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.right>W+1&&getComputedStyle(e).position!=='fixed'&&!e.closest('[style*="overflow"],.mk-fit,.scroll,pre')}).slice(0,3).map(e=>e.tagName+'.'+e.className+' '+(e.innerText||'').slice(0,30));
const small=[...document.querySelectorAll('p,li,span,a,small,td')].filter(e=>e.childElementCount===0&&e.innerText.trim()&&parseFloat(getComputedStyle(e).fontSize)<11&&e.getBoundingClientRect().width>0&&!e.closest('.mk-fit,#dev')).slice(0,3).map(e=>getComputedStyle(e).fontSize+' '+e.innerText.slice(0,20));
return {sw:document.documentElement.scrollWidth,W,imgs,tpl,hrefs,wide,small,title:document.title}}'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for w in [1440,1024,768,390,375]:
      ctx=await b.new_context(viewport={'width':w,'height':900})
      async def fonts(r): await r.fulfill(status=200,content_type='text/css',body=CSS)
      await ctx.route('**/fonts.googleapis.com/**',fonts)
      for pat in ['**/fonts.gstatic.com/**','**/clarity.ms/**','**/gc.zgo.at/**','**/googletagmanager.com/**']: await ctx.route(pat,lambda r:r.abort())
      pg=await ctx.new_page(); errs=[]; bad=[]
      pg.on('pageerror',lambda e:errs.append(str(e)[:120]))
      pg.on('response',lambda r: bad.append(f'{r.status} {r.url}') if r.status>=400 and 'localhost' in r.url else None)
      for pgname in PAGES:
        for L in ['zh','en']:
          errs.clear(); bad.clear()
          await pg.goto(f'http://localhost:8787/{pgname}.html?lang={L}'); await pg.wait_for_timeout(900)
          await pg.evaluate('window.scrollTo(0,document.body.scrollHeight)'); await pg.wait_for_timeout(300)
          r=await pg.evaluate(JS)
          prob={k:v for k,v in r.items() if v and k in('imgs','tpl','hrefs','wide','small')}
          if r['sw']>r['W']: prob['overflow']=r['sw']
          if errs: prob['errs']=list(errs)
          if bad: prob['404']=list(bad)
          if prob or w==1440: print(pgname,L,w,r['title'] if w==1440 else '',json.dumps(prob,ensure_ascii=False))
          if w in (1440,390): await pg.screenshot(path=f'{SHOTS}/site/{pgname}-{L}-{w}.png',full_page=True)
      await ctx.close()
    await b.close()
asyncio.run(main())
