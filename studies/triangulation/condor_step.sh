#!/bin/bash
# one step of run_pipeline.py on a batch node
cd /afs/cern.ch/work/c/cquarant/MTDTB/Simona_TB_CERN_Sep25/studies/triangulation
exec python3 -u run_pipeline.py "$@"
