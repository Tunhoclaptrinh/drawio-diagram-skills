"""Workshop orchestration only: each package builds and tests itself."""
from pathlib import Path
import argparse,json,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
NAMES=['bpmn-drawio','usecase-drawio','state-drawio','cfg-drawio','architecture-drawio','sequence-drawio']
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output-dir',type=Path,required=True);p.add_argument('--drawio-root',type=Path);a=p.parse_args()
    for name in NAMES:
        command=[sys.executable,'-B',str(ROOT/'skills'/name/'scripts/package_skill.py'),'--output-dir',str(a.output_dir.resolve())]
        if a.drawio_root:command+=['--drawio-root',str(a.drawio_root.resolve())]
        subprocess.run(command,check=True)
    reports=[json.loads((a.output_dir/(n+'-package-checks.json')).read_text()) for n in NAMES]
    (a.output_dir/'PACKAGES.json').write_text(json.dumps(reports,indent=2)+'\n')
if __name__=='__main__':main()
