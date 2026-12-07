(() => {
  'use strict';
  const KEY = 'quantum365.progress.v1';
  const data = window.COURSE_INDEX || [];
  let state = {version:1, course:'quantum365', completed:{}, notes:{}};
  let storageAvailable = true;
  const $ = (s, root=document) => root.querySelector(s);
  const $$ = (s, root=document) => [...root.querySelectorAll(s)];
  const validID = id => /^\d+$/.test(String(id)) && Number(id)>=1 && Number(id)<=365;
  function validate(value) {
    if (!value || value.course!=='quantum365' || value.version!==1 || typeof value.completed!=='object' || !value.completed || typeof value.notes!=='object' || !value.notes || Array.isArray(value.completed) || Array.isArray(value.notes)) throw new Error('Invalid backup format.');
    const clean = {version:1, course:'quantum365', completed:{}, notes:{}};
    for (const [id,date] of Object.entries(value.completed)) {
      if (!validID(id) || typeof date!=='string' || Number.isNaN(Date.parse(date))) throw new Error('Invalid exercise completion.');
      clean.completed[Number(id)] = date;
    }
    for (const [id,note] of Object.entries(value.notes)) {
      if (!validID(id) || typeof note!=='string' || note.length>20000) throw new Error('Invalid exercise note.');
      clean.notes[Number(id)] = note;
    }
    return clean;
  }
  try { const saved=localStorage.getItem(KEY); if(saved) state=validate(JSON.parse(saved)); }
  catch(error) { storageAvailable=false; }
  function warnStorage() {
    let banner=$('#storage-warning');
    if(!banner) {banner=document.createElement('div');banner.id='storage-warning';banner.className='storage-warning';banner.setAttribute('role','status');$('.shell').prepend(banner);}
    banner.hidden=false;
    banner.textContent='Progress could not be saved in this browser. You can still study and export your progress from the Progress page.';
  }
  if(!storageAvailable) warnStorage();
  function save() {
    try { localStorage.setItem(KEY,JSON.stringify(state)); storageAvailable=true; }
    catch(error) {storageAvailable=false;warnStorage();}
  }
  const completeCount = () => Object.keys(state.completed).length;
  function renderProgress() {
    const count=completeCount(), pct=Math.round(count/365*100);
    $$('[data-total-completed]').forEach(el=>el.textContent=String(count));
    $$('[data-percent]').forEach(el=>el.textContent=`${pct}%`);
    $$('progress[data-course-progress]').forEach(el=>el.value=count);
    $$('[data-complete]').forEach(button=>{
      const completed=Boolean(state.completed[button.dataset.complete]);
      button.setAttribute('aria-pressed',String(completed));
      button.textContent=completed ? 'Completed ✓' : 'Mark complete';
      const card=button.closest('.exercise'); if(card) card.classList.toggle('completed',completed);
    });
    $$('[data-module-progress]').forEach(el=>{
      const m=Number(el.dataset.moduleProgress), first=(m-1)*14+1, last=Math.min(m*14,365);
      let done=0; for(let id=first;id<=last;id++) if(state.completed[id]) done++;
      el.textContent=`${done} / ${last-first+1} completed`;
    });
    $$('[data-module-tick]').forEach(el=>{
      const m=Number(el.dataset.moduleTick), first=(m-1)*14+1,last=Math.min(m*14,365);
      el.textContent=Array.from({length:last-first+1},(_,i)=>i+first).every(id=>Boolean(state.completed[id]))?'✓':'';
    });
    const next=data.find(e=>!state.completed[e.id]);
    $$('[data-resume]').forEach(el=>{el.href=next?next.url:'progress.html';el.textContent=count===365?'Review your progress':count?'Continue learning':'Start learning';});
    renderCompleted();
  }
  function renderCompleted() {
    const list=$('#completed-list'); if(!list) return;
    list.replaceChildren();
    const done=data.filter(e=>state.completed[e.id]);
    if(!done.length) {list.innerHTML='<div class="empty-state">Your study record starts with one exercise. Mark an exercise complete to see it here.</div>';return;}
    const fragment=document.createDocumentFragment();
    for(const exercise of done.slice().reverse()) {
      const article=document.createElement('article');article.className='result-card';
      const title=document.createElement('h2'),a=document.createElement('a');a.href=exercise.url;a.textContent=`${String(exercise.id).padStart(3,'0')} · ${exercise.title}`;title.append(a);
      const date=document.createElement('p');date.textContent=`Completed ${new Date(state.completed[exercise.id]).toLocaleDateString()} · ${exercise.moduleTitle}`;
      article.append(title,date);fragment.append(article);
    }
    list.append(fragment);
  }
  $$('[data-complete]').forEach(button=>button.addEventListener('click',()=>{
    const id=button.dataset.complete;
    if(state.completed[id]) delete state.completed[id];else state.completed[id]=new Date().toISOString();
    save();renderProgress();
  }));
  $$('[data-note]').forEach(field=>{
    field.value=state.notes[field.dataset.note]||'';
    field.addEventListener('input',()=>{state.notes[field.dataset.note]=field.value;save();});
  });
  $('#menu-toggle')?.addEventListener('click',()=>{
    const open=$('.sidebar').classList.toggle('open');$('#menu-toggle').setAttribute('aria-expanded',String(open));
  });
  document.addEventListener('keydown',event=>{
    if(event.key==='Escape') {$('.sidebar').classList.remove('open');$('#menu-toggle')?.setAttribute('aria-expanded','false');}
    if(event.key==='/'&&!['INPUT','TEXTAREA','SELECT'].includes(document.activeElement.tagName)) {event.preventDefault();$('.search-form input')?.focus();}
  });
  document.addEventListener('click',event=>{
    if(window.innerWidth<=850&&!event.target.closest('.sidebar')&&!event.target.closest('#menu-toggle')) {$('.sidebar').classList.remove('open');$('#menu-toggle')?.setAttribute('aria-expanded','false');}
  });
  $$('[data-stage-filter]').forEach(button=>button.addEventListener('click',()=>{
    $$('[data-stage-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
    $$('[data-stage]').forEach(card=>card.hidden=button.dataset.stageFilter!=='all'&&card.dataset.stage!==button.dataset.stageFilter);
  }));
  function revealHash() {
    const id=decodeURIComponent(location.hash.slice(1));
    if(!id) return;
    const target=document.getElementById(id);
    if(target?.tagName==='DETAILS') target.open=true;
  }
  revealHash();window.addEventListener('hashchange',revealHash);
  const input=$('#exercise-search'),results=$('#search-results');let mode='all';
  function renderSearch() {
    if(!input||!results) return;
    const terms=input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    const matches=data.filter(e=>(mode==='all'||e.mode===mode)&&terms.every(term=>`${e.id} ${String(e.id).padStart(3,'0')} ${e.title} ${e.moduleTitle} ${e.task}`.toLowerCase().includes(term)));
    results.replaceChildren();
    $('#search-count').textContent=`${matches.length} exercise${matches.length===1?'':'s'} found`;
    if(!matches.length) {results.innerHTML='<div class="empty-state">No exercises match. Try a broader term, such as “entanglement”, “Grover”, or “noise”.</div>';return;}
    const fragment=document.createDocumentFragment();
    for(const exercise of matches) {
      const article=document.createElement('article');article.className='result-card';
      const meta=document.createElement('div');meta.className='meta';meta.textContent=`Exercise ${String(exercise.id).padStart(3,'0')} · ${exercise.modeLabel} · Module ${exercise.module}`;
      const title=document.createElement('h2'),a=document.createElement('a');a.href=exercise.url;a.textContent=exercise.title;title.append(a);
      const snippet=document.createElement('p');snippet.textContent=exercise.task.length>200?exercise.task.slice(0,200)+'…':exercise.task;
      article.append(meta,title,snippet);fragment.append(article);
    }
    results.append(fragment);
  }
  if(input) {
    input.value=new URLSearchParams(location.search).get('q')||'';
    input.addEventListener('input',renderSearch);
    $$('[data-mode-filter]').forEach(button=>button.addEventListener('click',()=>{
      mode=button.dataset.modeFilter;$$('[data-mode-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));renderSearch();
    }));renderSearch();
  }
  function download(name,content,type) {
    const url=URL.createObjectURL(new Blob([content],{type})),a=document.createElement('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000);
  }
  $('#export-progress')?.addEventListener('click',()=>{download('quantum365-progress.json',JSON.stringify(state,null,2),'application/json');$('#progress-status').textContent='Backup downloaded. It includes your completion dates and notes.';});
  $('#import-progress')?.addEventListener('change',async event=>{
    const file=event.target.files?.[0];if(!file) return;
    try {
      if(file.size>10000000) throw new Error('Backup is too large.');
      const imported=validate(JSON.parse(await file.text()));
      // Merge rather than erase: preserve existing notes on conflicting IDs.
      for(const [id,date] of Object.entries(imported.completed)) if(!state.completed[id]) state.completed[id]=date;
      for(const [id,note] of Object.entries(imported.notes)) if(!state.notes[id]) state.notes[id]=note;
      save();renderProgress();$('#progress-status').textContent='Backup merged. Existing completion dates and notes were preserved.';
    } catch(error) {$('#progress-status').textContent=`Import failed: ${error.message}`;}
    event.target.value='';
  });
  $('#export-csv')?.addEventListener('click',()=>{
    const quote=s=>'"'+String(s).replaceAll('"','""')+'"';
    const lines=[['id','title','completed_date','notes'].map(quote).join(',')];
    data.forEach(e=>lines.push([e.id,e.title,state.completed[e.id]||'',state.notes[e.id]||''].map(quote).join(',')));
    download('quantum365-progress.csv',lines.join('\r\n'),'text/csv');
  });
  window.addEventListener('storage',event=>{
    if(event.key!==KEY) return;
    try {state=event.newValue?validate(JSON.parse(event.newValue)):{version:1,course:'quantum365',completed:{},notes:{}};renderProgress();} catch(error) {}
  });
  renderProgress();
  const theta=$('#theta'), phi=$('#phi');
  if(theta && phi) {
    const updateQubit=()=>{
      const t=Number(theta.value)*Math.PI/180, p=Number(phi.value)*Math.PI/180;
      const x=Math.sin(t)*Math.cos(p), y=Math.sin(t)*Math.sin(p), z=Math.cos(t);
      $('#qubit-output').textContent=`θ=${theta.value}°, φ=${phi.value}°. Bloch vector (${x.toFixed(3)}, ${y.toFixed(3)}, ${z.toFixed(3)}). P(Z=0)=${((1+z)/2).toFixed(3)}; P(X=+)=${((1+x)/2).toFixed(3)}.`;
    };
    theta.addEventListener('input',updateQubit);phi.addEventListener('input',updateQubit);updateQubit();
  }
})();
