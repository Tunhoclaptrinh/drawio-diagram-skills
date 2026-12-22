#!/usr/bin/env python3
"""Build this skill only; verify the ZIP in an isolated extraction with no sibling skills."""
import argparse,hashlib,json,re,subprocess,sys,tempfile
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
SKILL=Path(__file__).resolve().parents[1]
IGNORE={'__pycache__','output','dist','.bpmn-runtime','.drawio-runtime'}
def package(output,drawio_root=None,evidence=None):
    name=SKILL.name;version=(SKILL/'VERSION').read_text().strip()
    if not re.fullmatch(r'[a-z0-9-]+',name) or not re.fullmatch(r'\d+\.\d+\.\d+(?:-[a-z0-9.]+)?',version):raise ValueError('Invalid skill name/version')
    entries={}
    for p in sorted(SKILL.rglob('*')):
        rel=p.relative_to(SKILL)
        if any(x.startswith('.') or x in IGNORE for x in rel.parts) or p.suffix=='.pyc':continue
        if p.is_symlink():raise ValueError('Symlink in package: '+str(rel))
        if p.is_file():entries[name+'/'+rel.as_posix()]=p.read_bytes()
    hashes={k:hashlib.sha256(v).hexdigest() for k,v in entries.items()}
    entries[name+'/MANIFEST.json']=(json.dumps({'name':name,'version':version,'files':hashes,'runtime_dependencies':'Python stdlib; rendering needs external Chrome and official draw.io viewer, no sibling skill.'},indent=2)+'\n').encode()
    output=Path(output).resolve();output.mkdir(parents=True,exist_ok=True);archive=output/f'{name}-{version}.zip'
    with ZipFile(archive,'w',ZIP_DEFLATED,compresslevel=9) as z:
        for key,data in sorted(entries.items()):
            info=ZipInfo(key,(2020,1,1,0,0,0));info.compress_type=ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,data)
    with tempfile.TemporaryDirectory(prefix='single-skill-') as temporary:
        root=Path(temporary)
        with ZipFile(archive) as z:
            if z.testzip():raise ValueError('Corrupt ZIP')
            z.extractall(root)
        for key,want in hashes.items():
            if hashlib.sha256((root/key).read_bytes()).hexdigest()!=want:raise ValueError('Hash mismatch: '+key)
        skill=root/name
        subprocess.run([sys.executable,'-I','-B','-m','unittest','discover','-s',str(skill/'tests')],cwd=root,check=True)
        # The temporary root contains exactly one skill. Render through that skill's own scripts.
        rendered=False
        if drawio_root:
            source=skill/'assets'/('example-equipment-reservation.drawio' if name=='bpmn-drawio' else 'examples.drawio')
            preview=Path(evidence).resolve() if evidence else output/(name+'-smoke-render')
            mode='preserve' if name=='sequence-drawio' else 'plain'
            subprocess.run([sys.executable,'-E','-B',str(skill/'scripts/render_drawio.py'),str(source),'--drawio-root',str(Path(drawio_root).resolve()),'--output-dir',str(preview),'--text-mode',mode],cwd=root,check=True)
            if name=='bpmn-drawio':
                audit=skill/'scripts/audit_drawio.py'
                subprocess.run([sys.executable,'-B',str(audit),str(source),'--render-dir',str(preview),'--palette','monochrome','--require-supported','--strict-layout','--report',str(preview/'audit.json')],cwd=root,check=True)
                color=skill/'assets/example-equipment-reservation-color.drawio';color_out=preview/'color'
                subprocess.run([sys.executable,'-E','-B',str(skill/'scripts/render_drawio.py'),str(color),'--drawio-root',str(Path(drawio_root).resolve()),'--output-dir',str(color_out),'--text-mode','plain'],cwd=root,check=True)
                subprocess.run([sys.executable,'-B',str(audit),str(color),'--render-dir',str(color_out),'--compare',str(source),'--palette','bizagi-inspired','--require-supported','--strict-layout','--report',str(color_out/'audit.json')],cwd=root,check=True)
            if name=='sequence-drawio':subprocess.run([sys.executable,'-B',str(skill/'scripts/check_overlap.py'),str(source),str(preview)],cwd=root,check=True)
            rendered=True
    digest=hashlib.sha256(archive.read_bytes()).hexdigest();archive.with_suffix('.zip.sha256').write_text(f'{digest}  {archive.name}\n')
    report={'name':name,'version':version,'archive':archive.name,'bytes':archive.stat().st_size,'sha256':digest,'files':len(entries),'isolated_tests':'passed','isolated_render':'passed' if rendered else 'not_requested'}
    (output/(name+'-package-checks.json')).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report));return archive
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output-dir',type=Path,required=True);p.add_argument('--drawio-root',type=Path);p.add_argument('--render-evidence',type=Path);a=p.parse_args()
    package(a.output_dir,a.drawio_root,a.render_evidence)
