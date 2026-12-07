"""Build the course from its original, reviewable JSON module sources."""
from pathlib import Path
import json
import csv
ROOT=Path(__file__).resolve().parents[1]
MODULES=[]
for name in ('foundations','algorithms','advanced'):
    MODULES.extend(json.loads((ROOT/'content'/f'{name}.json').read_text()))
CAPSTONE=json.loads((ROOT/'content'/'capstone.json').read_text())

def render():
    assert len(MODULES) == 26
    index = ['# Course map', '', 'Read [START_HERE.md](START_HERE.md) before beginning. M = mathematical reasoning; P = Python; E = either. Each module contains fourteen exercises. Time estimates exclude optional enrichment videos.', '', '| Module | Exercises | Topic |', '| --- | --- | --- |']
    bank=[]
    for number, mod in enumerate(MODULES,1):
        start=(number-1)*14+1
        slug=f'{number:02d}'
        index.append(f'| {number} | {start:03d}–{start+13:03d} | [{mod["title"]}](course/{slug}.md) |')
        text=[f'# Module {number:02d}: {mod["title"]}', '', '[Course map](../COURSE_MAP.md) · [Study protocol](../START_HERE.md) · [Notation](../NOTATION.md)', '', f'**Prerequisites:** '+('basic arithmetic, elementary algebra, and willingness to learn complex numbers; Python setup for P exercises.' if number==1 else f'modules 1–{number-1}; revisit any failed checkpoint before continuing.'), '', '**Learning target:** Complete the fourteen tasks below and explain the state, operator, measurement, and computational assumptions relevant to each result. The final task is a closed-notes checkpoint.', '', '## Teaching notes', '', mod['lesson'], '', '## Preparation', '', f'**Reading:** {mod["reading"]}. Resource codes and links are in [RESOURCES.md](../RESOURCES.md). Read the named topic before its first exercise; refer back for unfamiliar notation.', '', f'**Video:** [{mod["video"]} and its viewing instructions](../RESOURCES.md#{mod["video"].lower()}). Videos supplement the reading; a repeated video code means revisit the relevant conceptual segment, not watch the entire lecture again.', '', '## Exercises', '']
        sol=[f'# Module {number:02d}: hints and answer checks', '', f'[Exercises](../course/{slug}.md) · [Assessment protocol](../START_HERE.md)', '', 'These are worked answers, concise checks, or assessment criteria; proof and report tasks may admit multiple valid solutions. Try independently first, then use a hint, then compare your reasoning. Numerical checks do not replace assumptions or interpretation.', '']
        for offset,ex in enumerate(mod['exercises']):
            eid=start+offset
            ex.update(id=eid,module=number)
            bank.append(ex)
            minutes='30–60' if ex['mode']=='P' else '20–45'
            if offset in (6,13): minutes='45–75'
            reviews=[eid-d for d in (1,7,30,90) if eid-d>0]
            recall=', '.join(f'{r:03d}' for r in reviews) or 'none yet; write what you currently think a quantum computer can do.'
            text += [f'### {eid:03d} · {ex["title"]}', '', f'**Mode:** {ex["mode"]} · **Planning time:** {minutes} minutes · **Recall:** {recall}', '', ex['task'], '', '**Submit:** the requested calculations/code or mathematical argument, plus an interpretation with units/target and assumptions where relevant. For simulations, report the realized result; do not replace it with its theoretical expectation.', '', f'[Hint and answer check](../solutions/{slug}.md#exercise-{eid:03d})', '']
            sol += [f'<a id="exercise-{eid:03d}"></a>', f'## {eid:03d} · {ex["title"]}', '', f'**Hint:** {ex["hint"]}', '', f'**Answer/check:** {ex["answer"]}', '']
        (ROOT/'course'/f'{slug}.md').write_text('\n'.join(text)+'\n')
        (ROOT/'solutions'/f'{slug}.md').write_text('\n'.join(sol)+'\n')
    CAPSTONE.update(id=365,module=27)
    bank.append(CAPSTONE)
    (ROOT/'course'/'365-capstone.md').write_text('# 365 · '+CAPSTONE['title']+'\n\n**Mode:** P plus mathematical derivations · **Time:** 6–10 hours, split across sessions.\n\n**Prerequisites:** modules 1–26.\n\n'+CAPSTONE['task']+'\n\n[Hint and assessment guide](../solutions/365-capstone.md)\n')
    (ROOT/'solutions'/'365-capstone.md').write_text('# Capstone assessment\n\n**Hint:** '+CAPSTONE['hint']+'\n\n'+CAPSTONE['answer']+'\n')
    index += ['| Final | `365` | [Audited noisy quantum search](course/365-capstone.md) |', '', '## What completion means', '', 'You should be able to calculate quantum states and measurements, implement core algorithms, reason about noise and error correction, distinguish query costs from hardware resources, and read advanced quantum-computing work critically. This is broad preparation, not exhaustive research expertise. Specialist follow-on study can deepen quantum complexity, fault-tolerant architectures, quantum chemistry, many-body simulation, and quantum signal processing.']
    (ROOT/'COURSE_MAP.md').write_text('\n'.join(index)+'\n')
    (ROOT/'data'/'exercises.json').write_text(json.dumps(bank,indent=2,ensure_ascii=False)+'\n')
    # Never overwrite learner progress when rebuilding the course.
    tracker=ROOT/'progress.csv'
    if not tracker.exists():
        with tracker.open('w',newline='') as f:
            writer=csv.writer(f)
            writer.writerow(['id','module','title','mode','completed_date','confidence_before_0_100','score_0_4','error_note','review_1','review_7','review_30','review_90'])
            for ex in bank: writer.writerow([ex['id'],ex['module'],ex['title'],ex['mode']]+['']*8)
    print(f'Rendered {len(bank)} exercises in {len(MODULES)} modules plus capstone.')

if __name__=='__main__':
    render()
