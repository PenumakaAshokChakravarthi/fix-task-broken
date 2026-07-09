#!/bin/bash

mkdir -p /logs/verifier

set +e
pytest /tests/test_outputs.py \
    --ctrf=/logs/verifier/ctrf.json
RESULT=$?
set -e

if [ $RESULT -eq 0 ]; then
    echo "1" > /logs/verifier/reward.txt
else
    echo "0" > /logs/verifier/reward.txt
fi

exit $RESULT