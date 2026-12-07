"""Build an offline-capable HTML course from the authored course, using Pandoc."""
from pathlib import Path
import csv
import html
import io
import json
import re
import shutil
import subprocess
import sys
import zipfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from build_course import MODULES, CAPSTONE
OUT=ROOT/'website'/'dist'
PANDOC=shutil.which('pandoc') or '/opt/homebrew/bin/pandoc'
DOCS={'START_HERE':'start','RESOURCES':'resources','NOTATION':'notation','SETUP':'python','PEDAGOGY':'learning-design','VALIDATION':'validation','COURSE_MAP':'course-map','README':'about'}
MODES={'M':'Mathematics','P':'Python','E':'Math or Python'}
def esc(s): return html.escape(str(s),quote=True)
def modurl(n): return f'module-{n:02d}.html' if n<27 else 'capstone.html'
def exurl(eid): return modurl((eid-1)//14+1)+f'#ex-{eid:03d}'
def stage(n): return 'foundations' if n<=9 else 'methods' if n<=18 else 'advanced'

def rewrite_link(match):
    href=html.unescape(match.group(1))
    if href.startswith(('http:','https:','mailto:','#')): return match.group(0)
    href=href.removeprefix('../')
    path,_,anchor=href.partition('#')
    if path.startswith(('course/','solutions/')) and path.endswith('.md'):
        name=Path(path).stem
        if name=='365-capstone': target='capstone.html'
        else: target=modurl(int(name))
        num=re.search(r'(?:exercise-)?(\d{3})',anchor)
        if num: target+=f'#ex-{int(num.group(1)):03d}'
    elif path.endswith('.md') and Path(path).stem in DOCS:
        target=DOCS[Path(path).stem]+'.html'
        if anchor: target+='#'+anchor
    elif path=='progress.csv': target='downloads/progress-template.csv'
    else: target='downloads/'+path
    return f'href="{esc(target)}"'

def md(text):
    result=subprocess.run([PANDOC,'--from=gfm','--to=html5','--wrap=none'],input=text,text=True,capture_output=True,check=True).stdout
    return re.sub(r'href="([^"]+)"',rewrite_link,result)

def nav(current):
    links=[('index.html','Overview'),('start.html','How to study'),('search.html','All exercises'),('progress.html','Your progress')]
    content=''.join(f'<a class="nav-link {"active" if current==url else ""}" href="{url}" {"aria-current=page" if current==url else ""}>{title}</a>' for url,title in links)
    content+='<div class="nav-label">The curriculum</div>'
    for i,m in enumerate(MODULES,1):
        url=modurl(i)
        content+=f'<a class="nav-link {"active" if current==url else ""}" href="{url}" {"aria-current=page" if current==url else ""}><span class="num">{i:02d}</span><span>{esc(m["title"])}</span><span class="tick" data-module-tick="{i}"></span></a>'
    content+='<a class="nav-link" href="capstone.html"><span class="num">365</span>Final capstone</a><div class="nav-label">Your toolkit</div>'
    for url,title in [('resources.html','Readings & videos'),('notation.html','Notation guide'),('python.html','Python setup'),('learning-design.html','Learning design')]:
        content+=f'<a class="nav-link {"active" if current==url else ""}" href="{url}">{title}</a>'
    return content

def page(filename,title,body,breadcrumb='Your learning journey'):
    shell=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Learn quantum computing through 365 exercises, from foundational concepts to advanced methods. Mathematical reasoning, Python labs, teaching notes, and resources."><meta name="theme-color" content="#202450"><title>{esc(title)} · Quantum Computing 365</title><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/style.css"><script defer src="assets/course-index.js"></script><script defer src="assets/app.js"></script></head>
<body><a class="skip" href="#main">Skip to content</a>
<aside class="sidebar" id="course-sidebar"><a class="brand" href="index.html"><span class="brand-icon" aria-hidden="true">ψ</span><span><strong>Quantum Computing</strong><small>365 EXERCISES</small></span></a><nav aria-label="Course navigation">{nav(filename)}</nav><div class="sidebar-footer"><strong>Your progress</strong><progress data-course-progress max="365" value="0" aria-label="Exercises completed"></progress><span data-total-completed>0</span> of 365 exercises completed</div></aside>
<div class="shell"><header class="topbar"><button class="mobile-menu" id="menu-toggle" aria-expanded="false" aria-controls="course-sidebar">Menu</button><span class="breadcrumb">{esc(breadcrumb)}</span><form class="search-form" action="search.html" method="get" role="search"><label class="visually-hidden" for="global-search">Search exercises</label><input id="global-search" type="search" name="q" placeholder="Search a concept or exercise…" autocomplete="off"><button type="submit" aria-label="Search">⌕</button></form></header><div id="storage-warning" class="storage-warning" role="status" hidden></div><noscript>All lessons, exercises, hints, and answers are available below. Enable JavaScript for search, progress tracking, and personal notes.</noscript><main class="main" id="main">{body}<footer class="footer"><span>A year of questions. A foundation for quantum reasoning.</span><span><a href="learning-design.html">Learning design</a> · <a href="validation.html">Validation</a> · <a href="downloads/quantum-computing-course.zip" download>Download the course</a></span></footer></main></div></body></html>'''
    (OUT/filename).write_text(shell)

def card(i,m):
    first=(i-1)*14+1
    return f'''<article class="module-card" data-stage="{stage(i)}"><div class="card-meta"><span>Module {i:02d}</span><span class="badge">{stage(i).title()}</span></div><h3><a href="{modurl(i)}">{esc(m['title'])}</a></h3><p>Exercises {first:03d}–{first+13:03d}</p><div class="card-bottom"><span>14 exercises</span><span data-module-progress="{i}">0 / 14 completed</span></div></article>'''

def exercise(e,i):
    eid=e['id']; recalls=[eid-d for d in (1,7,30,90) if eid-d>0]
    recall=' '.join(f'<a href="{exurl(r)}">{r:03d}</a>' for r in recalls) or 'Write what you currently think a quantum computer can do.'
    time='6–10 hours, split across sessions' if eid==365 else '45–75 minutes' if eid%14 in (0,7) else '30–60 minutes' if e['mode']=='P' else '20–45 minutes'
    return f'''<article class="exercise" id="ex-{eid:03d}"><div class="exercise-head"><span class="exercise-id">Exercise {eid:03d}{' · Checkpoint' if eid%14 in (0,7) else ''}</span><span class="meta">{MODES[e['mode']]} · {time}</span></div><h3>{esc(e['title'])}</h3><p class="task">{esc(e['task'])}</p><div class="recall"><strong>Retrieve before you begin:</strong> {recall}</div><p class="submit-guide"><strong>Submit:</strong> the requested calculations, code, or argument, with an interpretation and relevant assumptions. For simulations, report your realized result, not only its theoretical expectation.</p><details id="hint-{eid:03d}"><summary>Need a hint?</summary><div>{esc(e['hint'])}</div></details><details class="answer" id="answer-{eid:03d}"><summary>Check your answer</summary><div>{esc(e['answer'])}</div></details><details><summary>Your notes</summary><div><label class="note-label" for="note-{eid}">Record your reasoning, confidence, or a mistake to revisit.</label><textarea class="notes-field" id="note-{eid}" data-note="{eid}" maxlength="20000" placeholder="What did you learn? What needs another attempt?"></textarea><p class="meta">Saved in this browser. Export a backup from Your progress.</p></div></details><div class="exercise-actions"><button class="complete-button" data-complete="{eid}" aria-pressed="false">Mark complete</button><a class="meta" href="{exurl(eid)}">Link to exercise {eid:03d}</a></div></article>'''

def main():
    OUT.mkdir(exist_ok=True,parents=True)
    shutil.copytree(ROOT/'website'/'assets',OUT/'assets',dirs_exist_ok=True)
    (OUT/'assets'/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="15" fill="#202450"/><g fill="#dff4e9"><circle cx="32" cy="19" r="5"/><circle cx="19" cy="43" r="5"/><circle cx="45" cy="43" r="5"/></g></svg>')
    bank=json.loads((ROOT/'data'/'exercises.json').read_text())
    assert len(bank)==365
    index=[{**{k:e[k] for k in ('id','title','task','mode','module')},'url':exurl(e['id']),'modeLabel':MODES[e['mode']],'moduleTitle':MODULES[e['module']-1]['title'] if e['module']<=26 else 'Final capstone'} for e in bank]
    (OUT/'assets'/'course-index.js').write_text('window.COURSE_INDEX = '+json.dumps(index,ensure_ascii=False).replace('</','<\\/')+';\n')
    art='''<div class="quantum-art"><svg viewBox="0 0 340 245" role="img" aria-label="Bell-state circuit: apply Hadamard to qubit zero, then a controlled NOT from zero to one."><g stroke="#a8b7ff" stroke-width="2"><path d="M35 65H310M35 155H310"/><path d="M227 65V155"/><rect x="95" y="38" width="54" height="54" rx="8" fill="#373c78"/><circle cx="227" cy="65" r="7" fill="#f5cb83"/><circle cx="227" cy="155" r="18" fill="#373c78"/><path d="M211 155H243M227 139V171"/></g><g fill="#f2f3ff" font-family="Georgia,serif" font-size="25" text-anchor="middle"><text x="20" y="73">|0〉</text><text x="20" y="163">|0〉</text><text x="122" y="74">H</text><text x="170" y="225">(|00〉+|11〉)/√2</text></g></svg><div class="art-caption">Two qubits. One entangled state.</div></div>'''
    hero=f'''<section class="hero"><div><p class="eyebrow">A complete learning journey</p><h1>Understand<br>the <em>quantum</em> toolkit.</h1><p>Build your understanding of quantum computing, one carefully framed question at a time. From first principles to advanced methods.</p><div class="hero-actions"><a class="button light" href="module-01.html#ex-001" data-resume>Start learning</a><a href="start.html">How this course works</a></div></div>{art}</section><section class="stats" aria-label="Course at a glance"><div class="stat"><strong>365</strong><span>Purposeful exercises</span></div><div class="stat"><strong>26</strong><span>Progressive modules</span></div><div class="stat"><strong>Math + Python</strong><span>Two ways to reason</span></div><div class="stat"><strong data-percent>0%</strong><span>Your course progress</span></div></section>'''
    cards=''.join(card(i,m) for i,m in enumerate(MODULES,1))
    body=hero+'''<section aria-labelledby="curriculum-heading"><div class="section-head"><div><h2 id="curriculum-heading">Your path through quantum computing</h2><p>Start with the foundations. Build toward independent quantum experiments.</p></div><div class="stage-tabs" role="group" aria-label="Filter modules by stage"><button data-stage-filter="all" aria-pressed="true">All modules</button><button data-stage-filter="foundations" aria-pressed="false">Foundations</button><button data-stage-filter="methods" aria-pressed="false">Methods</button><button data-stage-filter="advanced" aria-pressed="false">Advanced</button></div></div><div class="module-grid">'''+cards+'''</div></section><section class="capstone-banner"><div><p class="eyebrow">Bring it all together</p><h3>Your quantum search investigation</h3><p>Exercise 365 · Derive, simulate, add noise, and audit the resource claims.</p></div><a class="button" href="capstone.html">Explore the capstone</a></section><section class="study-strip"><div><h3>Learn through retrieval</h3><p>Spaced review and closed-notes checkpoints help concepts stick.</p><a href="learning-design.html">Explore the learning design</a></div><div><h3>Account for the resources</h3><p>Distinguish a quantum state, a useful algorithm, and a defensible advantage claim.</p><a href="notation.html">Keep the notation guide close</a></div><div><h3>Build with Python</h3><p>Small, reproducible NumPy simulations. No quantum hardware account required.</p><a href="python.html">Set up your workspace</a></div></section>'''
    page('index.html','Overview',body)
    for i,m in enumerate(MODULES,1):
        first=(i-1)*14+1
        reading=md(m['reading'])
        code=m['video'].lower()
        body=f'''<header class="module-header"><p class="eyebrow">{stage(i)} · Module {i:02d} of 26</p><h1 class="page-title">{esc(m['title'])}</h1><div class="module-summary"><span class="pill">Exercises {first:03d}–{first+13:03d}</span><span class="pill">14 exercises</span><span class="pill" data-module-progress="{i}">0 / 14 completed</span></div><p class="meta">Prerequisites: {'elementary arithmetic and algebra; Python setup for coding exercises' if i==1 else f'modules 1–{i-1}, including their checkpoints'}.</p><nav class="reading-nav" aria-label="On this page"><a href="#teaching-notes">Teaching notes</a><a href="#preparation">Preparation</a><a href="#ex-{first:03d}">Exercises</a><a href="notation.html">Notation guide</a></nav></header><section class="lesson-box prose" id="teaching-notes"><h2>Before you begin</h2>{md(m['lesson'])}</section><section class="preparation" id="preparation"><h2>Your reading & viewing</h2>{reading}<p><a href="resources.html">Find these readings in the resource guide</a>. Read the named topic before its first exercise.</p><p><a href="resources.html#{code}">{esc(m['video'])}: video and viewing instructions</a>. Videos supplement the reading.</p></section><div class="section-head"><div><h2>Put the ideas to work</h2><p>Attempt each task before opening its hint or answer.</p></div></div>'''
        if i==5:
            body+='''<section class="lesson-box" aria-labelledby="explorer-title"><h2 id="explorer-title">Explore a pure qubit</h2><p>|ψ〉 = cos(θ/2)|0〉 + exp(iφ) sin(θ/2)|1〉. Change the angles and compare two measurement bases.</p><label for="theta">θ (0–180 degrees)</label><input id="theta" type="range" min="0" max="180" value="90"><label for="phi">φ (0–360 degrees)</label><input id="phi" type="range" min="0" max="360" value="0"><output id="qubit-output" aria-live="polite">Enable JavaScript to explore the angles.</output><p class="meta">This is a noiseless pure-state model. Z measurement reports0 or1; X measurement reports+ or−. Relative phase can affect X measurements even when Z probabilities stay fixed.</p></section>'''
        body+=''.join(exercise(e,i) for e in bank[first-1:first+13])
        prev=modurl(i-1) if i>1 else 'start.html'; nxt=modurl(i+1)
        body+=f'<nav class="page-pagination" aria-label="Module navigation"><a class="button" href="{prev}">{"Previous module" if i>1 else "Study guide"}</a><a class="button primary" href="{nxt}">{"Next module" if i<26 else "Final capstone"}</a></nav>'
        page(modurl(i),m['title'],body,f'Module {i:02d} · {stage(i).title()}')
    cap=bank[-1]
    page('capstone.html','Final capstone','<p class="eyebrow">The final project</p><h1 class="page-title">Quantum search under noise.<br>A careful account of its limits.</h1><p class="lead">Bring together your mathematical, algorithmic, and computational skills. Complete exercise 364’s preregistration before beginning.</p><div class="notice">Prerequisites: modules 1–26. Plan 6–10 hours across several sessions. The assessment guide is inside “Check your answer”.</div>'+exercise(cap,27),'Exercise 365 · Final capstone')
    for doc,url in DOCS.items():
        page(url+'.html',doc.replace('_',' ').title(),'<article class="prose">'+md((ROOT/f'{doc}.md').read_text())+'</article>','Course toolkit')
    page('search.html','Search exercises','''<p class="eyebrow">Explore the exercise bank</p><h1 class="page-title">Find your next question.</h1><p class="lead">Search all 365 exercises by concept, method, or exercise number.</p><div class="search-controls"><label class="visually-hidden" for="exercise-search">Search all exercises</label><input id="exercise-search" type="search" placeholder="Try entanglement, Grover, or 117…"><div class="filter-tabs" role="group" aria-label="Exercise mode"><button data-mode-filter="all" aria-pressed="true">All</button><button data-mode-filter="M" aria-pressed="false">Mathematics</button><button data-mode-filter="P" aria-pressed="false">Python</button><button data-mode-filter="E" aria-pressed="false">Either</button></div></div><p class="meta" id="search-count" role="status" aria-live="polite"></p><div id="search-results"></div>''','Exercise library')
    page('progress.html','Your progress','''<p class="eyebrow">Build understanding over time</p><h1 class="page-title">Your study record.</h1><p class="lead">Completion is a milestone. Understanding is the goal. Revisit the questions that challenged your assumptions.</p><section class="progress-hero"><div class="progress-ring" data-percent>0%</div><div><h2><span data-total-completed>0</span> of 365 completed</h2><p>One question at a time.</p><a data-resume href="module-01.html#ex-001">Start learning</a></div></section><div class="notice">Progress and notes are stored only in this browser, for this website address. They do not sync across devices or with your original progress.csv. Export a backup before switching browsers or clearing browser data. Import merges records and preserves existing notes when an exercise appears in both.</div><div class="progress-tools"><button id="export-progress">Export backup</button><label class="button" for="import-progress">Import backup</label><input id="import-progress" type="file" accept=".json,application/json" class="visually-hidden"><button id="export-csv">Export CSV</button></div><p class="status-message" id="progress-status" role="status" aria-live="polite"></p><div class="section-head"><h2>Completed exercises</h2><a href="start.html">Review the study protocol</a></div><div id="completed-list"></div>''','Your learning progress')
    download=OUT/'downloads'; download.mkdir(exist_ok=True)
    files=[]
    for name in DOCS: files.append(ROOT/f'{name}.md')
    for folder in ('course','solutions','scripts','data','content','tests'):
        files.extend(p for p in (ROOT/folder).iterdir() if p.is_file() and p.suffix in ('.md','.py','.json','.csv'))
    files.append(ROOT/'requirements.txt')
    files.extend((ROOT/'website'/'assets').glob('*'))
    for p in files:
        target=download/p.relative_to(ROOT);target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
    # Publish a blank template, never the learner's personal tracker.
    buffer=io.StringIO();writer=csv.writer(buffer)
    writer.writerow(['id','module','title','mode','completed_date','confidence_before_0_100','score_0_4','error_note','review_1','review_7','review_30','review_90'])
    for e in bank: writer.writerow([e['id'],e['module'],e['title'],e['mode']]+['']*8)
    (download/'progress-template.csv').write_text(buffer.getvalue())
    # The downloadable Markdown guides link to progress.csv by this name.
    (download/'progress.csv').write_text(buffer.getvalue())
    with zipfile.ZipFile(download/'quantum-computing-course.zip','w',zipfile.ZIP_DEFLATED) as z:
        for p in files: z.write(p,p.relative_to(ROOT))
        z.writestr('progress.csv',buffer.getvalue())
    print(f'Built {len(list(OUT.glob("*.html")))} HTML pages and {len(bank)} exercises in {OUT}')

if __name__=='__main__':main()
