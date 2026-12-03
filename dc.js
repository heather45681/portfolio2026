// Minimal runtime for the portfolio templates: {{holes}}, <sc-if>, onClick bindings.
(function(){
  function esc(v){return String(v).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
  function get(vals,expr){
    expr=expr.trim();
    if(expr==='true')return true; if(expr==='false')return false;
    return expr.split('.').reduce(function(o,k){return o==null?undefined:o[k];},vals);
  }
  window.DCLogic=function(props){this.props=props||{};this.state={};};
  DCLogic.prototype.setState=function(s){this.state=Object.assign({},this.state,s);DC.render(this);};
  window.DC={
    mount:function(C){try{var q=new URLSearchParams(location.search).get('lang');if(q==='en'||q==='zh')localStorage.setItem('fifi-lang',q);}catch(e){}var c=new C({});DC.inst=c;DC.render(c);if(location.hash){var t=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(t)setTimeout(function(){t.scrollIntoView();},50);}},
    render:function(c){
      var vals=c.renderVals(), tpl=document.getElementById('tpl').innerHTML, fns={}, n=0;
      var html=tpl.replace(/\son([a-zA-Z]+)="\{\{([^}]+)\}\}"/gi,function(m,ev,ex){var k='f'+(n++);fns[k]={ev:ev.toLowerCase(),fn:get(vals,ex)};return ' data-dcev="'+k+'"';})
        .replace(/\{\{([^}]+)\}\}/g,function(m,ex){var v=get(vals,ex);return v==null?'':esc(v);});
      var app=document.getElementById('app'), y=window.scrollY;
      var box=document.createElement('div'); box.innerHTML=html;
      var ifs; while((ifs=box.querySelectorAll('sc-if')).length){
        var el=ifs[0], v=el.getAttribute('value');
        if(v==='true'){while(el.firstChild)el.parentNode.insertBefore(el.firstChild,el);} el.remove();
      }
      // links and images whose address comes from state are written as data-href / data-src in the template,
      // so crawlers reading the raw <template> never see "{{...}}" as a URL (it showed up as a 404 in Search Console)
      box.querySelectorAll('[data-href]').forEach(function(el){el.setAttribute('href',el.getAttribute('data-href'));el.removeAttribute('data-href');});
      box.querySelectorAll('[data-src]').forEach(function(el){el.setAttribute('src',el.getAttribute('data-src'));el.removeAttribute('data-src');});
      box.querySelectorAll('[data-dcev]').forEach(function(el){var f=fns[el.getAttribute('data-dcev')];el.removeAttribute('data-dcev');if(typeof f.fn==='function')el.addEventListener(f.ev,f.fn);});
      app.replaceChildren.apply(app,Array.prototype.slice.call(box.childNodes));
      window.scrollTo(0,y);
      try{var en=c.state.lang==='en',m=document.querySelector('meta[name=dc-title]');if(m)document.title=m.getAttribute(en?'data-en':'data-zh');document.documentElement.lang=en?'en':'zh-Hant';}catch(e){}
    }
  };
})();
