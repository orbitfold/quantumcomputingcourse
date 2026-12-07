"""Render verified resource metadata and a module-by-module preparation map."""
from pathlib import Path
import json
from build_course import MODULES
ROOT=Path(__file__).resolve().parents[1]

def main():
    intro='''# Readings, videos, and further study

The teaching notes define the inputs needed for the exercises. Use the assigned free reading for depth and the relevant video segment for another explanation. You do not need to watch an entire long lecture every time its code recurs. Pause, predict a result, and reproduce the calculation before continuing.

Resources were located or checked on2026-12-07. Links can change; playback, regional availability, and caption quality are not guaranteed. Videos are linked rather than copied. Books and papers retain their authors' rights.

## Optional paid books

- **Nielsen and Chuang, Quantum Computation and Quantum Information (10th anniversary edition).** [Publisher](https://www.cambridge.org/highereducation/books/quantum-computation-and-quantum-information/01E10196D0A682A6AEFFEA52D53BE9AE). A substantial companion: linear algebra and quantum mechanics for modules1–9, circuits and algorithms for10–18, noise/error correction/information for19–25. Use topic headings rather than edition-dependent page numbers.
- **Rieffel and Polak, Quantum Computing: A Gentle Introduction.** [MIT Press](https://mitpress.mit.edu/9780262526678/quantum-computing/). An alternative explanation of the mathematics, quantum information, and algorithms, especially useful alongside modules1–18.
- **Watrous, The Theory of Quantum Information.** [Publisher](https://www.cambridge.org/core/books/theory-of-quantum-information/AE4AA5638F808D2CFEB070C55431D897). Advanced follow-on work on mathematical quantum information, especially modules19–21 and25. The author also provides a [free manuscript and course materials](https://jhwatrous.github.io/books-and-courses.html). It is not a comprehensive algorithms or fault-tolerance text.

These books are optional; prices and editions should be checked with the publisher or library. No purchase is needed to complete the required exercises.

## Preparation map

| Module | Topic and reading | Video guide |
| --- | --- | --- |
'''
    lines=[intro]
    for i,m in enumerate(MODULES,1):
        reading=m['reading'].replace('|','&#124;').replace('\n',' ')
        lines.append(f'| {i:02d} | {m["title"]}. {reading} | [`{m["video"]}`](#{m["video"].lower()}) |')
    lines.extend(['','## Linked teaching resources',''])
    seen=set()
    for name in ('foundations','algorithms','advanced'):
        resources=json.loads((ROOT/'content'/f'{name}-resources.json').read_text())
        if isinstance(resources,dict):
            resources=resources.get('videos',[])+resources.get('readings',[])
        resources=[{**r,'id':r.get('id',r.get('code',f'{name.upper()}-R{j+1}')),'notes':r.get('notes',r.get('instructions',r.get('topics','Read the topic assigned by the module.')))} for j,r in enumerate(resources)]
        for r in resources:
            if r['id'] in seen: raise ValueError(f'duplicate resource {r["id"]}')
            seen.add(r['id'])
            lines.extend([f'<a id="{r["id"].lower()}"></a>',f'### {r["id"]}: {r["title"]}','','['+r['title']+']('+r['url']+')','',r.get('notes','Read the topic assigned by the module. Reproduce one calculation before attempting its exercises.'),''])
    for m in MODULES: assert m['video'] in seen,m['video']
    (ROOT/'RESOURCES.md').write_text('\n'.join(lines)+'\n')
    print(f'Rendered {len(seen)} resources and 26 module preparation assignments.')
if __name__=='__main__':main()
