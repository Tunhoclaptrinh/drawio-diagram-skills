#!/usr/bin/env python3
"""UML sequence diagrams (BCE lifeline heads) written as draw.io files from a Mermaid-like text."""
import argparse, html, re, xml.etree.ElementTree as ET
from pathlib import Path

KINDS=("actor","external","boundary","gateway","control","entity","database","queue")
F="fontFamily=Arial;html=1;"
INK="#172b42"; LINE="#334155"

class Page:
    def __init__(s,key,title):
        s.key,s.name=key,title; s.n=0
        s.model=ET.Element("mxGraphModel",page="1",background="#ffffff")
        s.root=ET.SubElement(s.model,"root")
        ET.SubElement(s.root,"mxCell",id="0"); ET.SubElement(s.root,"mxCell",id="1",parent="0")
    def v(s,value,style,x,y,w,h,key=None,parent="1"):
        s.n+=1; key=key or f"v{s.n}"
        c=ET.SubElement(s.root,"mxCell",id=key,value=value,style=F+style,vertex="1",parent=parent)
        ET.SubElement(c,"mxGeometry",x=str(x),y=str(y),width=str(w),height=str(h),**{"as":"geometry"})
        return key
    def e(s,value,style,src=None,dst=None,p0=None,p1=None,points=(),pos=0,off=(0,0)):
        s.n+=1
        attrs=dict(id=f"e{s.n}",value=value,style=F+"edgeStyle=none;rounded=0;fontColor=#172b42;labelBackgroundColor=#ffffff;strokeColor=#334155;"+style,edge="1",parent="1")
        if src: attrs["source"]=src
        if dst: attrs["target"]=dst
        c=ET.SubElement(s.root,"mxCell",**attrs)
        g=ET.SubElement(c,"mxGeometry",relative="1",x=str(pos),**{"as":"geometry"})
        if p0: ET.SubElement(g,"mxPoint",x=str(p0[0]),y=str(p0[1]),**{"as":"sourcePoint"})
        if p1: ET.SubElement(g,"mxPoint",x=str(p1[0]),y=str(p1[1]),**{"as":"targetPoint"})
        if points:
            a=ET.SubElement(g,"Array",**{"as":"points"})
            for x,y in points: ET.SubElement(a,"mxPoint",x=str(x),y=str(y))
        ET.SubElement(g,"mxPoint",x=str(off[0]),y=str(off[1]),**{"as":"offset"})

def title(p,w):
    p.v(f"<b>{p.name}</b>",f"text;align=left;verticalAlign=middle;fontSize=22;fontColor={INK};",30,14,max(w,700),34)

def wrap(t,n):
    out=[]
    for part in t.replace("<br/>","\n").split("\n"):
        line=""
        for word in part.split():
            if line and len(line)+len(word)+1>n: out.append(line); line=word
            else: line=(line+" "+word).strip()
        out.append(line)
    return out

def head(p,label,kind,x):
    name=html.escape(label)
    base=f"fontColor={INK};strokeColor={LINE};"
    shape,stereo,fill,w={"actor":("umlActor","","#ffffff",22),"external":("umlActor","external system","#d4d4d4",22),
        "boundary":("umlBoundary","boundary","#dcfce7",46),"gateway":("umlBoundary","boundary: gateway","#ede9fe",46),
        "control":("umlControl","control","#dbeafe",34),"entity":("umlEntity","entity","#f1f5f9",34),
        "database":("umlEntity","entity: database","#e2e8f0",34),"queue":("mxgraph.flowchart.direct_data","message broker","#fde68a",54)}[kind]
    p.v("",f"shape={shape};{base}fillColor={fill};strokeWidth=1.5;",x-w/2,52,w,34)
    text=(f"«{stereo}»<br>" if stereo else "")+f"<b>{name}</b>"
    p.v(text,f"text;align=center;verticalAlign=top;fontSize=12;fontColor={INK};labelBackgroundColor=#ffffff;",x-110,87,220,32)

def sequence(text,stem,name,legend="Filled arrow: synchronous call · open solid: asynchronous message · dashed: reply"):
    lines=[l.strip() for l in text.splitlines() if l.strip() and not l.strip().startswith("%%")]
    parts=[]; body=[]; kinds={}
    for l in lines:
        if l in ("sequenceDiagram","autonumber"): continue
        m=re.match(r"^participant\s+(\w+)(?:\s+as\s+(.*?))?(?:\s*<<(\w+)>>)?$",l)
        if m:
            key,label,kind=m.groups(); kind=kind or "control"
            if kind not in KINDS: raise SystemExit(f"unknown kind <<{kind}>>; use one of {', '.join(KINDS)}")
            if key in kinds: raise SystemExit(f"duplicate participant: {key}")
            parts.append((key,label or key)); kinds[key]=kind
        else: body.append(l)
    if not parts: raise SystemExit("at least one participant is required")
    GAP=250; msgs=[]; notes_at=[]; X={a:150+i*GAP for i,(a,_) in enumerate(parts)}; W=300+(len(parts)-1)*GAP
    last=parts[-1][0]
    if any(re.match(rf"^{last}\s*-{{1,2}}>>\s*{last}\s*:",l) for l in body): W+=GAP-90
    p=Page(stem,name); title(p,W)
    y=150; num=0; stack=[]; frames=[]; later=[]
    broker=lambda k:kinds[k]=="queue"
    for l in body:
        m=re.match(r"^(\w+)\s*(-{1,2}>>|-\))\s*(\w+)\s*:\s*(.*)$",l)
        if m:
            a,arrow,b,text=m.groups()
            if a not in X or b not in X: raise SystemExit("message uses an undeclared participant")
            num+=1
            text=f"{num}. {text}"
            is_async=broker(a) or broker(b) or arrow=="-)"
            if is_async: style="dashed=0;endArrow=open;endSize=10;"
            elif arrow=="-->>": style="dashed=1;endArrow=open;endSize=10;"
            else: style="dashed=0;endArrow=block;endFill=1;endSize=8;"
            span=abs(X[b]-X[a]) if a!=b else GAP-30
            rows=wrap(text,max(20,int(span/7)))
            y+=16*len(rows)+26
            label="<br>".join(html.escape(r) for r in rows)
            msgs.append((len(later),a,b,y,"async" if is_async else "reply" if arrow=="-->>" else "call"))
            if a==b:
                later.append(("",style,(X[a],y),(X[a],y+20),[(X[a]+36,y),(X[a]+36,y+20)]))
                later.append(("t",label,X[a]+44,y-8*len(rows),GAP-50,16*len(rows)+8)); y+=24
            else:
                later.append(("",style,(X[a],y),(X[b],y),[]))
                later.append(("t",label,min(X[a],X[b])+4,y-16*len(rows)-3,span-8,16*len(rows)))
            continue
        m=re.match(r"^Note over ([\w,]+)\s*:\s*(.*)$",l)
        if m:
            ks=m[1].split(",")
            if any(k not in X for k in ks): raise SystemExit("note uses an undeclared participant")
            x0=min(X[k] for k in ks); x1=max(X[k] for k in ks)
            w=max(x1-x0+80,220); cx=(x0+x1)/2
            for k in ks: notes_at.append((k,y+40,len(msgs)))
            rows=wrap(m[2],int(w/7.2)); h=16*len(rows)+14; y+=14
            later.append(("n","<br>".join(html.escape(r) for r in rows),cx-w/2,y,w,h)); y+=h
            continue
        m=re.match(r"^(alt|loop|opt)\s+(.*)$",l)
        if m:
            y+=24; stack.append([m[1],m[2],y,[],len(stack)]); y+=26; continue
        m=re.match(r"^else\s*(.*)$",l)
        if m:
            if not stack or stack[-1][0]!="alt": raise SystemExit("else requires an open alt fragment")
            y+=18; stack[-1][3].append((y,m[1])); y+=22; continue
        if l=="end":
            if not stack: raise SystemExit("end without an open fragment")
            y+=18; f=stack.pop(); frames.append((*f,y)); continue
        raise SystemExit(f"{stem}: unsupported line: {l}")
    if stack: raise SystemExit("unclosed combined fragment")
    end=y+30
    for kind,cond,y0,elses,depth,y1 in sorted(frames,key=lambda f:f[4]):
        x=40+depth*16; w=W-80-depth*32
        p.v("<b>%s</b>"%("opt" if kind=="alt" and not elses else kind),f"shape=umlFrame;width=56;height=24;fillColor=#f1f5f9;strokeColor=#64748b;fontColor={INK};fontSize=13;",x,y0,w,y1-y0)
        p.v(f"[{html.escape(cond)}]",f"text;align=left;fontSize=13;fontStyle=2;fontColor={INK};labelBackgroundColor=#ffffff;",x+64,y0+2,w-70,20)
        for ey,c in elses:
            p.e("","dashed=1;endArrow=none;strokeColor=#64748b;",p0=(x,ey),p1=(x+w,ey))
            p.v(f"[{html.escape(c)}]",f"text;align=left;fontSize=13;fontStyle=2;fontColor={INK};labelBackgroundColor=#ffffff;",x+10,ey+2,min(420,w-20),18)
    # activation bar: from the incoming call to the reply, or to the last thing it does
    bars=[]
    people={a for a,_ in parts if kinds[a] in ("actor","database","queue")}
    for i,(idx,a,b,ym,kind) in enumerate(msgs):
        if a==b or kind=="reply" or b in people: continue
        if any(k==b and y0<=ym<=y1 for k,y0,y1 in bars): continue
        end_y=ym+14
        for j in range(i+1,len(msgs)):
            _,a2,b2,y2,k2=msgs[j]
            if a2==b: end_y=y2+(20 if a2==b2 else 0)
            if a2==b and b2==a and k2=="reply": break
            if b2==b and a2!=b and k2!="reply": break
        for k,yn,nm in notes_at:
            if k==b and nm==i+1 and end_y<yn: end_y=yn
        bars.append((b,ym,end_y+4))
    # keeps working after a reply (bar closed in an earlier alt operand): open a new one
    for i,(_,a,b,ym,kind) in enumerate(msgs):
        if kind!="reply" or b in people or b==parts[0][0] or any(k==b and y0<=ym<=y1 for k,y0,y1 in bars): continue
        last_y=None
        for _,a2,b2,y2,k2 in msgs[i+1:]:
            if a2==b: last_y=y2
            elif b2==b: break
        if last_y: bars.append((b,ym,last_y+4))
    for a,label in parts:
        head(p,label,kinds[a],X[a])
        p.e("","dashed=1;endArrow=none;strokeColor=#94a3b8;",p0=(X[a],126),p1=(X[a],end))
    for k,y0,y1 in bars:
        p.v("",f"fillColor=#ffffff;strokeColor={LINE};isDecor=1;",X[k]-5,y0,10,y1-y0)
    def on(k,yy): return any(b==k and y0-1<=yy<=y1+1 for b,y0,y1 in bars)
    for idx,a,b,ym,kind in msgs:
        tag,st,p0,p1,pts=later[idx]
        d=1 if X[b]>X[a] else -1
        if a==b:
            if on(a,ym): later[idx]=(tag,st,(p0[0]+5,p0[1]),(p1[0]+5,p1[1]),pts)
        else:
            later[idx]=(tag,st,(p0[0]+(5*d if on(a,ym) else 0),p0[1]),(p1[0]-(5*d if on(b,ym) else 0),p1[1]),pts)
    for item in later:
        if item[0]=="": p.e("",item[1],p0=item[2],p1=item[3],points=item[4])
        elif item[0]=="t": p.v(item[1],f"text;align=center;verticalAlign=bottom;fontSize=13;fontColor={INK};labelBackgroundColor=#ffffff;",*item[2:])
        else: p.v(item[1],f"shape=note;size=12;whiteSpace=wrap;fillColor=#fff7cc;strokeColor=#a16207;fontSize=12;fontColor={INK};align=center;",*item[2:])
    p.v(legend,f"text;align=left;fontSize=12;fontColor=#475569;",30,end+14,W,20)
    return p

def build(sources, out):
    doc=ET.Element("mxfile",host="app.diagrams.net")
    for path in sources:
        text=Path(path).read_text(encoding="utf-8")
        m=re.search(r"^%%\s*title:\s*(.+)$",text,re.M)
        page=sequence(text,Path(path).stem,m[1].strip() if m else Path(path).stem)
        ET.SubElement(doc,"diagram",id=page.key,name=page.name).append(page.model)
    ET.indent(doc); ET.ElementTree(doc).write(out,encoding="utf-8",xml_declaration=True)

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("sources",nargs="+"); a.add_argument("-o","--output",required=True)
    args=a.parse_args(); build(args.sources,args.output)

if __name__=="__main__": main()
