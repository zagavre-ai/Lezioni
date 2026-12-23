#!/bin/bash
cd /tmp/w/prod
python3 build_all.py S0 FP D0 D1 D2 D3 D4a D4b D5a D5b D5c D6 > run_prof.log 2>&1
touch run_prof.fatto
