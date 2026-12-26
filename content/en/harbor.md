Recover the peak force and its time from the first 6 ms of each impact record. The file browser contains the task, input data, reference solution and verifier.

## Run locally

Extract the ZIP. Run the following commands in `crash-peak`. Both commands use the Python standard library.

~~~sh
python3 solution/peak.py > peaks.json
python3 tests/verify.py peaks.json
~~~

## Score in Harbor

Install Harbor 0.25.0 and start Docker. Run the commands from the parent of `crash-peak`.

~~~sh
harbor run -p ./crash-peak -a oracle
harbor run -p ./crash-peak -a nop
~~~

In two container trials, the reference solution passed all four checks and scored 1. The empty submission scored 0. Each run records the results in `verifier/checks.json`. Absolute tolerances are 0.01 kN and 0.0001 ms. [Force traces and calculation](crush.md)

## Task files
