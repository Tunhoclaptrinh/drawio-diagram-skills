"""Validate generated HTML links, image metadata and IDs without network access."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import argparse,json
class Document(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.refs=[];self.errors=[];self.headings=0;self.title=False;self.language=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='html':self.language=a.get('lang')
        if tag=='title':self.title=True
        if tag=='h1':self.headings+=1
        if tag=='img' and 'src' in a:
            if not a.get('alt'):self.errors.append('Image has no alternative text')
            if not a.get('width') or not a.get('height'):
                # Legacy diagnostic figures keep their original source markup.
                if 'legacy-' not in a['src']:self.errors.append('Image has no intrinsic dimensions: '+a['src'])
        for attr in ['href','src','data-image']:
            if a.get(attr):self.refs.append(a[attr])
def check_site(root,max_bytes=None):
    root=Path(root).resolve();docs={};errors=[]
    for p in root.rglob('*.html'):
        d=Document();d.feed(p.read_text());docs[p]=d
        if d.headings!=1:d.errors.append('Expected one h1')
        if d.language!='vi':d.errors.append('Expected Vietnamese document language')
        if not d.title:d.errors.append('Missing title')
        if len(d.ids)!=len(set(d.ids)):d.errors.append('Duplicate ID')
        errors.extend(str(p.relative_to(root))+': '+e for e in d.errors)
    checked=0
    for p,d in docs.items():
        for ref in d.refs:
            u=urlsplit(ref)
            if u.scheme or u.netloc:continue
            target=(p.parent/unquote(u.path)).resolve() if u.path else p
            if root!=target and root not in target.parents:errors.append('Link escapes generated site: '+ref);continue
            if target.is_dir():target=target/'index.html'
            if not target.exists():errors.append(str(p.relative_to(root))+': broken link '+ref);continue
            if u.fragment and target in docs and u.fragment not in docs[target].ids:errors.append(str(p.relative_to(root))+': missing anchor '+ref)
            checked+=1
    size=sum(p.stat().st_size for p in root.rglob('*') if p.is_file())
    if max_bytes and size>max_bytes:errors.append('Generated site exceeds selected byte budget')
    return {'passed':not errors,'html_pages':len(docs),'local_references_checked':checked,'bytes':size,'errors':errors}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('site',type=Path);p.add_argument('--max-bytes',type=int);p.add_argument('--report',type=Path);a=p.parse_args();r=check_site(a.site,a.max_bytes)
    if a.report:a.report.parent.mkdir(parents=True,exist_ok=True);a.report.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r['passed'] else 1)
if __name__=='__main__':main()
