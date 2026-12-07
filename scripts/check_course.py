"""Validate complete exercise structure, convention coverage, and local links."""
from pathlib import Path
import collections,csv,json,re
from urllib.parse import unquote
from build_course import MODULES
ROOT=Path(__file__).resolve().parents[1]

def anchors(text):
    found=set(re.findall(r'<a id="([^"]+)"',text))
    for heading in re.findall(r'^#+\s+(.+)$',text,re.M):
        found.add(re.sub(r'[^\w\- ]','',heading.lower()).replace(' ','-'))
    return found

def main():
    bank=json.loads((ROOT/'data/exercises.json').read_text())
    assert len(MODULES)==26 and len(bank)==365
    assert [e['id'] for e in bank]==list(range(1,366))
    assert len({e['title'] for e in bank})==365,'Duplicate title'
    for e in bank:
        assert e['mode'] in ('M','P','E')
        for k in ('title','task','hint','answer'): assert isinstance(e[k],str) and e[k].strip(),(e['id'],k)
        assert len(e['task'])>=50 and len(e['answer'])>=20,e['id']
        assert not re.search(r'\b(TODO|TBD|placeholder)\b',e['task'],re.I),e['id']
    for m,mod in enumerate(MODULES,1):
        entries=bank[(m-1)*14:m*14]
        assert len(entries)==14 and all(e['module']==m for e in entries)
        assert sum(e['mode']=='P' for e in entries)>=2,m
        assert len(mod['lesson'].split())>=300,m
        text=(ROOT/f'course/{m:02d}.md').read_text()
        sol=(ROOT/f'solutions/{m:02d}.md').read_text()
        for e in entries: assert e['task'] in text and e['answer'] in sol,e['id']
    assert bank[-1]['module']==27
    with (ROOT/'progress.csv').open() as f:
        assert [int(r['id']) for r in csv.DictReader(f)]==list(range(1,366))
    pages=list(ROOT.glob('*.md'))
    for folder in ('course','solutions','website'):pages.extend((ROOT/folder).glob('*.md'))
    count=0
    for page in pages:
        for href in re.findall(r'\]\(([^)]+)\)',page.read_text()):
            if href.startswith(('https://','http://','mailto:')):continue
            path,_,fragment=href.partition('#')
            target=(page.parent/unquote(path)).resolve() if path else page
            assert target.exists(),(str(page.relative_to(ROOT)),href)
            if fragment and target.suffix=='.md':assert unquote(fragment) in anchors(target.read_text()),(page.name,href)
            count+=1
    print(f'PASS: 365 unique exercises; 26 complete modules; all hints and answers; {count} local Markdown links.')
    print('Modes:',dict(collections.Counter(e['mode'] for e in bank)))
    print('Structural checks do not certify every proof or external video playback.')

if __name__=='__main__':main()
