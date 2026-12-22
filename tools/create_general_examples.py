"""Build illustrative native draw.io examples; no project execution is claimed."""
from pathlib import Path
import xml.etree.ElementTree as E

R=Path(__file__).resolve().parents[1]
doc=E.Element('mxfile',host='app.diagrams.net')
def page(name):
 d=E.SubElement(doc,'diagram',name=name,id=name)
 root=E.SubElement(E.SubElement(d,'mxGraphModel',page='1',background='#ffffff'),'root')
 E.SubElement(root,'mxCell',id='0');E.SubElement(root,'mxCell',id='1',parent='0')
 return root
def node(r,key,label,x,y,w=180,h=65,style='',parent='1'):
 c=E.SubElement(r,'mxCell',id=key,value=label,vertex='1',parent=parent,style='html=1;fontFamily=Arial;fontSize=16;whiteSpace=wrap;fontColor=#172b42;strokeColor=#334155;'+style)
 E.SubElement(c,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),attrib={'as':'geometry'})
def edge(r,key,label,a,b,style=''):
 c=E.SubElement(r,'mxCell',id=key,value=label,edge='1',parent='1',source=a,target=b,style='edgeStyle=none;rounded=0;html=1;fontSize=14;fontFamily=Arial;labelBackgroundColor=#ffffff;endArrow=block;endFill=1;strokeColor=#334155;'+style)
 E.SubElement(c,'mxGeometry',relative='1',attrib={'as':'geometry'})
r=page('Use case')
node(r,'system','Dispute portal',220,20,440,350,'swimlane;startSize=36;fillColor=#eff6ff;')
node(r,'buyer','Buyer',50,150,65,100,'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;')
node(r,'view','View dispute history',90,75,250,70,'ellipse;fillColor=#ffffff;',parent='system')
node(r,'close','Resolve dispute',90,220,250,70,'ellipse;fillColor=#ffffff;',parent='system')
edge(r,'u1','', 'buyer','view','endArrow=none;')
edge(r,'u2','', 'buyer','close','endArrow=none;')
r=page('Derived dispute state')
node(r,'s0','No open dispute',30,70,240,80,'rounded=1;fillColor=#dcfce7;')
node(r,'s1','Open dispute exists',450,70,240,80,'rounded=1;fillColor=#fef3c7;')
edge(r,'open','open [valid]', 's0','s1','exitX=1;exitY=0.25;entryX=0;entryY=0.25;')
edge(r,'close','resolve [last open dispute]', 's1','s0','exitX=0;exitY=0.75;entryX=1;entryY=0.75;')
node(r,'note','Illustrative derived state: recomputed from event history. Invalid events do not change this projection.',30,215,660,65,'text;strokeColor=none;fillColor=none;align=left;')
r=page('CFG')
for key,label,x,y in [('n1','1',225,20),('n2','2',225,140),('n3','3',70,270),('n4','4',380,270),('n5','5',225,400)]:node(r,key,label,x,y,54,54,'ellipse;fillColor=#eff6ff;')
for i,(a,b,t) in enumerate([('n1','n2',''),('n2','n3','T'),('n2','n4','F'),('n3','n5',''),('n4','n5','')]):edge(r,'c'+str(i),t,a,b)
r=page('Architecture')
for key,label,x,y,col in [('ui','Web UI',30,80,'#dcfce7'),('api','API gateway',320,80,'#dbeafe'),('svc','Dispute service',610,80,'#ede9fe'),('db','Service database',610,270,'#f1f5f9')]:node(r,key,label,x,y,190,80,'rounded=1;fillColor='+col+';')
edge(r,'a1','HTTPS', 'ui','api');edge(r,'a2','HTTP', 'api','svc');edge(r,'a3','SQL', 'svc','db')
node(r,'caption','Illustrative deployment view; arrows describe dependencies, not measured runtime health.',30,420,770,65,'text;strokeColor=none;fillColor=none;align=left;')
p=R/'skills/drawio-diagrams/assets/model-examples.drawio'
E.indent(doc);E.ElementTree(doc).write(p,encoding='utf-8',xml_declaration=True)
