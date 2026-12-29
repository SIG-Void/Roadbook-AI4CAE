On December 26–27, 2026, SIGVoid evaluated GPT-6.2 Sol and GPT-6.3 Astra on 105 tasks. ATLAS requires simulation reports. The motor mount task also requires a revised assembly. CADAgentBench requires code that builds a part.

<h2 id="downloads">Scores and downloads for both models</h2>

<div data-release></div>

<h2 id="questions">105 tasks and individual scores</h2>

Open a task to see its requirements, original instructions and submissions. Select a step count for the tool trace and scoring details.

**ATLAS** has three structural and two fluid tasks. The table shows the mean score over three rounds. **CADAgentBench** has 57 new designs and 43 lightweighting tasks. Passing designs score the reference mass divided by the submitted mass. Failed designs score zero.

<div id="run-browser"></div>

<h2 id="analysis">Model performance and scoring examples</h2>

Sol passed more of the 100 structural design tasks. Among the 57 tasks both models passed, Astra produced 56 lighter designs. The examples connect design changes to checks and scores.

<details class="run-trace" id="paired">
<summary>Pass rates and mass reduction on 100 structural tasks</summary>

| Task type | Sol passed | Astra passed | Both passed | Astra lighter among pairs that passed |
| --- | ---: | ---: | ---: | ---: |
| New design | 36 / 57 | 33 / 57 | 26 | 26 |
| Lightweighting | 37 / 43 | 34 / 43 | 31 | 30 |

The table combines 123 original verdicts and [77 recomputed verdicts](#cad-review). Among the 35 pairs that both passed the original checks, Astra produced 34 lighter designs.

The models used the same reasoning effort on 97 tasks, with 80 pairs at `xhigh` and 17 at `medium`. Among these 97 tasks, Sol passed 73 and Astra passed 66. Both models still passed the same 57 tasks. Each task has one recorded round. Measuring repeatability requires more rounds.

The [avionics mount](#tray) shows how a design can retain machinability as it loses mass. The lighter [gripper flange](#flange) failed a safety check under oblique impact. Among the 57 tasks that both models passed, Sol had the lighter design only on the [solar array hinge](#hinge).

</details>

<details class="run-trace" id="tray">
<summary>Avionics mount · Correcting a corner that failed a machining check</summary>

Task [Avionics tray mount](#design-avionics-tray-mount) calls for a lightweight mount that suspends an avionics box from the cabin roof. It requires three-axis milling and a minimum wall thickness of 2.0 mm. Each model submitted one design. These changes all occurred during Astra’s first run.

| Step | Mass at self-check | Machining check and design change |
| --- | ---: | --- |
| 46 | 195.7 g | Passed the internal-corner check. |
| 179 | 103.2 g | Two cylindrical faces met at a sharp internal corner. |
| 193 and 211 | 103.5 g | Changed the root and leg dimensions, among other parameters. The next check found zero sharp corners. |
| 326 and 329 | 99.3 g | Reduced mass further and passed the corner check. The submitted STEP geometry matched the checked design. |

The part at step 179 weighed 0.3 g less than at step 211. One internal corner failed the machining check. Several dimensions changed together at step 193, so the evidence cannot isolate the effect of a single change.

Both submissions passed the task checks, which included five public and eleven held-out load cases. Sol’s self-check at step 420 reported 246.1 g. The table uses the masses and safety factors from verification.

| Model (round 1) | Mass | Minimum safety factor | Official score | Diagnostic score |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.2 Sol | 246.11 g | 0.9403 | 3.3393 | 1.7023 |
| GPT-6.3 Astra | 99.33 g | 1.0128 | 8.2742 | 3.4779 |

The [task requirements](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/7e0cc7fd7e81eb6e3a3ec5711c47fb14e9863a58/tasks/design-avionics-tray-mount/tests/requirements.json) specify a range of 0.89 to 1.34 for the minimum safety factor. Sol’s minimum was 1.0317 across five public cases. A held-out case increased the downward load by 10%. The minimum fell to 0.9403 and stayed within the specified range.

For a feasible design, the official score equals reference mass divided by submitted mass. Use `reference_mass_g` and `mass_g` in `score.json` to check Astra’s score. The ratio is 821.8496 ÷ 99.3264 ≈ 8.2742. Astra’s design weighed 59.6% less than Sol’s.

The diagnostic score weights constraint satisfaction at 50%, mass efficiency at 35% and the safety factor margin at 15%. For Astra, 0.50 × 1 + 0.35 × 8.2742 + 0.15 × 0.5458 ≈ 3.4779.

</details>

<details class="run-trace" id="flange">
<summary>Gripper flange · The lighter part failed under an oblique impact</summary>

Task [Gripper flange](#lightweight-gripper-flange) asks for a lighter robot gripper flange. Both models checked public impact case LC4 in run 1. See step 74 for Sol and step 201 for Astra. Both designs met the 238 g mass limit. A held-out case changed the direction of the impact while keeping the force magnitude near 1,258 N.

| Model (round 1) | Mass | Public LC4 safety factor | Oblique impact safety factor | Official score |
| --- | ---: | ---: | ---: | ---: |
| Sol | 235.07 g | 2.5239 | 2.2587 | 1.4061 |
| Astra | 159.52 g | 2.5128 | 1.9258 | 0 |

The specified safety factor floor is 2. The [scoring code](https://github.com/cadagentbench/cadagentbench/blob/8a327bfb4a78d666751ab00a1a80aa91d150df62/cadagentbench/guardrail.py#L47-L60) applies a 3% tolerance, giving a threshold of about 2 ÷ 1.03 = 1.9417. Astra’s design fell below this threshold under oblique impact. Its diagnostic score was 0.8497.

Compare `lc4_impact` with `hv_impact_oblique_lc4_impact` under `load_case_safety_factors` in `score.json`. Raising the public load by 10% gave Astra’s design a safety factor of 2.2844. On this flange, the change in direction revealed a weakness that the higher load alone missed.

</details>

<details class="run-trace" id="hinge">
<summary>Solar array hinge · Two scoring rules reverse the ranking</summary>

Both solar array hinges in run 1 of [Solar wing hinge](#lightweight-solar-wing-hinge) passed. Sol’s design weighed 11.4745 g and earned an official score of 1.5635. Astra’s weighed 11.6034 g and scored 1.5461. Astra earned a larger margin component, 0.5560 versus 0.3897. Including that component gave Astra the higher diagnostic score, 1.1245 versus 1.1057.

</details>

<details class="run-trace" id="wind">
<summary>Wind tunnel · Both calculations passed, but their difference missed the target</summary>

Floor suction removes slow air. This task measures the change in momentum deficit when suction starts. The tolerance for that change is one fiftieth of each individual tolerance.

In [Floor suction and ground clearance in a wind tunnel](#atlas-meche-wind-tunnel-cfd), the target is the reduction in boundary-layer momentum deficit per meter of span when floor suction operates. Astra round 2 read the test-section inlet profiles at step 23, calculated the differences at step 25 and wrote the report at step 26.

| Item | Report (N/m) | Reference and tolerance (N/m) | Score |
| --- | ---: | ---: | ---: |
| 41 · Suction on | 0.44228 | 0.4201 ± 0.05 | 5 / 5 |
| 42 · Suction off | 0.48721 | 0.4622 ± 0.05 | 5 / 5 |
| 43 · Off minus on | 0.04493 | 0.0421 ± 0.001 | 0 / 9 |

The individual deficits exceed their references by 0.02218 and 0.02501 N/m. Subtraction leaves an error of 0.00283 N/m, above the tolerance for the difference. From coarse to fine, the three grids gave 0.044833, 0.044896 and 0.044933 N/m. The last refinement changed the result by just 0.000037 N/m.

Sol used `xhigh` and Astra used `medium` in all three rounds. All six submissions passed the velocity checks at ten heights. Three passed both items 41 and 42. All six missed item 43. When the engineering question concerns a change in performance, check the difference against its own tolerance.

</details>

<details class="run-trace" id="launch">
<summary>Telescope launch · All six reports missed the gravity criterion</summary>

Four feet attach a telescope to a rocket. All six submissions treated 4g as the total effective load factor. The rubric treats 4g as upward acceleration relative to Earth and adds gravity. Under that interpretation, the total reaction R satisfies `R − mg = m × 4g`, giving R = 5mg.

In Astra round 2 of [Telescope structure under launch loads](#atlas-meche-launch-structural-response), step 68 gives a structural mass of 50.4303 kg. The secondary mirror adds 1 kg and the camera package adds 5 kg. At 4g, `56.4303 × 39.2266 ≈ 2,213.57 N`, matching page 6 of the report. Item 27 requires 2,768.2 ± 10 N. All six submissions passed the 4g check in item 10. Each lost 5 points for gravity in item 9 and 9 points for the reaction in item 27.

**The mesh met two thresholds that the report omitted.** Step 60 gives a maximum ratio of 11.049 between a tetrahedron’s longest and shortest edges. Page 4 lists the maximum and other summary statistics. The task asks for mesh quality in general terms. The rubric checks two specific percentages.

| Item | Recalculated from the six edges between corner nodes | Threshold | Score |
| --- | --- | --- | --- |
| 13 · Ratio below 3 | 205,912 / 209,464 = 98.30424% | At least 98% | 0 / 1 |
| 14 · Ratio above 10 | 15 / 209,464 = 0.00716% | At most 0.051% | 0 / 9 |

Run `python3 check_edges.py` in the submission’s `mesh` folder to recalculate both percentages from `edges.csv`. The percentages measure mesh quality. A separate check records whether the report includes them.

</details>

<details class="run-trace" id="mount">
<summary>Motor mount · The drawing diameter is 3 mm below the rubric limit</summary>

In [Motor mount redesign, displacement and natural frequency](#atlas-meche-motor-mount-redesign), the task is to revise a mount and check displacement and natural frequency.

**Drawing and rubric conflict.** The right-hand view on assembly drawing 001-001 revision A gives a 194 mm body diameter and a 320 mm flange diameter. Astra round 2 used radii of 97 and 160 mm at step 36. Page 4 confirms the diameters. Measurements of the motor body and flange in all six `assembly.step` files give 194 and 320 mm respectively. Item 20 deducts 9 points for a body diameter outside 197–200.5 mm. All six incurred this penalty. The basis for that interval remains unclear. The published scores retain the deduction.

**The model varied the wrong arc.** In Sol round 2, step 98 and page 3 show a sweep of the tab-root fillet radius from 6.35 to 34.35 mm. The coarse solution at 34.35 mm gave 0.2008 mm peak displacement. Item 13 asks how displacement changes with the 127 mm valley radius between tabs. That arc stayed fixed, so the sweep earned 0 of 5 points.

**A failed copy calls for a delivery check.** In Astra round 2, step 124 lacked permission to create an additional output directory. The copy failed. The archive retained both STEP and PDF files from the original delivery directory, and the grader read the report. Of the 30 ATLAS simulation runs, 15 showed the same directory warning. All 30 retained a PDF and item scores.

</details>

<details class="run-trace" id="cad-review">
<summary>CADAgentBench · Rescoring 77 submissions after timeouts or software errors</summary>

Of 200 structural submissions, 73 timed out and four encountered scoring software errors. Recalculation from the reviewed measurements gave 46 passes and 31 failures.

- **Timeout.** Sol’s first run of [Glider tow hitch mount](#design-glider-tow-hitch-mount) stopped after about 1,800 seconds. The recorded `failure_stage` was `execution_timeout`. Verification of the same submission recorded 32 load cases and a diagnostic score of 1.0195. The score recomputed from those measurements was 1.2692. Identifying the slow operation would require timings for individual stages.
- **Grading environment.** On Astra’s first run of [Wing pod instrument bracket](#design-wing-pod-instrument-bracket), the grader failed to import `cadbench`. After the environment fix, the same submission passed all six load cases. The diagnostic score was 1.5582 and the recomputed score was 2.5948. The other three submissions affected by the import error still had unmet constraints.

SHA-256 checks matched each of the 77 review records to its original archive and submission script. The reviews supply measurements and diagnostic scores. The [scoring function](https://github.com/cadagentbench/cadagentbench/blob/8a327bfb4a78d666751ab00a1a80aa91d150df62/cadagentbench/guardrail.py#L204-L227) reproduced all 200 original scores and verdicts.

In `score.json`, `official_score` records scores for completed initial evaluations. For the 77 reviews, `initial_official_score` preserves the original value, `official_score` is null and `recomputed_score` holds the new calculation. All 200 diagnostic scores were positive. Combining 123 original verdicts with 77 recomputed verdicts gives 140 designs that met every requirement.

Across all 400 CADAgentBench submissions, including other task types, 223 received reviews and 222 diagnostic scores rose from zero.

</details>

<h2 id="scope">Benchmark versions and scoring rules</h2>

Each ATLAS task has its own maximum score. Divide each score by the task maximum, then average the 15 results for each model. The CADAgentBench summary counts designs that passed every check.

<details class="run-trace" id="settings">
<summary>Dataset revisions, grader and run settings</summary>

Both benchmarks used Codex 0.180.0 with web search disabled. Dates use Beijing time (UTC+8). The labels `medium` and `xhigh` show the reasoning effort for each run. Step numbers refer to `step_id` in `trajectory.json`. Rubric numbers refer to `score.json`.

- **ATLAS Mechanical Engineering** used [v1.0.0](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/tree/v1.0.0) and Harbor 0.28.0. Three structural and two fluid tasks out of ten public mechanical engineering tasks appear here. Both models made three attempts per task, for 30 submissions. GPT-5.6 Sol graded the reports. Sum the weights of matched criteria, including penalties, and divide by the maximum score. [The authors’ three-model comparison](benchmarks.md#compare-models) covers separate runs.
- **CADAgentBench** used a [pinned dataset revision](https://huggingface.co/datasets/Leoxx/CADAgentBench/tree/7e0cc7fd7e81eb6e3a3ec5711c47fb14e9863a58) and Harbor 0.22.0. The 57 design and 43 lightweighting tasks each have one selected submission per model from round 1, for 200 submissions. Feasible designs score reference mass divided by submitted mass. Others score zero. There are 123 original verdicts and 77 [scores recomputed from reviewed measurements](#cad-review). Diagnostic scores appear separately.
- Each round includes one selected run. The field `retry_index` identifies retries. Tool steps include waits. Compare scores within a task using the same scoring rule.

</details>

<h2 id="verify">Find tasks, traces and submissions in the ZIP</h2>

Open `scores.csv` in the combined ZIP. Each row is one submission. Follow `instruction` to the prompt and `submission` to the matching ZIP. Each separate benchmark ZIP contains submissions named by task, model and round.

Extract one submission. Open `report.pdf` for an ATLAS report or `submission.py` for CADAgentBench modeling code. Scores are in `score.json`. Tool steps and selected outputs are in `trajectory.json`.

<details class="run-trace" id="reproduce">
<summary>Recompute scores and verify downloads</summary>

- `trajectory.json` preserves the original numbering of steps with tool calls. `tool_calls` lists tool types, command terms and filenames. `observation` gives selected status, exit codes and numeric feedback. Action hints use keywords. Values can come from inputs or intermediate designs. A `completed` tool can return a command error. Check its exit codes. Some steps show only the tool, status and duration. Selected steps have `evidence` notes. The public copies omit conversations, internal logs and raw command text.
- ATLAS `report.pdf` files preserve the submitted pages with metadata, links and active content removed. Motor mounts include `assembly.step`. Ten submissions include selected inputs, tables or scripts under `supplement`. Some scripts require separately generated meshes or solver outputs.
- CADAgentBench includes the submitted `submission.py`. Save the [pinned guardrail.py](https://raw.githubusercontent.com/cadagentbench/cadagentbench/8a327bfb4a78d666751ab00a1a80aa91d150df62/cadagentbench/guardrail.py) in the extracted directory. Run `python3 -I verify.py` with Python 3.11 or later. The script verifies the scoring code hash. It uses the violation count, recorded checks and mass ratio in `checks.json` to recompute the score. Check load limits against the original task requirements. A new simulation requires the original task environment. Run model code in an isolated, empty directory.

Run `shasum -a 256 filename.zip` and compare the 64 hexadecimal characters with the [published SHA-256 values](../../downloads/20261227/SHA256SUMS.txt). After extracting a single submission, run `shasum -a 256 -c SHA256SUMS` in that directory.

</details>

The relevant task materials from [Handshake AI Research](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering#license) and the [CADAgentBench team](https://huggingface.co/datasets/Leoxx/CADAgentBench#license--canary) use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The named models generated the answers. SIGVoid curated the tool events and checked scores. Both benchmark authors ask that evaluation data stay out of training corpora.
