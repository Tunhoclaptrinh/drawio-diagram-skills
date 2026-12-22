"""Render and structurally check the two newer skills using the pinned external viewer."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
def run(*args):subprocess.run([sys.executable,'-B',*map(str,args)],check=True)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--drawio-root',type=Path,required=True);p.add_argument('--output-dir',type=Path,required=True);a=p.parse_args()
    a.output_dir.mkdir(parents=True,exist_ok=True)
    skills=ROOT/'skills';renderer=skills/'bpmn-drawio/scripts/render_drawio.py'
    source=skills/'drawio-diagrams/assets/model-examples.drawio'
    run(skills/'drawio-diagrams/scripts/inspect_drawio.py',source,'--report',a.output_dir/'general-structure.json')
    run(skills/'drawio-diagrams/scripts/inspect_drawio.py',source,'--page','CFG','--numbered-cfg','--report',a.output_dir/'cfg.json')
    run(renderer,source,'--drawio-root',a.drawio_root,'--output-dir',a.output_dir/'general','--text-mode','plain')
    seq=a.output_dir/'borrow.drawio'
    run(skills/'uml-drawio/scripts/sequence_builder.py',skills/'uml-drawio/assets/example-borrow.seq','-o',seq)
    run(renderer,seq,'--drawio-root',a.drawio_root,'--output-dir',a.output_dir/'sequence')
    run(skills/'uml-drawio/scripts/check_overlap.py',seq,a.output_dir/'sequence')
    (a.output_dir/'CHECKS.json').write_text(json.dumps({'general_pages_rendered':4,'sequence_pages_rendered':1,'sequence_overlap_check':'passed','scope':'Automated checks; visual and source-semantic review remain separate.'},indent=2)+'\n')
if __name__=='__main__':main()
