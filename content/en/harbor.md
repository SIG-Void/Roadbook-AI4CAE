A plate crushes two square aluminum tubes in separate simulations at 60 km/h. Their walls are 2.0 and 2.5 mm thick. Use each cumulative impulse record to find the peak force and its time in the first 6 ms.

<h2 id="run-locally">Calculate peak force from impulse records</h2>

[Download the tube crushing task (ZIP)](../../assets/harbor/crash-peak.zip). It contains the English task description, input data, reference solution and verifier. Extract the archive and run these commands in `crash-peak`. Both scripts use the Python 3 standard library.

~~~sh
python3 solution/peak.py > peaks.json
python3 tests/verify.py peaks.json
~~~

`peak.py` reads two CSV files in `environment/input/`. It calculates the average compressive force from the change in impulse and elapsed time between adjacent samples. The largest interval average gives the peak force. The interval’s end time gives the peak time. The first command saves both results to `peaks.json`.

The second command checks `peak_kN` and `end_ms` for each tube. The terminal shows `"score": 1` when all four checks pass.

<h2 id="score-in-harbor">Test the grader with a reference answer and an empty submission</h2>

To test the verifier in containers, install Harbor 0.25.0 and start Docker. Run these commands one level above `crash-peak`.

~~~sh
harbor run -p ./crash-peak -a oracle
harbor run -p ./crash-peak -a nop
~~~

The `oracle` trial runs the reference solution and scores 1. The `nop` trial submits no result and scores 0. Each trial’s log directory contains the scoring details in `verifier/checks.json`. The absolute tolerances are 0.01 kN for force and 0.0001 ms for time. [Force traces and calculation](crush.md)

<h2 id="task-files">Download the task, inputs and grading scripts</h2>
