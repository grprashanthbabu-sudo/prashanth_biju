(function(){
'use strict';
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var pages=$$('.page'),idx=0,KEY='atelier.v1',mem={};
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function lsGet(){try{return localStorage.getItem(KEY)}catch(e){return mem[KEY]||null}}
function lsSet(v){try{localStorage.setItem(KEY,v)}catch(e){mem[KEY]=v}}
var S={last:null,done:{},bm:{},seen:{},quiz:{},assess:{best:0,last:null},set:{keys:true,nativeHE:false}};
try{var raw=lsGet();if(raw){var o=JSON.parse(raw);for(var k in o)S[k]=o[k];}}catch(e){}
function save(){lsSet(JSON.stringify(S))}
window.__atelier={S:S,go:function(i){go(i)},pages:pages};
function toast(m){var t=$('#toast');t.textContent=m;t.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(function(){t.classList.remove('on')},1700)}
function chBounds(i){var c=pages[i].dataset.ch,a=i,b=i;while(a>0&&pages[a-1].dataset.ch===c)a--;while(b<pages.length-1&&pages[b+1].dataset.ch===c)b++;return[a,b]}
function chLabel(p){var c=p.dataset.ch;return c==='0'?'Start here':(/^\d+$/.test(c)?'Module '+c:(/^P\d/.test(c)?'Project '+c:'Study Center'))}
function pct(){var n=0;for(var k in S.done)if(S.done[k])n++;return Math.round(100*n/pages.length)}
function updProg(){var p=pct();$('#progbar').style.width=p+'%';$('#rpb').style.width=p+'%';$('#progtxt').textContent=p+'%';$('#prog').setAttribute('aria-valuenow',p)}
function clearHL(){$$('mark.hl').forEach(function(m){var t=document.createTextNode(m.textContent);m.parentNode.replaceChild(t,m);t.parentNode.normalize()})}
function go(i,term){
  i=Math.max(0,Math.min(pages.length-1,i));clearHL();
  pages[idx].classList.remove('active');idx=i;var p=pages[idx];p.classList.add('active');
  $('#main').scrollTop=0;S.last=p.id;S.seen[p.id]=1;save();
  $('#loc').textContent=chLabel(p)+' · '+p.dataset.chtitle+' — page '+p.dataset.k+'/'+p.dataset.of;
  $('#pager').innerHTML='Page <b>'+(idx+1)+'</b> of <b>'+pages.length+'</b><br><span>'+esc(p.dataset.title)+'</span>';
  $('#btn-prev').disabled=idx===0;$('#btn-next').disabled=idx===pages.length-1;
  var bm=!!S.bm[p.id];$('#btn-bm').setAttribute('aria-pressed',bm);$('#btn-bm').innerHTML=bm?'&#9733;':'&#9734;';
  $('#chk-done').checked=!!S.done[p.id];
  try{history.replaceState(null,'','#'+p.id)}catch(e){}
  renderWidgets(p);markDrawer();updProg();
  var h=$('h2',p);if(h)h.focus({preventScroll:true});
  if(term)highlight(p,term);
}
function highlight(p,term){
  var ws=term.toLowerCase().split(/\s+/).filter(Boolean);if(!ws.length)return;
  var walker=document.createTreeWalker($('.pbody',p),NodeFilter.SHOW_TEXT,{acceptNode:function(n){var t=n.parentNode.tagName;return(t==='SCRIPT'||t==='STYLE')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT}});
  var nodes=[],n;while(n=walker.nextNode())nodes.push(n);var first=null;
  nodes.forEach(function(t){var low=t.nodeValue.toLowerCase();for(var w=0;w<ws.length;w++){var at=low.indexOf(ws[w]);if(at>=0){var r=t.splitText(at);r.splitText(ws[w].length);var m=document.createElement('mark');m.className='hl';r.parentNode.replaceChild(m,r);m.appendChild(r);if(!first)first=m;var det=m.closest('details');while(det){det.open=true;det=det.parentNode&&det.parentNode.closest?det.parentNode.closest('details'):null}break}}});
  if(first)first.scrollIntoView({block:'center'});
}
/* drawer */
var drawer=$('#drawer'),scrim=$('#scrim');
function buildDrawer(){
  var h='<h3>Bookmarks</h3><div id="bmlist"></div>',lastPart='',chs=[],seen={};
  pages.forEach(function(p,i){var c=p.dataset.ch;if(!seen[c]){seen[c]=1;chs.push(i)}});
  chs.forEach(function(i){var p=pages[i],c=p.dataset.ch;if(p.dataset.part!==lastPart){lastPart=p.dataset.part;h+='<h3>'+esc(lastPart||'Welcome')+'</h3>'}
    var b=chBounds(i);h+='<button type="button" class="chb" data-ch="'+c+'" aria-expanded="false"><span>'+esc(chLabel(p).replace('Module ','').replace('Project ','')+(/^\d+$/.test(c)?'. ':': ')+p.dataset.chtitle)+'</span><span class="cnt" data-ch="'+c+'"></span></button><div class="pgs" data-ch="'+c+'">';
    for(var j=b[0];j<=b[1];j++)h+='<button type="button" class="pgb" data-i="'+j+'"><span class="ck" data-i="'+j+'"></span><span>'+esc(pages[j].dataset.title)+'</span></button>';h+='</div>'});
  drawer.innerHTML=h;
  drawer.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
    if(b.classList.contains('chb')){var g=$('.pgs[data-ch="'+b.dataset.ch+'"]',drawer),o=g.classList.toggle('open');b.setAttribute('aria-expanded',o);return}
    if(b.dataset.i!=null){go(+b.dataset.i);closeDrawer()}});
}
function markDrawer(){
  $$('.pgb',drawer).forEach(function(b){var i=+b.dataset.i;b.classList.toggle('cur',i===idx);$('.ck',b).textContent=S.done[pages[i].id]?'✓':'·'});
  var cc=pages[idx].dataset.ch;$$('.chb',drawer).forEach(function(b){b.classList.toggle('cur',b.dataset.ch===cc)});
  var tot={},dn={};pages.forEach(function(p){var c=p.dataset.ch;tot[c]=(tot[c]||0)+1;if(S.done[p.id])dn[c]=(dn[c]||0)+1});
  $$('.cnt',drawer).forEach(function(s){s.textContent=(dn[s.dataset.ch]||0)+'/'+tot[s.dataset.ch]});
  var bl='';pages.forEach(function(p,i){if(S.bm[p.id])bl+='<button type="button" class="pgb" data-i="'+i+'"><span class="ck">★</span><span>'+esc(p.dataset.title)+'</span></button>'});
  $('#bmlist',drawer).innerHTML=bl||'<p class="muted" style="margin:4px 8px;font-size:.85rem">No bookmarks yet. Press the star or B.</p>';
}
function openDrawer(){drawer.classList.add('open');scrim.classList.add('on');$('#btn-menu').setAttribute('aria-expanded','true');
  var cur=$$('.chb',drawer).filter(function(b){return b.dataset.ch===pages[idx].dataset.ch})[0];if(cur){var g=$('.pgs[data-ch="'+cur.dataset.ch+'"]',drawer);g.classList.add('open');cur.setAttribute('aria-expanded','true');cur.scrollIntoView({block:'center'});cur.focus()}}
function closeDrawer(){drawer.classList.remove('open');scrim.classList.remove('on');$('#btn-menu').setAttribute('aria-expanded','false')}
$('#btn-menu').addEventListener('click',function(){drawer.classList.contains('open')?closeDrawer():openDrawer()});scrim.addEventListener('click',closeDrawer);
/* modal */
var modal=$('#modal'),mbox=$('#mbox'),lastFocus=null;
function openModal(h,focus){lastFocus=document.activeElement;mbox.innerHTML=h;modal.hidden=false;var f=focus?$(focus,mbox):$('button,input,[tabindex]',mbox);if(f)f.focus()}
function closeModal(){if(modal.hidden)return;modal.hidden=true;mbox.innerHTML='';if(lastFocus&&lastFocus.focus)lastFocus.focus()}
modal.addEventListener('mousedown',function(e){if(e.target===modal)closeModal()});
function helpModal(){
  var k=[['→ / Page Down','Next page'],['← / Page Up','Previous page'],['Home','First page of this chapter'],['End','Last page of this chapter'],['Esc','Close dialog or chapter panel'],['?','This help'],['/ or Ctrl/Cmd+K','Search and jump (command palette)'],['B','Bookmark page'],['C','Mark page complete'],['M','Chapters panel']];
  var h='<h3>Keyboard shortcuts and settings</h3><table class="kt"><tbody>'+k.map(function(r){return '<tr><td><code>'+esc(r[0])+'</code></td><td>'+r[1]+'</td></tr>'}).join('')+'</tbody></table>'+
  '<p><label><input type="checkbox" id="set-keys"'+(S.set.keys?' checked':'')+'> Enable single-key shortcuts (?, /, B, C, M). Turn off if they clash with assistive technology.</label></p>'+
  '<p><label><input type="checkbox" id="set-he"'+(S.set.nativeHE?' checked':'')+'> Home / End scroll the page instead of changing page</label></p>'+
  '<h4>Evidence labels</h4><p><span class="badge b-ver">IMPLEMENTATION VERIFIED</span> code in the reference repo runs and is covered by tests. <span class="badge b-meas">MEASURED ON THIS DATASET</span> a number produced by the repo benchmark on its small synthetic fixture. <span class="badge b-illus">ILLUSTRATIVE</span> invented numbers or examples for teaching. <span class="badge b-notm">NOT MEASURED</span> a claim this handbook did not test. <span class="badge b-ext">EXTERNAL EVIDENCE</span> from vendor documentation or papers, with a link and verification date. <span class="badge b-fact">Established concept</span> widely accepted technical idea.</p>'+
  '<p><button class="btn primary" id="m-close" type="button">Close</button></p>';
  openModal(h,'#m-close');
  $('#set-keys').onchange=function(){S.set.keys=this.checked;save()};$('#set-he').onchange=function(){S.set.nativeHE=this.checked;save()};$('#m-close').onclick=closeModal;
}
/* search */
var index=null;
function buildIndex(){index=pages.map(function(p,i){return{i:i,t:p.dataset.title.toLowerCase(),x:($('.pbody',p).textContent||'').replace(/\s+/g,' '),ch:p.dataset.chtitle}});index.forEach(function(r){r.l=r.x.toLowerCase()})}
function searchModal(){
  if(!index)buildIndex();
  openModal('<h3>Search all chapters</h3><input id="q" class="inp" type="search" placeholder="Search terms, e.g. cosine, KV cache, prompt injection" aria-label="Search all chapters" autocomplete="off"><div id="sr" role="listbox" aria-label="Results"></div>','#q');
  var q=$('#q'),sr=$('#sr');
  function run(){var term=q.value.trim().toLowerCase();if(term.length<2){sr.innerHTML='<p class="muted">Type at least 2 characters.</p>';return}
    var ws=term.split(/\s+/),res=[];
    index.forEach(function(r){var sc=0,ok=true;ws.forEach(function(w){var c=0,at=-1;while((at=r.l.indexOf(w,at+1))>=0&&c<50)c++;var tt=r.t.indexOf(w)>=0;if(!c&&!tt)ok=false;sc+=c+(tt?8:0)});if(ok)res.push({r:r,s:sc})});
    res.sort(function(a,b){return b.s-a.s});
    sr.innerHTML=res.length?('<p class="muted">'+res.length+' page'+(res.length>1?'s':'')+' found'+(res.length>30?' (top 30)':'')+'</p>'+res.slice(0,30).map(function(o){var r=o.r,at=r.l.indexOf(ws[0]);var sn=at>=0?r.x.substr(Math.max(0,at-60),150):r.x.substr(0,130);
      return '<button type="button" class="srres" data-i="'+r.i+'"><b>'+esc(pages[r.i].dataset.title)+'</b><small>'+esc(r.ch)+' · '+esc(sn)+'…</small></button>'}).join('')):'<p>No results.</p>'}
  q.addEventListener('input',run);
  q.addEventListener('keydown',function(e){if(e.key==='Enter'){var f=$('.srres',sr);if(f)f.click()}else if(e.key==='ArrowDown'){var f2=$('.srres',sr);if(f2){e.preventDefault();f2.focus()}}});
  sr.addEventListener('keydown',function(e){var b=e.target.closest('.srres');if(!b)return;if(e.key==='ArrowDown'&&b.nextElementSibling&&b.nextElementSibling.classList.contains('srres')){e.preventDefault();b.nextElementSibling.focus()}if(e.key==='ArrowUp'){e.preventDefault();(b.previousElementSibling&&b.previousElementSibling.classList.contains('srres')?b.previousElementSibling:q).focus()}});
  sr.addEventListener('click',function(e){var b=e.target.closest('.srres');if(!b)return;var t=q.value.trim();modal.hidden=true;mbox.innerHTML='';lastFocus=null;go(+b.dataset.i,t.split(/\s+/)[0])});
}
/* actions */
function toggleBM(){var id=pages[idx].id;if(S.bm[id]){delete S.bm[id];toast('Bookmark removed')}else{S.bm[id]=1;toast('Page bookmarked ★')}save();go(idx)}
function setDone(v){var id=pages[idx].id;if(v)S.done[id]=1;else delete S.done[id];save();$('#chk-done').checked=!!v;updProg();markDrawer()}
$('#chk-done').addEventListener('change',function(){setDone(this.checked);toast(this.checked?'Marked complete':'Marked incomplete')});
$('#btn-prev').onclick=function(){go(idx-1)};$('#btn-next').onclick=function(){go(idx+1)};
$('#btn-bm').onclick=toggleBM;$('#btn-help').onclick=helpModal;$('#btn-search').onclick=searchModal;
document.addEventListener('click',function(e){var a=e.target.closest('a[href^="#c"],[data-goto]');if(!a)return;var id=a.dataset.goto||a.getAttribute('href').slice(1);var i=pages.findIndex(function(p){return p.id===id});if(i>=0){e.preventDefault();go(i)}});
window.addEventListener('hashchange',function(){var i=pages.findIndex(function(p){return '#'+p.id===location.hash});if(i>=0&&i!==idx)go(i)});
document.addEventListener('keydown',function(e){
  if((e.ctrlKey||e.metaKey)&&(e.key==='k'||e.key==='K')){e.preventDefault();if(modal.hidden)searchModal();else closeModal();return}
  if(e.defaultPrevented||e.ctrlKey||e.metaKey||e.altKey)return;
  var t=e.target,tag=t&&t.tagName,typ=(tag==='INPUT'&&!/^(checkbox|radio|button)$/.test(t.type))||tag==='TEXTAREA'||tag==='SELECT'||(t&&t.isContentEditable);
  if(e.key==='Escape'){if(!modal.hidden)closeModal();else closeDrawer();return}
  if(typ)return;
  if(!modal.hidden){if(e.key==='Tab'){var f=$$('button,input,[tabindex]:not([tabindex="-1"]),a[href]',mbox);if(f.length){var a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}}return}
  var k=e.key;
  if(k==='ArrowRight'||k==='PageDown'){e.preventDefault();go(idx+1)}
  else if(k==='ArrowLeft'||k==='PageUp'){e.preventDefault();go(idx-1)}
  else if((k==='Home'||k==='End')&&!S.set.nativeHE){e.preventDefault();var b=chBounds(idx);go(k==='Home'?b[0]:b[1])}
  else if(S.set.keys&&!e.shiftKey||S.set.keys&&k==='?'){
    if(k==='?'){e.preventDefault();helpModal()}else if(k==='/'){e.preventDefault();searchModal()}
    else if(k==='b'||k==='B'){toggleBM()}else if(k==='c'||k==='C'){setDone(!S.done[pages[idx].id]);toast(S.done[pages[idx].id]?'Marked complete':'Marked incomplete')}
    else if(k==='m'||k==='M'){drawer.classList.contains('open')?closeDrawer():openDrawer()}}
});
/* seeded shuffle */
function hash(s){var h=2166136261;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return h>>>0}
function rng(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function shuf(opts,seed){var a=opts.map(function(t,i){return{t:t,ok:i===0}});if(opts.length===2&&opts[0]==='True'&&opts[1]==='False')return a;var r=rng(hash(seed)),i=a.length;while(i>1){var j=Math.floor(r()*i--);var x=a[i];a[i]=a[j];a[j]=x}return a}
function mkQuiz(box,qs,pid,onDone,label){
  var ans=0,sc=0;box.innerHTML='';
  qs.forEach(function(q,qi){var d=document.createElement('div');d.className='qq';var opts=shuf(q.opts,q.q);
    d.innerHTML='<h4>'+(label?label+' ':'')+(qi+1)+'. '+esc(q.q)+'</h4>';
    opts.forEach(function(o){var b=document.createElement('button');b.type='button';b.className='qopt';b.textContent=o.t;b.onclick=function(){
      $$('.qopt',d).forEach(function(x,k){x.disabled=true;if(opts[k].ok)x.classList.add('ok')});if(!o.ok)b.classList.add('bad');else sc++;
      var e=document.createElement('div');e.className='qexp';e.innerHTML='<b>'+(o.ok?'Correct. ':'Not quite. ')+'</b>'+esc(q.exp);d.appendChild(e);ans++;
      if(ans===qs.length){var s=document.createElement('div');s.className='qscore';var pass=sc>=Math.ceil(.7*qs.length);s.innerHTML='Score: '+sc+' / '+qs.length+(pass?' — passed. Page marked complete.':' — review the explanations and retry.')+' <button type="button" class="btn" style="margin-left:8px">Retry</button>';box.appendChild(s);
        $('button',s).onclick=function(){mkQuiz(box,qs,pid,onDone,label)};S.quiz[pid]=Math.max(S.quiz[pid]||0,sc);if(pass){S.done[pid]=1}save();updProg();markDrawer();if(pid===pages[idx].id)$('#chk-done').checked=!!S.done[pid];if(onDone)onDone(sc)}};d.appendChild(b)});
    box.appendChild(d)});
}
/* widgets */
function renderWidgets(p){
  $$('.quiz',p).forEach(function(b){if(b.dataset.init)return;b.dataset.init=1;mkQuiz(b,JSON.parse(b.dataset.q),p.id)});
  $$('.widget',p).forEach(function(w){var k=w.dataset.widget;if(k==='dashboard')dash(w);else if(k==='assessment'&&!w.dataset.init){w.dataset.init=1;assessment(w)}else if(k==='legend'&&!w.dataset.init){w.dataset.init=1;w.innerHTML='<p><span class="badge b-ver">IMPLEMENTATION VERIFIED</span> code in the reference repo runs and is covered by tests.</p><p><span class="badge b-meas">MEASURED ON THIS DATASET</span> a number produced by the repo benchmark on its small synthetic fixture.</p><p><span class="badge b-illus">ILLUSTRATIVE</span> invented numbers or examples for teaching.</p><p><span class="badge b-notm">NOT MEASURED</span> a claim this handbook did not test.</p><p><span class="badge b-ext">EXTERNAL EVIDENCE</span> from vendor documentation or papers, with a link and verification date.</p><p><span class="badge b-fact">Established concept</span> widely accepted technical idea.</p>'}});
  $$('.lab',p).forEach(function(l){if(l.dataset.init)return;l.dataset.init=1;if(window.__labs&&window.__labs[l.dataset.lab])window.__labs[l.dataset.lab](l)});
  var g=$('#gl-filter',p);if(g&&!g.dataset.init){g.dataset.init=1;g.addEventListener('input',function(){var v=g.value.toLowerCase(),n=0;$$('.gl',p).forEach(function(r){var s=r.dataset.t.indexOf(v)>=0;r.style.display=s?'':'none';if(s)n++});$('#gl-count').textContent=n})}
  var cf=$('#cmp-filter',p);if(cf&&!cf.dataset.init){cf.dataset.init=1;var cats=[],cur='all';$$('.cmp',p).forEach(function(a){if(cats.indexOf(a.dataset.cat)<0)cats.push(a.dataset.cat)});
    var ch=$('#cmp-chips',p);ch.innerHTML=['all'].concat(cats).map(function(c){return '<button type="button" class="chip" aria-pressed="'+(c==='all')+'" data-c="'+c+'">'+c+'</button>'}).join('');
    function ap(){var v=cf.value.toLowerCase();$$('.cmp',p).forEach(function(a){a.style.display=((cur==='all'||a.dataset.cat===cur)&&a.dataset.t.indexOf(v)>=0)?'':'none'})}
    ch.addEventListener('click',function(e){var b=e.target.closest('.chip');if(!b)return;cur=b.dataset.c;$$('.chip',ch).forEach(function(x){x.setAttribute('aria-pressed',x===b)});ap()});cf.addEventListener('input',ap)}
  $$('.tree',p).forEach(function(t){if(!t.dataset.init){t.dataset.init=1;tree(t)}});
  $$('.dg',p).forEach(dgInit);
}
function dash(w){
  var tot=pages.length,dn=Object.keys(S.done).length,sn=Object.keys(S.seen).length,bm=Object.keys(S.bm).length,qz=Object.keys(S.quiz).length;
  var chs={},ord=[];pages.forEach(function(q){var c=q.dataset.ch;if(!chs[c]){chs[c]={t:0,d:0,n:q.dataset.chtitle};ord.push(c)}chs[c].t++;if(S.done[q.id])chs[c].d++});
  var nch=ord.filter(function(c){return /^[1-9]\d*$/.test(c)}).length;
  var h='<div class="dash"><div class="stat"><b>'+nch+'</b><span>Modules</span></div><div class="stat"><b>'+tot+'</b><span>Pages</span></div><div class="stat"><b>'+dn+'</b><span>Completed pages</span></div><div class="stat"><b>'+pct()+'%</b><span>Learning progress</span></div><div class="stat"><b>'+sn+'</b><span>Pages visited</span></div><div class="stat"><b>'+bm+'</b><span>Bookmarked</span></div><div class="stat"><b>'+qz+'</b><span>Quizzes attempted</span></div><div class="stat"><b>'+(S.assess.best?S.assess.best+'%':'—')+'</b><span>Best final assessment</span></div></div>';
  var last=pages.findIndex(function(q){return q.id===S.last});
  h+='<p><button type="button" class="btn primary" data-goto="'+(last>=0&&S.last!==pages[idx].id?S.last:pages[Math.min(1,pages.length-1)].id)+'">'+(last>=0&&S.last!==pages[idx].id?'Continue where you left off':'Start Module 1')+'</button> <button type="button" class="btn" id="dash-reset">Reset progress</button></p><h4>Progress by chapter</h4>';
  ord.forEach(function(c){var o=chs[c];h+='<div style="margin:4px 0"><small>'+(/^\d+$/.test(c)&&c!=='0'?c+'. ':'')+esc(o.n)+' — '+o.d+'/'+o.t+'</small><div style="background:#e2e8f0;border-radius:6px;height:8px"><div style="height:8px;border-radius:6px;background:linear-gradient(90deg,#2563EB,#06B6D4);width:'+Math.round(100*o.d/o.t)+'%"></div></div></div>'});
  w.innerHTML=h;$('#dash-reset',w).onclick=function(){if(confirm('Reset all progress, bookmarks and quiz scores?')){S.done={};S.bm={};S.seen={};S.quiz={};S.assess={best:0,last:null};save();$$('.quiz,.widget[data-widget="assessment"]').forEach(function(x){delete x.dataset.init;if(x.classList.contains('widget'))x.innerHTML=''});updProg();markDrawer();dash(w);toast('Progress reset')}}
}
function assessment(w){
  var Q=JSON.parse($('#assess-data').textContent),names={TRAD:'Traditional RAG',GRAPH:'GraphRAG',AGENT:'Agentic RAG',HYBRID:'Hybrid and selection',EVAL:'Evaluation',PROD:'Production'};
  function intro(){w.innerHTML='<p>'+Q.length+' questions across the three architectures, hybrids, evaluation and production. Pass mark 70%. You get an explanation for every answer at the end.</p><p><button type="button" class="btn primary" id="as-go">Start assessment</button>'+(S.assess.last?' <span class="muted">Last: '+S.assess.last+'% · Best: '+S.assess.best+'%</span>':'')+'</p>';$('#as-go').onclick=run}
  function run(){var i=0,ans=[],qs=Q.map(function(q){return{t:q.t,q:q.q,exp:q.exp,o:shuf(q.opts,'A'+q.q)}});
    function show(){var q=qs[i];w.innerHTML='<p class="muted">Question '+(i+1)+' of '+qs.length+' · '+names[q.t]+'</p><div style="background:#e2e8f0;border-radius:6px;height:8px"><div style="height:8px;border-radius:6px;background:#2563EB;width:'+(100*i/qs.length)+'%"></div></div><div class="qq"><h4>'+esc(q.q)+'</h4>'+q.o.map(function(o,k){return '<button type="button" class="qopt" data-k="'+k+'">'+esc(o.t)+'</button>'}).join('')+'</div>';
      $$('.qopt',w).forEach(function(b){b.onclick=function(){ans.push(q.o[+b.dataset.k].ok?1:0);ans[ans.length-1]=ans[ans.length-1];q.pick=+b.dataset.k;i++;i<qs.length?show():fin()}})}
    function fin(){var sc=ans.reduce(function(a,b){return a+b},0),p=Math.round(100*sc/qs.length),tp={};qs.forEach(function(q,k){var t=tp[q.t]=tp[q.t]||{c:0,n:0};t.n++;t.c+=ans[k]});
      S.assess.last=p;S.assess.best=Math.max(S.assess.best||0,p);var pass=p>=70;if(pass){S.done[pages[idx].id]=1;$('#chk-done').checked=true}save();updProg();markDrawer();
      var h='<div class="qscore">Score: '+sc+' / '+qs.length+' ('+p+'%) — '+(pass?'<span class="pill ok">PASS</span>':'<span class="pill bad">Below pass mark</span>')+'</div><h4>Topic-wise performance</h4><table><thead><tr><th>Topic</th><th>Correct</th><th>Result</th></tr></thead><tbody>';
      Object.keys(tp).forEach(function(t){var o=tp[t],pp=Math.round(100*o.c/o.n);h+='<tr><td>'+names[t]+'</td><td>'+o.c+' / '+o.n+'</td><td><div class="bar" style="width:'+pp+'%;min-width:4px"></div> '+pp+'%</td></tr>'});
      h+='</tbody></table><h4>Review</h4>';qs.forEach(function(q,k){var ok=ans[k]===1,right=q.o.filter(function(o){return o.ok})[0].t;h+='<details class="det"'+(ok?'':' open')+'><summary>'+(ok?'✓':'✗')+' '+(k+1)+'. '+esc(q.q)+'</summary><p>Your answer: '+esc(q.o[q.pick].t)+' — '+(ok?'correct':'incorrect')+'.</p><p><b>Correct answer:</b> '+esc(right)+'</p><p>'+esc(q.exp)+'</p></details>'});
      h+='<p><button type="button" class="btn primary" id="as-re">Retake</button></p>';w.innerHTML=h;$('#as-re').onclick=run;w.scrollIntoView({block:'start'})}
    show()}
  intro();
}
/* decision tree */
function tree(el){var N=JSON.parse(el.dataset.t),root=Object.keys(N)[0],path=[root];
  function r(){var id=path[path.length-1],n=N[id],h='<div class="qq"><p class="muted">Decision tree · step '+path.length+'</p>';
    if(n.leaf){h+='<div class="callout key"><div class="ct"><b>Recommendation</b></div><p>'+esc(n.q)+'</p></div>'}
    else{h+='<h4>'+esc(n.q)+'</h4><button type="button" class="qopt" data-a="y">Yes</button><button type="button" class="qopt" data-a="n">No</button>'}
    h+='<p>'+(path.length>1?'<button type="button" class="btn" data-a="b">Back</button> ':'')+'<button type="button" class="btn ghost" data-a="r">Restart</button></p></div>';el.innerHTML=h;
    $$('button',el).forEach(function(b){b.onclick=function(){var a=b.dataset.a;if(a==='b')path.pop();else if(a==='r')path=[root];else path.push(n[a]);r();var f=$('.qopt,.btn',el);if(f)f.focus()}})}
  r()}
/* diagrams */
function dgInit(f){if(f.dataset.init)return;f.dataset.init=1;var info=$('.dg-info',f),def=info.textContent,seq=(f.dataset.seq||'').split(',').filter(Boolean),timer=null;
  function sel(n){$$('.nd',f).forEach(function(x){x.classList.remove('on')});if(n){n.classList.add('on');var t=n.getAttribute('aria-label'),d=n.dataset.info;info.innerHTML='<b>'+esc(t)+'</b> — '+esc(d||'')}}
  f.addEventListener('click',function(e){var n=e.target.closest('.nd');if(n){stop();sel(n)}});
  f.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&e.target.classList&&e.target.classList.contains('nd')){e.preventDefault();stop();sel(e.target)}});
  function stop(){clearTimeout(timer);timer=null}
  var pl=$('.dg-play',f),rs=$('.dg-reset',f);
  if(pl)pl.onclick=function(){stop();var k=0;(function step(){if(k>=seq.length){return}var n=$('.nd[data-id="'+seq[k]+'"]',f);if(n){sel(n);info.innerHTML='<b>Step '+(k+1)+'/'+seq.length+': </b>'+info.innerHTML}k++;timer=setTimeout(step,reduce?1800:1300)})()};
  if(rs)rs.onclick=function(){stop();sel(null);info.textContent=def};
}
/* theme, back-to-top, copy */
(function(){var rt=document.documentElement,bt=$('#btn-theme');function cur(){return rt.getAttribute('data-theme')||'dark'}
 function sync(){bt.setAttribute('aria-pressed',cur()==='light');bt.title='Theme: '+cur()}sync();
 bt.onclick=function(){var n=cur()==='light'?'dark':'light';rt.setAttribute('data-theme',n);try{localStorage.setItem('atelier.theme',n)}catch(e){}sync();toast(n+' theme')};
 var tt=$('#totop'),m=$('#main');function tv(){tt.classList.toggle('on',m.scrollTop>500)}m.addEventListener('scroll',tv);window.addEventListener('scroll',tv);tt.onclick=function(){m.scrollTop=0;window.scrollTo(0,0)};
 document.addEventListener('click',function(e){var b=e.target.closest('.cpy');if(!b)return;var pre=b.closest('.codecap').nextElementSibling;var txt=pre?pre.textContent:'';
  function ok(){b.textContent='Copied';setTimeout(function(){b.textContent='Copy'},1400)}
  if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(ok,function(){fb()})}else fb();
  function fb(){var ta=document.createElement('textarea');ta.value=txt;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');ok()}catch(x){b.textContent='Select + copy'}ta.remove()}});
})();
/* init */
buildDrawer();
var start=pages.findIndex(function(p){return '#'+p.id===location.hash});if(start<0&&S.last)start=pages.findIndex(function(p){return p.id===S.last});if(start<0)start=0;
pages.forEach(function(p){p.classList.remove('active')});go(start);
})();
