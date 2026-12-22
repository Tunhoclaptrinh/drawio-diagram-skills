#!/usr/bin/env python3
"""Geometric overlap check on rendered draw.io pages. Usage: check_overlap.py FILE.drawio RENDER_DIR [more pairs]"""
import sys, json, glob, subprocess, tempfile, re, os, hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from doctor import chrome_path

JS = """<script>
const out={};
for(const g of document.querySelectorAll('g[data-cell-id]')){
  const id=g.getAttribute('data-cell-id'); if(id==='0'||id==='1')continue;
  const rects=[];
  for(const fo of g.querySelectorAll('foreignObject')){
    if(fo.closest('g[data-cell-id]')!==g)continue;
    const w=document.createTreeWalker(fo,NodeFilter.SHOW_TEXT);let n;
    while(n=w.nextNode()){ if(!n.textContent.trim())continue; const r=document.createRange();r.selectNodeContents(n);
      for(const b of r.getClientRects()) rects.push([b.left,b.top,b.right,b.bottom]); }
  }
  for(const t of g.querySelectorAll('text')){
    if(t.closest('g[data-cell-id]')!==g||t.closest('switch')||!t.textContent.trim())continue;
    const b=t.getBoundingClientRect(); rects.push([b.left,b.top+2,b.right,b.bottom-2]); }
  if(rects.length) out[id]=rects;
}
const s=document.querySelector('svg').getBoundingClientRect();
document.body.setAttribute('data-r',JSON.stringify({o:[s.left,s.top],t:out}));
</script>"""

def measure(svg):
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/"p.html"
        f.write_text('<!doctype html><meta charset="utf-8"><body style="margin:0">'+Path(svg).read_text()+JS)
        dom=subprocess.run([chrome_path(),"--headless=new","--disable-gpu","--no-sandbox","--window-size=2400,2000","--dump-dom",f.as_uri()],capture_output=True,text=True,timeout=60).stdout
    m=re.search(r'data-r="([^"]*)"',dom)
    import html
    r=json.loads(html.unescape(m[1])); ox,oy=r["o"]
    return {k:[(a-ox,b-oy,c-ox,d-oy) for a,b,c,d in v] for k,v in r["t"].items()}

def inter(a,b,pad=1.5):
    return a[0]+pad<b[2] and b[0]+pad<a[2] and a[1]+pad<b[3] and b[1]+pad<a[3]
def seg_hits(p,q,r,pad=2):
    x0,y0,x1,y1=r[0]+pad,r[1]+pad,r[2]-pad,r[3]-pad
    if x0>=x1 or y0>=y1: return False
    dx,dy=q[0]-p[0],q[1]-p[1]; t0,t1=0.0,1.0
    for pk,qk in ((-dx,p[0]-x0),(dx,x1-p[0]),(-dy,p[1]-y0),(dy,y1-p[1])):
        if abs(pk)<1e-9:
            if qk<0: return False
            continue
        t=qk/pk
        if pk<0: t0=max(t0,t)
        else: t1=min(t1,t)
    return t0<t1

def check(drawio,outdir):
    pages=ET.parse(drawio).getroot().findall("diagram")
    renders=sorted(glob.glob(f"{outdir}/*.render.json"))
    if not pages or len(pages)!=len(renders):
        raise ValueError("Expected one render report per diagram page")
    for rj in renders:
        data=json.loads(Path(rj).read_text())
        if data.get("sourceSha256")!=hashlib.sha256(Path(drawio).read_bytes()).hexdigest():
            raise ValueError("Render report is stale for this drawing")
        svg=Path(rj.replace(".render.json",".svg"))
        if data.get("svgSha256")!=hashlib.sha256(svg.read_bytes()).hexdigest():
            raise ValueError("SVG does not match its render report")
    total=0
    for page,rj in zip(pages,renders):
        info={}
        root=page.find("mxGraphModel/root")
        for el in root:
            cell=el if el.tag=="mxCell" else el.find("mxCell")
            if cell is None: continue
            info[el.get("id")]=dict(style=cell.get("style",""),edge=cell.get("edge")=="1",src=cell.get("source"),dst=cell.get("target"),
                                    label=re.sub(r"<[^>]+>"," ",el.get("value") or el.get("label") or "").strip(),kind=el.get("bpmnType",""))
        d=json.load(open(rj))
        text=measure(rj.replace(".render.json",".svg"))
        # map model coordinates to SVG coordinates
        svg=Path(rj.replace(".render.json",".svg")).read_text()
        v0=d["vertices"][0]
        m=re.search(r'data-cell-id="%s"><g[^>]*><rect x="([-\d.]+)" y="([-\d.]+)"'%re.escape(v0["id"]),svg)
        if m: dx,dy=float(m[1])-v0["x"],float(m[2])-v0["y"]
        else: dx,dy=-d["bounds"]["x"],-d["bounds"]["y"]
        boxes={v["id"]:(v["x"]+dx,v["y"]+dy,v["x"]+v["width"]+dx,v["y"]+v["height"]+dy) for v in d["vertices"]}
        edges={e["id"]:[(p["x"]+dx,p["y"]+dy) for p in e["points"]] for e in d["edges"]}
        def container(k):
            s,i=info[k]["style"],info[k]
            return i["kind"] in ("participant","lane") or "umlFrame" in s or ("fillColor=none" in s and "dashed=1" in s)
        def plain(k): return info[k]["style"].split(";")[0]=="text" or ";text;" in info[k]["style"]
        solid=[k for k in boxes if k in info and not container(k) and not plain(k) and "isDecor=1" not in info[k]["style"]]
        def inside(a,b): return a[0]>=b[0]-1 and a[1]>=b[1]-1 and a[2]<=b[2]+1 and a[3]<=b[3]+1
        issues=set()
        ids=[k for k in text if k in info]
        short=lambda k:(info[k]["label"] or k)[:34]
        for i,a in enumerate(ids):
            for b in ids[i+1:]:
                if any(inter(x,y) for x in text[a] for y in text[b]): issues.add(f"text over text: «{short(a)}» ↔ «{short(b)}»")
        for e,pts in edges.items():
            if e not in info: continue
            ends=(info[e]["src"],info[e]["dst"])
            lifeline="#94a3b8" in info[e]["style"]   # lifelines run under notes
            for p,q in zip(pts,pts[1:]):
                for k in solid:
                    if lifeline and "shape=note" in info[k]["style"]: continue
                    if k in ends or any(n and n in boxes and inside(boxes[n],boxes[k]) for n in ends): continue
                    if seg_hits(p,q,boxes[k],4): issues.add(f"line through shape: «{short(e)}» qua «{short(k)}»")
                for k in ids:
                    if k==e: continue
                    st=info[k]["style"]
                    if "labelBackgroundColor=#ffffff" in st and plain(k): continue   # opaque label drawn above the line
                    if not (info[k]["edge"] or plain(k)): continue
                    if any(seg_hits(p,q,r,2) for r in text[k]): issues.add(f"line through text: «{short(e)}» qua «{short(k)}»")
        # labels straddling a frame or lane border
        for c in [k for k in boxes if k in info and container(k)]:
            x0,y0,x1,y1=boxes[c]
            sides=[((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x0,y1),(x1,y1)),((x0,y0),(x0,y1))]
            for k in ids:
                if k==c or container(k): continue
                if any(seg_hits(p,q,(r[0]-2,r[1]-5,r[2]+2,r[3]+5),1) for p,q in sides for r in text[k]): issues.add(f"text on a frame border: «{short(k)}» ↔ «{short(c)}»")
        for k in ids:
            if info[k]["edge"]:
                for n in solid:
                    if any(inter(r,boxes[n],3) for r in text[k]): issues.add(f"edge label over shape: «{short(k)}» ↔ «{short(n)}»")
            elif k in solid and "verticalLabelPosition" not in info[k]["style"] and "labelPosition" not in info[k]["style"]:
                b=boxes[k]
                if any(r[0]<b[0]-2 or r[2]>b[2]+2 or r[1]<b[1]-2 or r[3]>b[3]+2 for r in text[k]): issues.add(f"text overflows shape: «{short(k)}»")
        if issues:
            print(f"--- {Path(drawio).name} · {page.get('name')}")
            for s in sorted(issues): print("   ",s)
        total+=len(issues)
    return total

if __name__=="__main__":
    if len(sys.argv)<3 or len(sys.argv)%2!=1:
        raise SystemExit("Usage: check_overlap.py FILE.drawio RENDER_DIR [more pairs]")
    n=sum(check(a,b) for a,b in zip(sys.argv[1::2],sys.argv[2::2]))
    print("issues:",n); sys.exit(1 if n else 0)
