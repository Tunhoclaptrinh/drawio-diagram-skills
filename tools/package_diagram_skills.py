"""Reproducible package + extracted-package smoke check for the newer skills."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT=Path(__file__).resolve().parents[1]
ALLOWED={'drawio-diagrams','uml-drawio'}
def package(name,output):
    if name not in ALLOWED:raise ValueError('Unsupported skill')
    source=ROOT/'skills'/name
    version=(source/'VERSION').read_text().strip()
    entries={}
    for p in sorted(source.rglob('*')):
        rel=p.relative_to(source)
        if any(part.startswith('.') or part=='__pycache__' for part in rel.parts):continue
        if p.is_symlink():raise ValueError('Symlinks must not enter packages')
        if p.is_file():entries[f'{name}/{rel.as_posix()}']=p.read_bytes()
    files={k:hashlib.sha256(v).hexdigest() for k,v in entries.items()}
    entries[f'{name}/MANIFEST.json']=(json.dumps({'name':name,'version':version,'files':files},indent=2)+'\n').encode()
    output.mkdir(parents=True,exist_ok=True)
    target=output/f'{name}-{version}.zip'
    with ZipFile(target,'w',ZIP_DEFLATED,compresslevel=9) as z:
        for key,data in sorted(entries.items()):
            info=ZipInfo(key,(2020,1,1,0,0,0));info.compress_type=ZIP_DEFLATED;info.external_attr=0o100644<<16
            z.writestr(info,data)
    with tempfile.TemporaryDirectory() as temp:
        folder=Path(temp)
        with ZipFile(target) as z:
            if z.testzip():raise ValueError('Corrupt archive')
            z.extractall(folder)
        for key,want in files.items():
            if hashlib.sha256((folder/key).read_bytes()).hexdigest()!=want:raise ValueError('Digest mismatch: '+key)
        subprocess.run([sys.executable,'-B','-m','unittest','discover','-s',str(folder/name/'tests')],check=True)
    digest=hashlib.sha256(target.read_bytes()).hexdigest()
    target.with_suffix('.zip.sha256').write_text(f'{digest}  {target.name}\n')
    return {'name':name,'version':version,'files':len(entries),'sha256':digest,'archive':target.name,'extracted_tests':'passed'}
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output-dir',type=Path,required=True);args=parser.parse_args()
    reports=[package(n,args.output_dir) for n in sorted(ALLOWED)]
    (args.output_dir/'PACKAGES.json').write_text(json.dumps(reports,indent=2)+'\n')
    print(json.dumps(reports,indent=2))
