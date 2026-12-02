#!/usr/bin/env python3
"""HTCondor DAG of run_pipeline.py for several cfgs: presel (one job per REF bar) and mcpreco in parallel, then
calib_dutref -> calib_mcp -> triangulation. The triangulation waits for the calib_mcp of the 'mcpCalib' label.

    python3 submit_groups.py cfg/G7*.cfg            (--dry-run writes the DAG without submitting it)
"""
import argparse
import subprocess
from pathlib import Path

import preliminary_selection as ps

HERE = Path(__file__).resolve().parent
WORK = Path('/afs/cern.ch/work/c/cquarant/condor_triangulation')
SUB = f'''executable = {HERE}/condor_step.sh
arguments = $(args)
output = {WORK}/log/$(name).out
error = {WORK}/log/$(name).err
log = {WORK}/log/dag_jobs.log
request_cpus = $(cpus)
request_memory = $(mem)
MY.SendCredential = True
MY.WantOS = "el9"
transfer_output_files = ""
+JobFlavour = "workday"
queue
'''


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('cfgs', nargs='+')
    p.add_argument('--dry-run', action='store_true')
    a = p.parse_args()
    (WORK / 'log').mkdir(parents=True, exist_ok=True)
    (WORK / 'step.sub').write_text(SUB)
    lines, labels, cal = [], set(), {}

    def job(name, args, cpus, mem):
        lines.extend([f'JOB {name} {WORK}/step.sub', f'VARS {name} name="{name}" args="{args}" cpus="{cpus}" mem="{mem}"',
                      f'RETRY {name} 1'])
        return name

    for f in a.cfgs:
        f = Path(f).resolve()
        c = ps.read_cfg(f)
        runs = ps.parse_runs(c['runs'])
        label = ps.run_label(runs, c)
        nid = label.replace('.', 'p')                 # no dots in the DAG node names
        labels.add(label)
        cal[label] = c.get('mcpCalib', [label])[0]
        big = len(runs) > 10                          # selection memory grows with the number of events
        first = [job(f'{nid}_presel{r:02d}', f'--cfg {f} --steps presel --refs {r}', 6 if big else 2, '18GB' if big else '6GB')
                 for r in ps.REF_BARS]
        first.append(job(f'{nid}_mcpreco', f'--cfg {f} --steps mcpreco', 2, '6GB'))
        d = job(f'{nid}_calib_dutref', f'--cfg {f} --steps calib_dutref', 1, '3GB')
        m = job(f'{nid}_calib_mcp', f'--cfg {f} --steps calib_mcp', 1, '3GB')
        t = job(f'{nid}_triangulation', f'--cfg {f} --steps triangulation', 1, '3GB')
        lines += [f'PARENT {" ".join(first)} CHILD {d}', f'PARENT {d} CHILD {m}', f'PARENT {m} CHILD {t}']
    for label, src in cal.items():
        if src != label and src in labels:
            lines.append(f'PARENT {src.replace(".", "p")}_calib_mcp CHILD {label.replace(".", "p")}_triangulation')
    dag = WORK / 'groups.dag'
    dag.write_text('\n'.join(lines) + '\n')
    print(f'{dag}: {sum(l.startswith("JOB") for l in lines)} jobs')
    if not a.dry_run:
        subprocess.run(['condor_submit_dag', '-f', str(dag)], check=True, cwd=WORK)


if __name__ == '__main__':
    main()
