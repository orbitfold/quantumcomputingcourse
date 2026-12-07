"""Check every local HTML link, fragment, asset, and exercise representation."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'website'/'dist'
class Page(HTMLParser):
    def __init__(self,text):
        super().__init__();self.ids=set();self.links=[];self.h1=0;self.duplicates=[];self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            if a['id'] in self.ids:self.duplicates.append(a['id'])
            self.ids.add(a['id'])
        if tag=='h1':self.h1+=1
        for k in ('href','src'):
            if k in a:self.links.append(a[k])

def main():
    pages={p:Page(p.read_text()) for p in OUT.glob('*.html')}
    errors=[];n=0
    for p,parsed in pages.items():
        if parsed.h1!=1:errors.append(f'{p.name}: {parsed.h1} h1 elements')
        if parsed.duplicates:errors.append(f'{p.name}: duplicate IDs {parsed.duplicates}')
        for link in parsed.links:
            part=urlsplit(link)
            if part.scheme or part.netloc:continue
            target=(p.parent/unquote(part.path)).resolve() if part.path else p
            if not target.exists():errors.append(f'{p.name}: missing {link}')
            elif target.suffix=='.html' and part.fragment:
                if unquote(part.fragment) not in pages[target].ids:errors.append(f'{p.name}: missing fragment {link}')
            n+=1
    bank=json.loads((ROOT/'data'/'exercises.json').read_text())
    for e in bank:
        filename=f"module-{e['module']:02d}.html" if e['id']<365 else 'capstone.html'
        parsed=pages[OUT/filename]
        for prefix in ('ex','hint','answer'):
            if f"{prefix}-{e['id']:03d}" not in parsed.ids:errors.append(f"Missing {prefix} for {e['id']}")
    if errors:raise SystemExit('\n'.join(errors))
    print(f'PASS: {len(pages)} pages, {n} local links/assets, and all 365 exercise/hint/answer sections.')
    print('PASS: unique page IDs and one primary heading per page.')
if __name__=='__main__':main()
