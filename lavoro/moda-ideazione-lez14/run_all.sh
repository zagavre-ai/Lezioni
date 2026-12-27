#!/bin/bash
cd /tmp/w/prod
python3 build_all.py D4b D5a D5b D5c D6 > run_prof2.log 2>&1
touch run_prof.fatto
