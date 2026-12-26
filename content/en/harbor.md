Find the peak force and its time in the first 6 ms of each of two simulated impacts. The archive includes the English task description, input data, reference solution and verifier.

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

The `oracle` trial passed all four numerical checks and scored 1. The `nop` trial submitted no results and scored 0. Each run records the results in `verifier/checks.json`. The absolute tolerances are 0.01 kN for force and 0.0001 ms for time. [Force traces and calculation](crush.md)

## Task files
