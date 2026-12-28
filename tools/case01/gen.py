import os
# Builds the HTML phone mockups for work01.html (zh + en) from the Figma visual page,
# using the portfolio site's Design Token. Run: python3 gen.py <repo_dir>
import re, subprocess, sys

REPO = sys.argv[1]

CSS = r'''<style id="mk-css">
/* 2026-12-22: case 01 phone mockups rebuilt in HTML (was images); colours follow the site Design Token */
.mk-wide{flex:1 1 100%;min-width:0}
.mk-phone.clip{overflow:hidden}.mk-dim{position:absolute;inset:0;background:rgba(0,0,0,.45);z-index:1}.mk-bs{position:absolute;left:0;right:0;bottom:0;z-index:1;background:#FFF;border-radius:24px 24px 0 0;padding:18px 18px 26px;display:flex;flex-direction:column;gap:4px}.mk-bs .hd{display:flex;align-items:center;justify-content:space-between;font-weight:900;font-size:16px;margin-bottom:6px}.mk-bs .hd svg{width:14px;height:14px;color:#6B6B6B}.mk-bs .op{display:flex;align-items:center;gap:12px;padding:12px 4px;font-size:14px;border-top:1px solid #E6E4DF}.mk-bs .op:first-of-type{border-top:0}.mk-bs .op svg{width:18px;height:18px;color:#000}.mk-phone .mk-pin{z-index:2}.mk-notes.row{max-width:none;width:0;min-width:100%;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px 24px}.mk-narrow .mk-notes.row{grid-template-columns:1fr}
.mk-spec{background:#FFEDE3;border-radius:32px;padding:32px;display:flex;gap:56px;min-width:1008px;box-sizing:border-box;font-family:'Noto Sans TC',sans-serif}.mk-spec .sc{flex:0 0 444px;width:444px;display:flex;flex-direction:column;gap:20px}.mk-spec h4{margin:0;font-size:16px;font-weight:700}.mk-row{display:flex;align-items:center;gap:24px}.mk-row .cmp{flex:0 0 280px;width:280px}.mk-row .lb{flex:0 0 140px;width:140px;display:flex;flex-direction:column;gap:2px}.mk-row .k{font-family:'Bricolage Grotesque','Noto Sans TC',sans-serif;font-size:12px;font-weight:700;color:#C2410C}.mk-row .v{font-size:13px;color:#6B6B6B}
/* 2026-12-22: the results figures were wider than their column around 1024px and pushed the page sideways */section[style*="background: #000000"] span[style*="font-size: 64px"]{font-size:clamp(40px,5.2vw,64px)!important;white-space:nowrap}
.mk-pair{display:flex;flex-wrap:wrap;gap:24px 32px;align-items:center}
.mk-stage>.mk-card.after{flex:1 1 auto}.mk-card>.mk-phones{justify-content:space-evenly}.mk-narrow .mk-card>.mk-phones{justify-content:flex-start}.mk-pair>.mk-phones{flex:0 0 auto}.mk-pair .mk-notes{flex:1 1 260px}
.mk-notes{list-style:none;margin:0;padding:0;max-width:520px;display:flex;flex-direction:column;gap:20px}
.mk-notes li{display:flex;gap:12px;font-size:14px;line-height:1.7;color:#2B2B2B}.mk-notes b{display:block;font-size:16px;color:#000;margin-bottom:2px}
.mk-pin{flex:0 0 auto;width:22px;height:22px;border-radius:50%;background:#C2410C;color:#FFF;font-family:'Bricolage Grotesque',sans-serif;font-size:12px;font-weight:800;display:inline-flex;align-items:center;justify-content:center;line-height:1}
.mk-phone .mk-pin{position:absolute;right:6px;width:20px;height:20px;font-size:11px}
/* mockups sit in the right-hand column under the text; on wide screens they scale down as one picture, like the old images */
.mk-fit{width:100%;min-width:0}.mk-fit-in{width:max-content}.mk-fit-in .mk-stage,.mk-fit-in .mk-pair{flex-wrap:nowrap}

.mk-stage{border-radius:32px;padding:32px;display:flex;flex-wrap:wrap;gap:24px;align-items:flex-start}
.mk-stage.hero{background:#FF6B2C;justify-content:center;gap:24px 56px;padding:40px 32px}
.mk-card{border-radius:32px;padding:24px;display:flex;flex-direction:column;gap:16px;min-width:0;max-width:100%}
.mk-card.before{background:transparent;border:2px dashed #CFCCC4}.mk-card.before .mk-tag{background:#F5F4F0}.mk-card.after{background:#FFEDE3}
.mk-tag{align-self:flex-start;font-size:12px;font-weight:700;line-height:1.6;padding:4px 12px;border-radius:6px;background:#FFFFFF;color:#2B2B2B;cursor:default}
.mk-card.after .mk-tag{color:#C2410C}
.mk-hlabel{font-family:'Bricolage Grotesque','Noto Sans TC',sans-serif;font-size:14px;font-weight:800;letter-spacing:.2em;color:#000;text-align:center}
.mk-group{display:flex;flex-direction:column;gap:16px;min-width:0;max-width:100%}
.mk-phones{display:flex;gap:24px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:4px;-webkit-overflow-scrolling:touch}
.mk-col{flex:0 0 auto;width:280px;display:flex;flex-direction:column;gap:12px;scroll-snap-align:start}
.mk-cap{margin:0;font-size:14px;line-height:1.6;color:#2B2B2B}
.mk-phone{box-sizing:border-box;width:280px;flex:none;aspect-ratio:9/19.5;background:#FFFFFF;border:1px solid #E6E4DF;border-radius:32px;padding:14px 18px 24px;display:flex;flex-direction:column;gap:14px;font-family:'Noto Sans TC',sans-serif;font-size:14px;line-height:1.4;color:#000;font-weight:500;position:relative;text-align:left}
.mk-phone.short{}
.mk-sb{display:flex;align-items:center;justify-content:space-between;height:24px;font-family:'Bricolage Grotesque',sans-serif;font-size:13px;font-weight:700}
.mk-sb i{width:72px;height:22px;border-radius:999px;background:#000;display:block}
.mk-sb b{width:34px;height:10px;display:block;background:linear-gradient(90deg,#000 0 3px,transparent 3px 6px,#000 6px 9px,transparent 9px 12px,#000 12px 15px,transparent 15px 20px);border-radius:2px}
.mk-banner{height:96px;border-radius:16px;background:#F5F4F0;display:flex;align-items:center;justify-content:center;font-size:12px;color:#6B6B6B;flex:0 0 auto}
.mk-dots{display:flex;justify-content:center;gap:4px;margin-top:-6px}.mk-dots i{width:5px;height:5px;border-radius:50%;background:#D9D9D9}.mk-dots i.on{width:14px;border-radius:3px;background:#000}
.mk-h{font-size:20px;font-weight:900;margin:2px 0 0}
.mk-tabs{display:flex;border-bottom:1px solid #E6E4DF}
.mk-tabs span{flex:1;text-align:center;padding:6px 0 8px;color:#6B6B6B;font-size:14px}
.mk-tabs span.on{color:#000;font-weight:700;box-shadow:inset 0 -2px 0 #000}
.mk-seg{display:flex;background:#F5F4F0;border-radius:999px;padding:4px}
.mk-seg span{flex:1;text-align:center;padding:6px 0;border-radius:999px;color:#6B6B6B;font-size:13px}
.mk-seg span.on{background:#000;color:#FFF;font-weight:700}
.mk-f{display:flex;flex-direction:column;gap:5px}
.mk-f label{font-size:12px;color:#2B2B2B;font-weight:500}
.mk-box{box-sizing:border-box;height:40px;border:1px solid #D9D9D9;border-radius:16px;padding:0 14px;display:flex;align-items:center;gap:8px;font-size:14px;color:#000;background:#FFF}
.mk-box svg{flex:0 0 auto;width:16px;height:16px;color:#6B6B6B}
.mk-box>span:not(.end){flex:1 1 auto;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.mk-box .ph{color:#A3A3A3}
.mk-box .end{flex:0 0 auto;white-space:nowrap;margin-left:auto;color:#6B6B6B;font-size:12px;display:flex}
.mk-box.focus{border:1.5px solid #000}.mk-box.err{border:1.5px solid #D92D20}
.mk-hint{font-size:11px;color:#6B6B6B}.mk-err{font-size:11px;color:#D92D20}
.mk-btn{box-sizing:border-box;height:42px;border-radius:999px;background:#000;color:#FFF;font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center;flex:0 0 auto}
.mk-btn.dis{background:#E6E4DF;color:#A3A3A3}.mk-btn.sec{background:#FFF;color:#000;border:1.5px solid #000}
.mk-link{text-align:center;font-size:12px;color:#2B2B2B}.mk-link a,.mk-a{color:#C2410C;font-weight:700;text-decoration:none}
.mk-small{font-size:12px;color:#6B6B6B;line-height:1.5}
.mk-more{font-size:12px;color:#2B2B2B;display:flex;align-items:center;gap:4px}.mk-more svg{width:12px;height:12px}
.mk-chk{display:flex;align-items:center;gap:8px;font-size:12px}.mk-chk i{width:16px;height:16px;border-radius:4px;background:#000;display:flex;align-items:center;justify-content:center}.mk-chk svg{width:12px;height:12px;color:#FFF}
.mk-toast{background:#FDECEB;color:#B42318;border-radius:12px;padding:10px 14px;font-size:12px;font-weight:700;display:flex;align-items:center;gap:8px}.mk-toast:before{content:'!';width:16px;height:16px;border-radius:50%;background:#D92D20;color:#FFF;font-size:11px;font-weight:800;display:flex;align-items:center;justify-content:center;flex:0 0 auto}
.mk-otp{display:flex;gap:6px}.mk-otp span{flex:1;height:46px;border:1px solid #D9D9D9;border-radius:12px;display:flex;align-items:center;justify-content:center;font-family:'Bricolage Grotesque',sans-serif;font-size:20px;font-weight:700}.mk-otp span.focus{border:1.5px solid #000}
.mk-ok{width:52px;height:52px;border-radius:50%;background:#E1F5E9;display:flex;align-items:center;justify-content:center}.mk-ok svg{width:26px;height:26px;color:#0B7A47}
.mk-cred{background:#F5F4F0;border-radius:16px;padding:12px 14px;display:flex;flex-direction:column;gap:8px;font-size:12px}.mk-cred div{display:flex;justify-content:space-between}.mk-cred b{font-size:14px;letter-spacing:.02em}.mk-cred.cp{flex-direction:row;align-items:stretch;gap:12px;padding-right:0}.mk-cred .rows{flex:1;display:flex;flex-direction:column;gap:8px}.mk-cred .cpb{flex:none;width:44px;border-left:1px solid #E6E4DF;display:flex;align-items:center;justify-content:center}.mk-cred .cpb svg{width:18px;height:18px;color:#000}
.mk-phone.dark{background:#1A1A1A;border-color:#1A1A1A;color:#FFF}
.dark .mk-sb i,.dark .mk-sb b{background-color:#FFF}.dark .mk-sb b{background:linear-gradient(90deg,#FFF 0 3px,transparent 3px 6px,#FFF 6px 9px,transparent 9px 12px,#FFF 12px 15px,transparent 15px 20px)}
.dark .mk-banner{background:#333;color:#D9D9D9}.dark .mk-tabs{border-color:#333}.dark .mk-tabs span{color:#A3A3A3}.dark .mk-tabs span.on{color:#FFF;box-shadow:inset 0 -2px 0 #FFF}
.dark .mk-f label{color:#D9D9D9}.dark .mk-box{background:#262626;border-color:#333;color:#FFF}.dark .mk-box.err{border-color:#FF6B6B}.dark .mk-err{color:#FF6B6B}
.dark .mk-btn{background:#FFF;color:#000}.dark .mk-link{color:#D9D9D9}.dark .mk-link a{color:#FFB38F}
.mk-states{background:#F5F4F0;border-radius:32px;padding:24px;display:flex;flex-direction:column;gap:16px}
.mk-states h4{margin:0;font-size:16px;font-weight:700}
.mk-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}.mk-grid.b3{grid-template-columns:repeat(3,minmax(0,1fr))}
.mk-st{display:flex;flex-direction:column;gap:6px;font-family:'Noto Sans TC',sans-serif}
.mk-st .k{font-family:'Bricolage Grotesque','Noto Sans TC',sans-serif;font-size:12px;font-weight:700;color:#C2410C;margin-top:4px}.mk-st .v{font-size:12px;color:#6B6B6B}
.mk-judg{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.mk-judg li{background:#F5F4F0;border-radius:16px;padding:18px 20px;display:flex;flex-direction:column;gap:6px;font-size:14px;line-height:1.7;color:#2B2B2B}
.mk-judg b{font-size:16px;color:#000}
.mk-note{margin:0;font-size:12px;color:#6B6B6B}
/* Email bottom-sheet flow */
.mk-flow{background:#FFEDE3;border-radius:32px;padding:32px;display:flex;align-items:center;gap:20px;flex-wrap:nowrap}
.mk-flow .list{display:flex;flex-direction:column;gap:10px;flex:0 0 200px}
.mk-flow .list span{background:#FFF;border-radius:16px;padding:12px 16px;font-size:14px;font-weight:700}
.mk-flow .list .tag2{padding:4px 12px;align-self:flex-start;background:#C2410C;color:#FFF;font-size:12px;font-weight:700;padding:4px 12px;border-radius:6px;cursor:default}
.mk-arrow{flex:0 0 auto;display:flex;flex-direction:column;align-items:center;gap:4px;font-size:12px;font-weight:700;color:#000}
.mk-arrow svg{width:40px;height:16px}
.mk-dec{flex:0 0 auto;display:flex;flex-direction:column;align-items:center;gap:10px}
.mk-dia{width:96px;height:96px;transform:rotate(45deg);border:2px solid #000;background:#FFF;display:flex;align-items:center;justify-content:center}
.mk-dia span{transform:rotate(-45deg);font-size:13px;font-weight:900;text-align:center;line-height:1.3}
.mk-dec small{margin-top:22px;font-size:12px;color:#2B2B2B;font-weight:700}
.mk-sheetph{padding:14px 0 0;gap:0;justify-content:flex-end;background:#2B2B2B;border-color:#2B2B2B;overflow:hidden}
.mk-sheetph .mk-sb{padding:0 18px;color:#FFF}.mk-sheetph .mk-sb i,.mk-sheetph .mk-sb b{background-color:#FFF}
.mk-sheet{background:#FFF;border-radius:24px 24px 0 0;margin-top:auto;padding:18px 18px 28px;display:flex;flex-direction:column;gap:12px}
.mk-sheet .t{display:flex;align-items:center;gap:10px;font-weight:900;font-size:16px}.mk-sheet .t svg{width:14px;height:14px;color:#6B6B6B}
.mk-sendc{white-space:nowrap;margin-left:auto;background:#F5F4F0;border-radius:999px;padding:4px 10px;font-size:12px;font-weight:700;color:#000}
.mk-result{flex:0 0 180px;background:#000;color:#FFF;border-radius:24px;padding:20px;font-size:15px;font-weight:700;line-height:1.5}
/* keep labels out of the flow so arrows, diamond and phone share one centre line */.mk-flow{padding-bottom:72px}.mk-flow .mk-arrow{position:relative}.mk-flow .mk-arrow em{position:absolute;bottom:100%;left:50%;transform:translateX(-50%);margin-bottom:4px}.mk-flow .mk-dec{position:relative}.mk-flow .mk-dec small{position:absolute;top:100%;left:50%;transform:translateX(-50%);white-space:nowrap}.mk-flow .mk-col{position:relative}.mk-flow .mk-col .mk-cap{position:absolute;top:100%;left:0;right:0;margin-top:12px}
.mk-narrow .mk-flow{flex-direction:column;align-items:stretch;padding-bottom:32px}.mk-narrow .mk-flow .mk-arrow em{transform:translateX(-50%) rotate(-90deg);margin-bottom:10px}.mk-narrow .mk-flow .mk-dec small{position:static;transform:none}.mk-narrow .mk-flow .mk-col .mk-cap{position:static}.mk-narrow .mk-flow .list{flex:none}.mk-narrow .mk-arrow{transform:rotate(90deg);align-self:center;margin:8px 0}.mk-narrow .mk-arrow em{transform:rotate(-90deg)}.mk-narrow .mk-dec,.mk-narrow .mk-result{align-self:center}.mk-narrow .mk-result{flex:none;max-width:280px}.mk-narrow .mk-flow .mk-col{align-self:center}
@media (max-width:760px){.mk-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 12px}.mk-grid.b3,.mk-judg{grid-template-columns:1fr}}
/* language toggle: same look as the home page */.lg{border:0!important;background:#F5F4F0;padding:3px;overflow:visible!important}.lg button{border:0!important;background:transparent!important;border-radius:999px!important;min-height:32px!important;padding:0 12px!important;font:700 12px/1 'Bricolage Grotesque','Noto Sans TC',sans-serif!important;letter-spacing:.04em!important;color:#6B6B6B!important;cursor:pointer}.lg button[aria-pressed="true"]{background:#FFF!important;color:#000!important;box-shadow:0 1px 0 #E6E4DF}
/* results: the before value is smaller so the after value carries the line */.mk-from{font-size:.5em;font-weight:700;color:#A3A3A3;letter-spacing:0}
/* phones: tap a mockup to see it full size */.mk-zoom{display:none;position:fixed;inset:0;z-index:100;background:#FFF;flex-direction:column}.mk-zoom.on{display:flex}.mk-zoom .bar{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 16px;border-bottom:1px solid #E6E4DF;font-size:13px;color:#6B6B6B}.mk-zoom .bar button{flex:none;width:40px;height:40px;border-radius:999px;border:0;background:#F5F4F0;color:#000;font-size:16px;cursor:pointer}.mk-zoom .sc{flex:1;overflow:auto;-webkit-overflow-scrolling:touch;padding:20px}
@media (max-width:760px){.mk-fit{cursor:zoom-in}.mk-fit::after{content:'＋ 點一下放大';display:block;margin-top:8px;font-size:12px;font-weight:700;color:#C2410C}html[lang=en] .mk-fit::after{content:'+ Tap to enlarge'}}
/* iOS Safari: keep text at its set size (no auto text inflation) */html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
/* numbered lists: text line as tall as the 28px number circle, so the first line lines up in every browser */li>span[style*="width: 28px; height: 28px; border-radius: 50%"]+span{line-height:28px}
/* NOVA hi-fi sign-up (self-initiated) */
.nv-tag{display:inline-flex;align-self:flex-start;margin-top:12px;padding:4px 10px;border-radius:6px;background:#F5F4F0;color:#6B6B6B;font-size:12px;font-weight:700;cursor:default}
.nv-shots{display:flex;flex-direction:column;gap:12px}
.nv-shots img{display:block;width:100%;height:auto;cursor:zoom-in}
.nv-row{display:grid;grid-template-columns:2.7fr 1fr 1fr;gap:12px;align-items:end}
.nv-cap{font-size:12px;color:#6B6B6B;margin:0}
.nv-jump{display:inline-block;margin-top:8px;font-size:14px;font-weight:700;color:#C2410C;text-decoration:none}
.nv-jump:hover{text-decoration:underline}
.nv-cards li:last-child{grid-column:1/-1}
@media (max-width:760px){.nv-row{grid-template-columns:1fr 1fr}.nv-row img:first-child{grid-column:1/-1}}

</style>
<script>(function(){/* mockups scale down as one picture (like the old images): on wide screens one shared scale so phones match; on phones each block fits its own width */function fit(){var m=innerWidth<=760,fs=[].slice.call(document.querySelectorAll('.mk-fit')),z=1;fs.forEach(function(f){var i=f.firstElementChild;if(i){i.style.transform='';i.style.width='';i.style.marginRight='';i.style.marginBottom='';}});fs.forEach(function(f){var i=f.firstElementChild;f._z=(i&&i.scrollWidth)?Math.min(1,f.clientWidth/i.scrollWidth):1;if(!f.classList.contains('solo'))z=Math.min(z,f._z);});fs.forEach(function(f){var i=f.firstElementChild;if(!i)return;var k=(m||f.classList.contains('solo'))?f._z:z,w=f.clientWidth/k;i.style.width=w+'px';if(k<1){i.style.transformOrigin='0 0';i.style.transform='scale('+k+')';i.style.marginRight=(-w*(1-k))+'px';i.style.marginBottom=(-i.offsetHeight*(1-k))+'px';}});}addEventListener('resize',fit);addEventListener('load',fit);document.addEventListener('DOMContentLoaded',function(){fit();new MutationObserver(function(){requestAnimationFrame(fit)}).observe(document.body,{childList:true,subtree:true});});if(document.fonts){document.fonts.ready.then(fit);document.fonts.addEventListener('loadingdone',function(){requestAnimationFrame(fit)});}setTimeout(fit,800);})();</script>
<script>(function(){var ov;function en(){return document.documentElement.lang==='en';}
function close(){if(!ov||!ov.classList.contains('on'))return;ov.classList.remove('on');ov.innerHTML='';document.documentElement.style.overflow='';if(ov._from)ov._from.focus&&ov._from.focus();}
function open(f){if(innerWidth>760)return;var i=f.firstElementChild;if(!i)return;if(!ov){ov=document.createElement('div');ov.className='mk-zoom';ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');document.body.appendChild(ov);}
var c=i.cloneNode(true);c.removeAttribute('style');ov.innerHTML='<div class="bar"><span>'+(en()?'Scroll to see the whole mockup':'左右、上下滑動看完整示意圖')+'</span><button type="button" aria-label="'+(en()?'Close':'關閉')+'">✕</button></div><div class="sc"></div>';
var cs=getComputedStyle(f);['fontFamily','color','lineHeight','letterSpacing','fontSize'].forEach(function(k){ov.style[k]=cs[k];});ov.querySelector('.sc').appendChild(c);ov._from=f;ov.classList.add('on');document.documentElement.style.overflow='hidden';var b=ov.querySelector('button');b.onclick=close;b.focus();try{if(window.clarity)clarity('event','mockup_zoom');}catch(e){}}
document.addEventListener('click',function(e){var t=e.target;if(!t.closest||t.closest('a,button,.mk-zoom'))return;var f=t.closest('.mk-fit');if(f)open(f);});
document.addEventListener('keydown',function(e){if(e.key==='Escape')close();});})();</script>
'''

SVG = {
 'user':'<circle cx="8" cy="5.5" r="2.5"/><path d="M3 13.5c.8-2.6 2.8-4 5-4s4.2 1.4 5 4"/>',
 'lock':'<rect x="3.5" y="7" width="9" height="6.5" rx="1.5"/><path d="M5.5 7V5a2.5 2.5 0 0 1 5 0v2"/>',
 'phone':'<rect x="5" y="2" width="6" height="12" rx="1.5"/><path d="M7.5 12h1"/>',
 'mail':'<rect x="2" y="4" width="12" height="8.5" rx="1.5"/><path d="m2.5 5 5.5 4 5.5-4"/>',
 'ticket':'<rect x="2" y="4" width="12" height="8" rx="1.5"/><path d="M6 4v8"/>',
 'eye':'<path d="M2 8s2.2-4 6-4 6 4 6 4-2.2 4-6 4-6-4-6-4z"/><circle cx="8" cy="8" r="1.8"/><path d="M3 13 13 3"/>',
 'chev':'<path d="m4 6 4 4 4-4"/>',
 'check':'<path d="m3.5 8.5 3 3L12.5 5"/>',
 'x':'<path d="M4 4l8 8M12 4l-8 8"/>',
 'arrow':'<path d="M2 8h34M30 3l6 5-6 5"/>',
 'image':'<rect x="2" y="3" width="12" height="10" rx="1.5"/><circle cx="6" cy="6.5" r="1.2"/><path d="m2.5 12 3.5-3.5 3 3 2-2 2.5 2.5"/>',
 'copy':'<rect x="5" y="5" width="8.5" height="8.5" rx="1.5"/><path d="M3 10.5V3.5A1 1 0 0 1 4 2.5h7"/>',
}
def svg(name, vb='0 0 16 16'):
    if name == 'arrow': vb = '0 0 40 16'
    return f'<svg viewBox="{vb}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{SVG[name]}</svg>'

SB = '<div class="mk-sb"><span>9:41</span><i></i><b></b></div>'

def field(label=None, value=None, ph=None, icon=None, state='', hint=None, err=None, end=None):
    box = ''
    if icon: box += svg(icon)
    box += f'<span>{value}</span>' if value is not None else f'<span class="ph">{ph}</span>'
    if end: box += f'<span class="end">{end}</span>'
    out = '<div class="mk-f">'
    if label: out += f'<label>{label}</label>'
    out += f'<div class="mk-box {state}">{box}</div>'
    if hint: out += f'<span class="mk-hint">{hint}</span>'
    if err: out += f'<span class="mk-err">{err}</span>'
    return out + '</div>'

def tabs(a, b, on):  # on = 0 or 1
    return f'<div class="mk-tabs"><span class="{"on" if on==0 else ""}">{a}</span><span class="{"on" if on==1 else ""}">{b}</span></div>'

def btn(t, kind=''): return f'<div class="mk-btn {kind}">{t}</div>'

def phone(inner, cls='', label=''):
    return f'<div class="mk-phone {cls}" role="img" aria-label="{label}">{SB}{inner}</div>'

def col(ph, cap=None):
    return f'<div class="mk-col">{ph}' + (f'<p class="mk-cap">{cap}</p>' if cap else '') + '</div>'

def card(kind, tag, cols):
    return f'<div class="mk-card {kind}"><span class="mk-tag">{tag}</span><div class="mk-phones">{"".join(cols)}</div></div>'

T = {
 'zh': dict(
   before='改版前', after='改版後', orig='原做法', newflow='新增流程',
   banner='活動 Banner 版位', reg='註冊', login='登入', create='建立帳號',
   mob='手機', acc='帳號', user='帳號', pw='密碼', mobile='手機號碼', email='Email', ref='推薦碼（選填）',
   terms='註冊即表示你同意我們的<span class="mk-a">條款</span>', have='已有帳號？<a>登入</a>', noacc='還沒有帳號？<a>註冊</a>',
   ph_user='請輸入帳號', ph_pw='請輸入密碼', ph_mobile='請輸入手機號碼', ph_email='請輸入 Email', optional='選填',
   getcode='取得驗證碼', remember='記住帳號與密碼',
 ),
 'en': dict(
   before='Before', after='After', orig='Before', newflow='New flow',
   banner='Promo banner slot', reg='Sign up', login='Log in', create='Create account',
   mob='Phone', acc='Username', user='Username', pw='Password', mobile='Phone number', email='Email', ref='Referral code (optional)',
   terms='By signing up, you agree to our <span class="mk-a">Terms</span>.', have='Already have an account? <a>Log in</a>', noacc='No account yet? <a>Sign up</a>',
   ph_user='Username', ph_pw='Password', ph_mobile='Phone number', ph_email='Email', optional='optional',
   getcode='Get code', remember='Remember username and password',
 ),
}

def hero(L):
    t = T[L]
    before = phone(
        f'<div class="mk-banner">{t["banner"]}</div>'
        f'<div class="mk-seg"><span>{t["login"]}</span><span class="on">{t["reg"]}</span></div>'
        + field(ph=t['ph_user'], icon='user') + field(ph=t['ph_pw'], icon='lock', end=svg('eye'))
        + field(ph=t['ph_mobile'], icon='phone') + field(ph=t['ph_email'], icon='mail')
        + field(ph=t['ref'].split('（')[0].split(' (')[0], icon='ticket', end=f'（{t["optional"]}）' if L=='zh' else f'({t["optional"]})')
        + f'<p class="mk-small" style="margin:0;text-align:center">{t["terms"]}</p>' + btn(t['reg'], 'dis'),
        label=('改版前的註冊頁：一頁 5 個欄位' if L=='zh' else 'Sign-up before: five fields on one page'))
    def after(on):
        fields = field(ph=t['ph_mobile'], icon='phone') if on == 0 else (field(ph=t['ph_user'], icon='user') + field(ph=t['ph_pw'], icon='lock', end=svg('eye')) + field(ph=t['ph_mobile'], icon='phone'))
        return phone(
            f'<div class="mk-banner">{t["banner"]}</div><div class="mk-dots"><i class="{"on" if on==0 else ""}"></i><i class="{"on" if on==1 else ""}"></i></div>'
            f'<p class="mk-h" style="text-align:center">{t["create"]}</p>' + tabs(t['mob'], t['acc'], on) + fields
            + f'<div class="mk-more">{t["ref"]}{svg("chev")}</div>'
            + f'<p class="mk-small" style="margin:0">{t["terms"]}</p>' + btn(t['reg'], 'dis') + f'<div class="mk-link">{t["have"]}</div>',
            label=('改版後的註冊頁' if L=='zh' else 'Sign-up after'))
    lab = ('BEFORE', 'AFTER')
    return (f'<div style="max-width: 1200px; margin: 0 auto; padding: 0 24px"><div class="mk-fit solo"><div class="mk-fit-in"><div class="mk-stage hero">'
            f'<div class="mk-group"><div class="mk-hlabel">{lab[0]}</div><div class="mk-phones">{col(before)}</div></div>'
            f'<div class="mk-group"><div class="mk-hlabel">{lab[1]}</div><div class="mk-phones">{col(after(0))}{col(after(1))}</div></div>'
            f'</div></div></div>'
            f'<p class="mk-note" style="margin-top:12px">{"示意圖，依實際設計重新繪製，不含品牌素材與公司資料。" if L=="zh" else "Redrawn from the real design, without brand assets or company data."}</p></div>')

def reg_phone(L, on, fields, b='dis', toast=None, banner=False, cls='', label=''):
    t = T[L]
    inner = (f'<div class="mk-toast">{toast}</div>' if toast else '') + (f'<div class="mk-banner">{t["banner"]}</div>' if banner else '')
    inner += f'<p class="mk-h">{t["reg"]}</p>' + tabs(t['mob'], t['acc'], on) + ''.join(fields) + btn(t['reg'], b)
    return phone(inner, cls, label)

def sec02(L):
    t = T[L]; z = L == 'zh'
    b = reg_phone(L, 1, [field(t['user'], 'us', state='err', err='帳號至少 6 個字元' if z else 'At least 6 characters'),
                         field(t['pw'], 'ab', state='err', err='密碼至少 8 碼' if z else 'At least 8 characters'),
                         field(t['mobile'], '0912', state='err', err='手機號碼格式不正確' if z else 'Invalid phone number')], label=t['before'])
    a1 = reg_phone(L, 1, [field(t['user'], 'user8821'), field(t['mobile'], '0912', state='focus', hint='請輸入 10 碼手機號碼' if z else 'Enter a 10-digit number'), field(t['pw'], ph=t['ph_pw'])], label=t['after'])
    a2 = reg_phone(L, 1, [field(t['user'], 'user8821'), field(t['mobile'], '0912', state='err', err='手機號碼格式不正確' if z else 'Invalid phone number'), field(t['pw'], ph=t['ph_pw'])], label=t['after'])
    caps = (['才打到第 4 碼，紅字就出現了。', '正在輸入的欄位只顯示灰色提示。', '離開欄位後，錯誤顯示在該欄位下方。'] if z else
            ['Red text appears by the fourth digit.', 'The field being typed in shows only a grey hint.', 'Errors appear under the field once you leave it.'])
    return f'<div class="mk-fit"><div class="mk-fit-in"><div class="mk-stage" style="padding:0">{card("before", t["before"], [col(b, caps[0])])}{card("after", t["after"], [col(a1, caps[1]), col(a2, caps[2])])}</div></div></div>'

def login(L):
    t = T[L]; z = L == 'zh'
    pin = lambda n, top: f'<span class="mk-pin" style="top:{top}px">{n}</span>'
    reg = phone(f'<p class="mk-h">{t["reg"]}</p>' + tabs(t['mob'], t['acc'], 1)
                + field(t['user'], ph=t['ph_user']) + field(t['pw'], ph=t['ph_pw'], end=svg('eye'))
                + field(t['mobile'], '0912345678') + field('推薦碼' if z else 'Referral code', 'A1B2C3')
                + btn(t['reg'], 'dis') + pin(1, 318), label=t['reg'])
    log = phone(f'<p class="mk-h">{t["login"]}</p>' + tabs(t['mob'], t['acc'], 1)
                + field(t['user'], 'user8821') + field(t['pw'], '••••••••', end=svg('eye'))
                + f'<div class="mk-chk"><i>{svg("check")}</i>{t["remember"]}</div>' + btn(t['login']) + f'<div class="mk-link">{t["noacc"]}</div>'
                + pin(2, 96) + pin(3, 300), label=t['login'])
    caps = (['註冊：從手機切到帳號 Tab', '登入：帳號 Tab'] if z else ['Sign-up: switched from Phone to Username', 'Log-in: Username tab'])
    notes = ([('註冊：共用欄位跟著走', '目標是盡快完成。從手機切到帳號 Tab，已填的手機和推薦碼會帶過去、不清空。'),
              ('登入：兩個 Tab 各記各的', '手機和帳號是不同憑證，各自記住、互不覆蓋。'),
              ('記住帳號與密碼', '取代語意模糊的「記住我」，文案和實際行為一致；取消勾選就立即清除，不用送出表單。')] if z else
             [('Sign-up: shared fields carry over', 'The goal is to finish fast. Switch from Phone to Username and the phone number and referral code you typed come along.'),
              ('Log-in: each tab remembers its own', 'Phone and username are different credentials, each remembered on its own.'),
              ('Remember username and password', 'Replaces the vague "Remember me" so the label matches what it does; untick it and the saved details are cleared at once, no submit needed.')])
    ol = '<ol class="mk-notes">' + ''.join(f'<li><span class="mk-pin">{n}</span><span><b>{a}</b>{b}</span></li>' for n, (a, b) in enumerate(notes, 1)) + '</ol>'
    return (f'<div class="mk-fit"><div class="mk-fit-in"><div class="mk-card after"><span class="mk-tag">{t["after"]}</span>'
            f'<div class="mk-pair"><div class="mk-phones">{col(reg, caps[0])}{col(log, caps[1])}</div>{ol}</div></div></div></div>')

def sec03(L):
    t = T[L]; z = L == 'zh'
    dup_u = '此帳號已被使用' if z else 'Username already taken'
    dup_m = '此手機號碼已註冊' if z else 'Phone number already registered'
    f = lambda u: [field(t['user'], u), field(t['pw'], '••••••••'), field(t['mobile'], '0912345678')]
    b1 = reg_phone(L, 1, f('user8821'), b='', toast=dup_u, label=t['orig'])
    b2 = reg_phone(L, 1, f('user8822'), b='', toast=dup_m, label=t['orig'])
    a = reg_phone(L, 1, [field(t['user'], 'user8821', state='err', err=dup_u), field(t['pw'], '••••••••'), field(t['mobile'], '0912345678', state='err', err=dup_m)], b='', label=t['after'])
    caps = (['只看到帳號重複。', '改好帳號再送一次，才知道手機也重複。', '一次送出就看到兩個要改的欄位。'] if z else
            ['Only the username clash shows.', 'Fix it, submit again, and only then learn the number is taken too.', 'One submit shows both fields to fix.'])
    return f'<div class="mk-fit"><div class="mk-fit-in"><div class="mk-stage" style="padding:0">{card("before", t["orig"], [col(b1, caps[0]), col(b2, caps[1])])}{card("after", t["after"], [col(a, caps[2])])}</div></div></div>'

def sec04(L):
    t = T[L]; z = L == 'zh'
    pin = lambda n, top: f'<span class="mk-pin" style="top:{top}px">{n}</span>'
    otp = phone(f'<p class="mk-h">{"輸入驗證碼" if z else "Enter the code"}</p><p class="mk-small" style="margin:0">{"已傳送簡訊到 0912 *** 678" if z else "Sent by SMS to 0912 *** 678"}</p>'
                '<div class="mk-otp"><span>4</span><span>8</span><span>2</span><span class="focus"></span><span></span><span></span></div>'
                f'<p class="mk-small" style="margin:0">{"60 秒後可重新傳送" if z else "Resend in 60 s"}</p>' + btn('確認' if z else 'Confirm') + pin(1, 54), label='OTP')
    save = '保存帳密' if z else 'Save credentials'
    body = (f'<div class="mk-ok">{svg("check")}</div><p class="mk-h">{"註冊成功" if z else "You are in"}</p>'
            f'<p class="mk-small" style="margin:0">{"系統已為你建立帳號與密碼，請先保存。" if z else "We created a username and password for you. Save them first."}</p>'
            f'<div class="mk-cred cp"><div class="rows"><div><span>{t["user"]}</span><b>user8821</b></div><div><span>{t["pw"]}</span><b>k7Pm2xQa</b></div></div><span class="cpb">{svg("copy")}</span></div>' + btn(save))
    ok = phone(body + pin(2, 200), label='Success')
    opts = [('mail', '寄到 Email' if z else 'Send to email'), ('image', '存成圖片' if z else 'Save as image'), ('copy', '複製帳密' if z else 'Copy both')]
    sheet = (f'<div class="mk-dim"></div><div class="mk-bs"><div class="hd"><span>{save}</span>{svg("x")}</div>'
             + ''.join(f'<div class="op">{svg(i)}{l}</div>' for i, l in opts) + '</div>')
    bs = phone(body + sheet + pin(3, 440), cls='clip', label='Bottom sheet')
    caps = (['輸入 6 位數驗證碼。', '註冊成功，先保存帳密。', '點「保存帳密」，用 Bottom Sheet 選保存方式。'] if z else
            ['Enter the 6-digit code.', 'Signed up: save the credentials first.', 'Tap "Save credentials" to pick a way in a bottom sheet.'])
    notes = ([('只填手機，先驗證', '手機註冊只要一個欄位，簡訊驗證通過才建立帳號。'),
              ('系統產生帳密，旁邊一鍵複製', '帳號和密碼由系統產生，排除 O／0、I／l／1 等容易看錯的字元。因為數據支持，帳密旁再加一個複製按鈕，一次複製兩項：上線後約一半用戶會用它。'),
              ('一個按鈕，三種保存方式', '「保存帳密」點了才用 Bottom Sheet 列出寄到 Email、存成圖片、複製帳密。')] if z else
             [('Phone only, verified first', 'Phone sign-up needs one field; the account is created once the SMS code checks out.'),
              ('Generated credentials, one-tap copy', 'The system creates the username and password, leaving out look-alikes such as O/0 and I/l/1. Backed by data, a copy button sits right beside them and copies both at once: about half of users used it after launch.'),
              ('One button, three ways to save', 'Tapping "Save credentials" opens a bottom sheet with email, image and copy.')])
    # each note sits under its own phone, in place of a caption
    under = lambda ph, n: f'<div class="mk-col">{ph}<ol class="mk-notes"><li><span class="mk-pin">{n}</span><span><b>{notes[n-1][0]}</b>{notes[n-1][1]}</span></li></ol></div>'
    return (f'<div class="mk-fit"><div class="mk-fit-in"><div class="mk-card after"><span class="mk-tag">{t["newflow"]}</span>'
            f'<div class="mk-phones">{under(otp, 1)}{under(ok, 2)}{under(bs, 3)}</div></div></div></div>')

def email_flow(L):
    z = L == 'zh'
    items = ['帳戶資訊', '安全等級', '推薦好友', '優惠申請', '重新驗證'] if z else ['Account info', 'Security level', 'Refer a friend', 'Promo claim', 'Re-verification']
    sheet = (f'<div class="mk-phone mk-sheetph" role="img" aria-label="{"補填 Email 的 Bottom Sheet" if z else "Bottom sheet to add an email"}">{SB}<div class="mk-sheet">'
             f'<div class="t">{svg("x")}{"再完成一個步驟" if z else "One more step"}</div><div style="font-size:13px;font-weight:700">{"驗證你的 Email" if z else "Verify your email"}</div>'
             + field(ph='請輸入 Email' if z else 'Enter your email') + field(ph='驗證碼' if z else 'Code', end=f'<span class="mk-sendc">{"傳送驗證碼" if z else "Send code"}</span>')
             + btn('驗證 Email' if z else 'Verify email') + '</div></div>')
    cap = '補填 Email + OTP 驗證' if z else 'Add an email + OTP'
    arrow = lambda txt='': f'<div class="mk-arrow"><em style="font-style:normal">{txt}</em>{svg("arrow")}</div>'
    return (f'<div class="mk-fit"><div class="mk-fit-in"><div class="mk-flow">'
            f'<div class="list"><span class="tag2">{"受影響的 5 個畫面" if z else "5 affected screens"}</span>' + ''.join(f'<span>{i}</span>' for i in items) + '</div>'
            + arrow() + f'<div class="mk-dec"><div class="mk-dia"><span>{"沒有 Email？" if z else "No email?"}</span></div><small>{"否：直接進入" if z else "No: go straight in"}</small></div>'
            + arrow('是' if z else 'Yes') + f'<div class="mk-col">{sheet}<p class="mk-cap" style="text-align:center;font-weight:700">{cap}</p></div>'
            + arrow() + f'<div class="mk-result">{"Email 存為已驗證，繼續原本的流程" if z else "Email saved as verified; the original flow continues"}</div>'
            f'</div><p class="mk-note" style="margin-top:12px">{"示意圖，依實際設計重新繪製，不含品牌素材與公司資料。" if z else "Redrawn from the real design, without brand assets or company data."}</p></div></div>')

def sec05(L):
    t = T[L]; z = L == 'zh'
    H2 = "font-family: 'Noto Sans TC', sans-serif; font-size: 32px; font-weight: 900"
    if z:
        title = '設計系統裡的視覺判斷'
        lead = '品牌已經有設計系統，元件長什麼樣是系統決定的；新畫面怎麼設計是我的工作：元件怎麼組合、誰最突出，以及系統沒有現成答案時怎麼延伸。'
        judg = [('資訊層級', '手機 Tab 放在第一個並設為預設，一頁只有一個主要按鈕，讓「只填手機」一眼就是最短的路。'),
                ('什麼要收合', '推薦碼收合成選填的展開項，不再和必填欄位並排，避免新用戶以為每格都要填。'),
                ('系統沒有時怎麼延伸', '補填 Email 沒有現成元件，我用 Bottom Sheet 疊在原本畫面上，填完就回到原流程，不用跳頁。'),
                ('同一元件，不同情境的規則', '註冊和登入用同一個 Tab 元件，但切換時要不要保留已填的資料，規則刻意不同。')]
        st = [('Default', '尚未輸入'), ('Focus', '輸入中，顯示提示'), ('Error', '離開欄位後格式錯誤'), ('Filled', '已填寫')]
        bt = [('Disabled', '必填未完成'), ('Primary', '必填都有效時立即可按'), ('Secondary', '次要動作')]
        h_field, h_btn, h_mode = '手機號碼欄位', '按鈕', '淺色／深色模式'
        modecap = ('淺色模式', '深色模式')
    else:
        title = 'Visual judgement inside a design system'
        lead = 'The brand already had a design system, so what each component looks like was decided. Designing the new screens was my job: how the pieces combine, what stands out, and how to extend the system where it had no ready answer.'
        judg = [('Hierarchy', 'The Phone tab comes first and is the default, and each page has one primary button, so "just a phone number" reads as the shortest path.'),
                ('What to collapse', 'The referral code folds into an optional expander instead of sitting beside the required fields, so new users don\'t think every box is mandatory.'),
                ('Extending the system', 'There was no component for adding a missing email, so I used a bottom sheet over the current screen: fill it in and you are back in the original flow.'),
                ('One component, different rules', 'Sign-up and log-in share the same tab component, but whether switching keeps what you typed is deliberately different.')]
        st = [('Default', 'Empty'), ('Focus', 'Typing, hint shown'), ('Error', 'Invalid after leaving'), ('Filled', 'Filled in')]
        bt = [('Disabled', 'Required fields missing'), ('Primary', 'Enabled once all required fields are valid'), ('Secondary', 'Secondary action')]
        h_field, h_btn, h_mode = 'Phone number field', 'Buttons', 'Light / dark mode'
        modecap = ('Light mode', 'Dark mode')
    lab = t['mobile']
    fs = [field(lab, ph=t['ph_mobile']), field(lab, '0912', state='focus', hint='請輸入 10 碼手機號碼' if z else 'Enter a 10-digit number'),
          field(lab, '0912', state='err', err='手機號碼格式不正確' if z else 'Invalid phone number'), field(lab, '0912345678')]
    row = lambda c, k, v: f'<div class="mk-row"><div class="cmp">{c}</div><div class="lb"><span class="k">{k}</span><span class="v">{v}</span></div></div>'
    states = ''.join(row(f, k, v) for f, (k, v) in zip(fs, st))
    bs = [btn(t['reg'], 'dis'), btn(t['reg']), btn(t['reg'], 'sec')]
    btns = ''.join(row(b, k, v) for b, (k, v) in zip(bs, bt))
    def mode(cls):
        return phone(f'<div class="mk-banner">{t["banner"]}</div><p class="mk-h">{t["reg"]}</p>' + tabs(t['mob'], t['acc'], 0)
                     + field(lab, '0912', state='err', err='手機號碼格式不正確' if z else 'Invalid phone number') + btn(t['getcode']) + f'<div class="mk-link">{t["have"]}</div>', cls + ' short', label=modecap[0 if cls == '' else 1])
    return (f'<section style="max-width: 1200px; margin: 0 auto; padding: 112px 24px 0; display: flex; flex-direction: column; gap: 32px">'
            f'<div style="display: flex; flex-direction: column; gap: 12px"><h2 style="margin: 0; {H2}">{title}</h2><p style="margin: 0; max-width: 760px">{lead}</p></div>'
            '<ul class="mk-judg">' + ''.join(f'<li><b>{a}</b>{b}</li>' for a, b in judg) + '</ul>'
            f'<div class="mk-fit solo"><div class="mk-fit-in"><div class="mk-spec"><div class="sc"><h4>{h_field}</h4>{states}</div><div class="sc"><h4>{h_btn}</h4>{btns}</div></div></div></div>'
            '</section>\n\n')

# ---------- inject ----------
src = subprocess.run(['git', '-C', REPO, 'show', '9132219:work01.html'], capture_output=True, text=True, check=True).stdout
s = src
s = s.replace('</head>', CSS + '</head>', 1)
en_at = s.index('<sc-if value="{{isEn}}"')
def lang_of(pos): return 'en' if pos > en_at else 'zh'

# hero
for m in list(re.finditer(r'<div style="max-width: 1200px; margin: 0 auto; padding: 0 24px"><img src="img/18d2d9336b790d6cdfe05d408da5dc21\.png"[^\n]*</div>', s))[::-1]:
    s = s[:m.start()] + hero(lang_of(m.start())) + s[m.end():]
    en_at = s.index('<sc-if value="{{isEn}}"')

def after_article(anchor, block_fn, remove_img=None):
    global s, en_at
    for pos in [m.start() for m in re.finditer(re.escape(anchor), s)][::-1]:
        L = lang_of(pos)
        end = s.index('</article>', pos)
        seg = s[pos:end]
        if remove_img:
            seg = re.sub(r'\n?<img src="img/(' + remove_img + r')\.png"[^>]*>', '', seg)
        col_end = seg.rfind('</div>')
        seg = seg[:col_end] + block_fn(L) + '\n' + seg[col_end:]
        s = s[:pos] + seg + s[end:]
        en_at = s.index('<sc-if value="{{isEn}}"')

after_article('移除 Email：先列出所有受影響的畫面', email_flow, '9bb146914baf8891f67193afe948bf07|867be16b9af6ad2f34ea15d068e9a114')
after_article('Removing Email: map every affected screen first', email_flow, '9bb146914baf8891f67193afe948bf07|867be16b9af6ad2f34ea15d068e9a114')
after_article('「沿用原本規則」不是規格</h3>', sec02)
after_article('"Keep the existing rules" is not a spec</h3>', sec02)
s = re.sub(r'<p style="margin: 0; font-size: 16px; color: #2B2B2B">這次也一併修正了「記住我」[^<]*</p>\n', '', s)
s = re.sub(r'<p style="margin: 0; font-size: 16px; color: #2B2B2B">We also fixed "Remember me"[^<]*</p>\n', '', s)
for h in ['同一個 Tab 元件，兩套切換邏輯</h3>', 'One tab component, two behaviors</h3>']:
    i = s.index(h); j = s.index('</article>', i)
    s = s[:i] + re.sub(r'<div style="display: flex; flex-wrap: wrap; gap: 16px">\n(<div style="flex: 1 1 240px;[^\n]*</div>\n){2}</div>\n', '', s[i:j], count=1) + s[j:]
en_at = s.index('<sc-if value="{{isEn}}"')
after_article('同一個 Tab 元件，兩套切換邏輯</h3>', login)
after_article('One tab component, two behaviors</h3>', login)
after_article('三個品牌，一路收斂</h3>', lambda L: sec03(L) + sec04(L))
after_article('Three brands, converging</h3>', lambda L: sec03(L) + sec04(L))

marker = '<section style="background: #000000; color: #FFFFFF; margin-top: 112px'
for pos in [m.start() for m in re.finditer(re.escape(marker), s)][::-1]:
    s = s[:pos] + sec05(lang_of(pos)) + s[pos:]
    en_at = s.index('<sc-if value="{{isEn}}"')

# same word as the mockups: 帳號, not 用戶名
assert s.count('5 個欄位一次攤開：用戶名、密碼') == 1
s = s.replace('5 個欄位一次攤開：用戶名、密碼', '5 個欄位一次攤開：帳號、密碼')
# sprint figure as a range; before values smaller in the results row
assert s.count('>33% → 91%<') == 2
s = s.replace('>33% → 91%<', '>22–33% → 91%<')
for a, b in [('1.36', '1.11'), ('22–33%', '91%')]:
    assert s.count(f'>{a} → {b}<') == 2
    s = s.replace(f'>{a} → {b}<', f'><span class="mk-from">{a} →</span> {b}<')
# share preview uses the new cover
s = s.replace('https://fifilee-design.com/img/5a12622855edc63d02846815d123024b.png', 'https://fifilee-design.com/img/case01-cover-zh.png')
NOVA_T = {"zh": {"h": "延伸練習：同一份規格，做成完整的註冊頁", "tag": "自主練習・非上線畫面", "p": "Banner 規格是我訂的，但當時的視覺由品牌團隊製作。為了練習從規格到成品的整段工作，我虛構了品牌 NOVA，用同一份版位規格，自己完成新會員迎賓的 Banner 與註冊頁：桌機、手機各一套，Light 與 Dark 都有。畫面中的禮物盒由 AI 生成，版位、構圖、配色分工與文字層級由我決定並驗收。", "alt": ["NOVA 註冊頁，桌機 Light", "NOVA 註冊頁，桌機 Dark", "NOVA 註冊頁，手機 Light", "NOVA 註冊頁，手機 Dark"], "cap": "點圖可放大。品牌 NOVA 為虛構。", "cards": [["配色分工", "藍色只留給能點的地方（按鈕、Tab、連結），沿用產品主色；紫色負責品牌，和藍色是鄰近色，同畫面不打架又分得出主次；金色代表獎勵，用在緞帶、星星和標籤邊框。Light 背景從淺藍漸變到淡紫，把介面的藍接到品牌的紫。"], ["規格怎麼落實", "文字只放在安全區，避開頂部 40px 的關閉按鈕和底部的輪播點；主體下緣用漸層淡出，不硬切；Light、Dark 各一套，桌機和手機各自構圖。"], ["對比度檢查", "主標在 Light 背景上 12.7:1、標籤白字 7.0:1，都達到 WCAG AA。表單主色藍配白字只有 2.7:1，未達 4.5:1，建議調深到 #0077CC（4.7:1）。"]], "jump": "另有一組高擬真註冊頁定稿（延伸練習）↓"}, "en": {"h": "Side study: the same spec, taken to a finished sign-up page", "tag": "Self-initiated · not a shipped screen", "p": "I wrote the banner spec, but the brand team made the visuals at the time. To practise the whole path from spec to finished screen, I invented a brand, NOVA, and used the same slot spec to design a new-member welcome banner and sign-up page myself: desktop and phone, each in light and dark. The gift box is AI-generated; the layout, composition, colour roles and type hierarchy are my decisions, and I checked the result.", "alt": ["NOVA sign-up page, desktop light", "NOVA sign-up page, desktop dark", "NOVA sign-up page, phone light", "NOVA sign-up page, phone dark"], "cap": "Click an image to enlarge. NOVA is a fictional brand.", "cards": [["Colour roles", "Blue is kept for what you can tap (buttons, tabs, links) and stays the product colour. Violet carries the brand: it sits next to blue on the wheel, so the two live together but still read as primary and secondary. Gold means reward: the ribbon, stars and tag border. The light background shifts from pale blue to lilac, bridging the interface blue and the brand violet."], ["Spec, applied", "Text stays inside the safe area, clear of the close button in the top 40px and the carousel dots at the bottom. The subject fades out at the bottom instead of a hard cut. Light and dark each get their own set, with separate desktop and phone layouts."], ["Contrast check", "The headline on the light background is 12.7:1 and white on the tag is 7.0:1, both WCAG AA. White on the form blue is only 2.7:1, short of 4.5:1, so I suggested darkening it to #0077CC (4.7:1)."]], "jump": "Also: a polished hi-fi sign-up page (side study) ↓"}}
def nova(L):
    t = NOVA_T[L]
    f = ['img/nova-desktop-light.webp', 'img/nova-desktop-dark.webp', 'img/nova-phone-light.webp', 'img/nova-phone-dark.webp']
    wh = [(1600, 1280), (1600, 1280), (750, 1624), (750, 1624)]
    im = lambda i: f'<img src="{f[i]}" alt="{t["alt"][i]}" width="{wh[i][0]}" height="{wh[i][1]}" loading="lazy" onClick="{{{{openZoom}}}}">'
    hfont = "'Noto Sans TC', sans-serif; font-size: 32px; font-weight: 900" if L == 'zh' else "'Bricolage Grotesque', 'Noto Sans TC', sans-serif; font-size: 32px; font-weight: 800"
    cards = ''.join(f'<li><b>{a}</b>{b}</li>' for a, b in t['cards'])
    return ('\n<section id="hifi" style="max-width: 1200px; margin: 0 auto; padding: 112px 24px 0; display: flex; flex-wrap: wrap; gap: 48px">\n'
            f'<div style="flex: 1 1 260px; display: flex; flex-direction: column; gap: 4px"><h2 style="margin: 0; font-family: {hfont}">{t["h"]}</h2><span class="nv-tag">{t["tag"]}</span></div>\n'
            '<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 24px">\n'
            f'<p style="margin: 0">{t["p"]}</p>\n'
            f'<div class="nv-shots">{im(0)}<div class="nv-row">{im(1)}{im(2)}{im(3)}</div><p class="nv-cap">{t["cap"]}</p></div>\n'
            f'<ul class="mk-judg nv-cards">{cards}</ul>\n</div>\n</section>\n')

# NOVA section right after the banner-spec section, and a jump link under the hero
for L, alt in [('zh', '註冊流程 Banner 規格示意：三種版位尺寸與安全區'), ('en', 'Sign-up banner spec: three slot sizes and safe areas')]:
    assert s.count(f'alt="{alt}"') == 1
    i = s.index(f'alt="{alt}"'); j = s.index('</section>', i) + len('</section>')
    s = s[:j] + '\n' + nova(L) + s[j:]
for note, L in [('示意圖，依實際設計重新繪製，不含品牌素材與公司資料。', 'zh'), ('Redrawn from the real design, without brand assets or company data.', 'en')]:
    h = s.index('mk-stage hero', s.index('<sc-if value="{{is' + ('Zh' if L == 'zh' else 'En') + '}}"'))
    a = f'<p class="mk-note" style="margin-top:12px">{note}</p>'
    i = s.index(a, h) + len(a)
    s = s[:i] + f'<a class="nv-jump" href="#hifi">{NOVA_T[L]["jump"]}</a>' + s[i:]
# portfolio tracking (shared with the other portfolio pages, see tools/track)
_snip = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'track', 'pf-track.html'), encoding='utf-8').read().strip()
s = re.sub(r'\n?<script id="pf-track">.*?</script>', '', s, flags=re.S)
assert s.count('</body>') == 1
s = s.replace('</body>', _snip + '\n</body>')
assert '{{' not in re.sub(r'\{\{[a-zA-Z0-9_. ]+\}\}', '', s), 'stray braces'
open(f'{REPO}/work01.html', 'w', encoding='utf-8').write(s)
print('ok', len(src), '->', len(s), 'imgs left:', s.count('18d2d9336b'), s.count('9bb146914b'), s.count('867be16b9a'))
