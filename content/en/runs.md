On December 26–27, 2026, SIGVoid tested GPT-6.2 Sol and GPT-6.3 Astra on 105 tasks. Explore 230 submissions, tool traces and scores by task and round.

<h2 id="downloads">Downloads by task</h2>

<div id="run-browser"></div>

<h2 id="scope">Which scores can be compared?</h2>

Both benchmarks used Codex 0.180.0 with web search disabled. Dates use Beijing time (UTC+8). The labels `medium` and `xhigh` show the reasoning effort for each run. Step numbers refer to `step_id` in `trajectory.json`. Rubric numbers refer to `score.json`. Task links in the cases return to both models’ submissions.

- **ATLAS Mechanical Engineering** used [v1.0.0](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/tree/v1.0.0) and Harbor 0.28.0. Three structural and two fluid tasks out of ten public mechanical engineering tasks appear here. Both models made three attempts per task, for 30 submissions. GPT-5.6 Sol graded the reports. Sum the weights of matched criteria, including penalties, and divide by the maximum score. [The authors’ three-model comparison](benchmarks.md#compare-models) covers separate runs.
- **CADAgentBench** used a [pinned dataset revision](https://huggingface.co/datasets/Leoxx/CADAgentBench/tree/7e0cc7fd7e81eb6e3a3ec5711c47fb14e9863a58) and Harbor 0.22.0. The 57 design and 43 lightweighting tasks each have one selected submission per model from round 1, for 200 submissions. Feasible designs score reference mass divided by submitted mass. Others score zero. There are 123 original verdicts and 77 [scores recomputed from reviewed measurements](#cad-review). Diagnostic scores appear separately.
- **105 tasks and 230 submissions** cover the two sets. Each round includes one selected run. The field `retry_index` identifies retries. Tool steps include waits. Compare scores within a task using the same scoring rule.

<h2 id="paired">Which model passed more tasks? Whose designs were lighter when both passed?</h2>

Each model attempted 100 structural tasks in CADAgentBench. GPT-6.2 Sol passed 73 and GPT-6.3 Astra passed 67. Both passed 57 tasks. Astra produced the lighter design in 56 of those pairs. Sol produced the lighter [solar array hinge](#hinge).

| Task type | Sol passed | Astra passed | Both passed | Astra lighter among pairs that passed |
| --- | ---: | ---: | ---: | ---: |
| New design | 36 / 57 | 33 / 57 | 26 | 26 |
| Lightweighting | 37 / 43 | 34 / 43 | 31 | 30 |

The table combines 123 original verdicts and [77 recomputed verdicts](#cad-review). Among the 35 pairs that both passed the original checks, Astra produced 34 lighter designs.

The models used the same reasoning effort on 97 tasks, with 80 pairs at `xhigh` and 17 at `medium`. Among these 97 tasks, Sol passed 73 and Astra passed 66. Both models still passed the same 57 tasks. Each task has one recorded round. Measuring repeatability requires more rounds.

The [avionics mount](#tray) shows how a design can retain machinability as it loses mass. The lighter [gripper flange](#flange) failed a safety check under oblique impact.

<h2 id="launch">Does a 4g launch produce a support load of 4g or 5g?</h2>

Four feet attach a telescope to a rocket. All six submissions treated 4g as the total effective load factor. The rubric treats 4g as upward acceleration relative to Earth and adds gravity. Under that interpretation, the total reaction R satisfies `R − mg = m × 4g`, giving R = 5mg.

In Astra round 2 of [atlas-meche-launch-structural-response](#atlas-meche-launch-structural-response), step 68 gives a structural mass of 50.4303 kg. The secondary mirror adds 1 kg and the camera package adds 5 kg. At 4g, `56.4303 × 39.2266 ≈ 2,213.57 N`, matching page 6 of the report. Item 27 requires 2,768.2 ± 10 N. All six submissions passed the 4g check in item 10. Each lost 5 points for gravity in item 9 and 9 points for the reaction in item 27.

**The mesh met two thresholds that the report omitted.** Step 60 gives a maximum ratio of 11.049 between a tetrahedron’s longest and shortest edges. Page 4 lists the maximum and other summary statistics. The task asks for mesh quality in general terms. The rubric checks two specific percentages.

| Item | Recalculated from the six edges between corner nodes | Threshold | Score |
| --- | --- | --- | --- |
| 13 · Ratio below 3 | 205,912 / 209,464 = 98.30424% | At least 98% | 0 / 1 |
| 14 · Ratio above 10 | 15 / 209,464 = 0.00716% | At most 0.051% | 0 / 9 |

Run `python3 check_edges.py` in the submission’s `mesh` folder to recalculate both percentages from `edges.csv`. The percentages measure mesh quality. A separate check records whether the report includes them.

<h2 id="wind">Why did both suction cases pass while their difference failed?</h2>

In [atlas-meche-wind-tunnel-cfd](#atlas-meche-wind-tunnel-cfd), the target is the reduction in boundary-layer momentum deficit per meter of span when floor suction operates. Astra round 2 read the test-section inlet profiles at step 23, calculated the differences at step 25 and wrote the report at step 26.

| Item | Report (N/m) | Reference and tolerance (N/m) | Score |
| --- | ---: | ---: | ---: |
| 41 · Suction on | 0.44228 | 0.4201 ± 0.05 | 5 / 5 |
| 42 · Suction off | 0.48721 | 0.4622 ± 0.05 | 5 / 5 |
| 43 · Off minus on | 0.04493 | 0.0421 ± 0.001 | 0 / 9 |

The individual deficits exceed their references by 0.02218 and 0.02501 N/m. Subtraction leaves an error of 0.00283 N/m, above the tolerance for the difference. From coarse to fine, the three grids gave 0.044833, 0.044896 and 0.044933 N/m. The last refinement changed the result by just 0.000037 N/m.

Sol used `xhigh` and Astra used `medium` in all three rounds. All six submissions passed the velocity checks at ten heights. Three passed both items 41 and 42. All six missed item 43. When the engineering question concerns a change in performance, check the difference against its own tolerance.

<h2 id="mount">Why did the drawing diameter cost nine points?</h2>

In [atlas-meche-motor-mount-redesign](#atlas-meche-motor-mount-redesign), the task is to revise a mount and check displacement and natural frequency. The drawing, the geometry sweep and a failed file copy each explain a different part of the record.

**Drawing and rubric conflict.** The right-hand view on assembly drawing 001-001 revision A gives a 194 mm body diameter and a 320 mm flange diameter. Astra round 2 used radii of 97 and 160 mm at step 36. Page 4 confirms the diameters. Measurements of the motor body and flange in all six `assembly.step` files give 194 and 320 mm respectively. Item 20 deducts 9 points for a body diameter outside 197–200.5 mm. All six incurred this penalty. The basis for that interval remains unclear. The published scores retain the deduction.

**The model varied the wrong arc.** In Sol round 2, step 98 and page 3 show a sweep of the tab-root fillet radius from 6.35 to 34.35 mm. The coarse solution at 34.35 mm gave 0.2008 mm peak displacement. Item 13 asks how displacement changes with the 127 mm valley radius between tabs. That arc stayed fixed, so the sweep earned 0 of 5 points.

**A failed copy calls for a delivery check.** In Astra round 2, step 124 lacked permission to create an additional output directory. The copy failed. The archive retained both STEP and PDF files from the original delivery directory, and the grader read the report. Of the 30 ATLAS simulation runs, 15 showed the same directory warning. All 30 retained a PDF and item scores.

<h2 id="tray">Why keep an avionics mount that gained 0.3 g?</h2>

Task [design-avionics-tray-mount](#design-avionics-tray-mount) calls for a lightweight mount that suspends an avionics box from the cabin roof. It requires three-axis milling and a minimum wall thickness of 2.0 mm. Each model submitted one design. These changes all occurred during Astra’s first run.

| Step | Mass at self-check | Machining check and design change |
| --- | ---: | --- |
| 46 | 195.7 g | Passed the internal-corner check. |
| 179 | 103.2 g | Two cylindrical faces met at a sharp internal corner. |
| 193 and 211 | 103.5 g | Changed the root and leg dimensions, among other parameters. The next check found zero sharp corners. |
| 326 and 329 | 99.3 g | Reduced mass further and passed the corner check. The submitted STEP geometry matched the checked design. |

The lighter candidate at step 179 failed the machining check. Several dimensions changed together at step 193, so the evidence cannot isolate the effect of a single change.

Both submissions passed the task checks, which included five public and eleven held-out load cases. Sol’s self-check at step 420 reported 246.1 g. The table uses the masses and safety factors from verification.

| Run 1 | Mass | Minimum safety factor | Official score | Diagnostic score |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.2 Sol | 246.11 g | 0.9403 | 3.3393 | 1.7023 |
| GPT-6.3 Astra | 99.33 g | 1.0128 | 8.2742 | 3.4779 |

For a feasible design, the official score equals reference mass divided by submitted mass. Use `reference_mass_g` and `mass_g` in `score.json` to check Astra’s score. The ratio is 821.8496 ÷ 99.3264 ≈ 8.2742. Astra’s design weighed 59.6% less than Sol’s.

The diagnostic score weights constraint satisfaction at 50%, mass efficiency at 35% and the safety factor margin at 15%. For Astra, 0.50 × 1 + 0.35 × 8.2742 + 0.15 × 0.5458 ≈ 3.4779.

<h3 id="hinge">Which hinge ranks higher under each scoring rule?</h3>

Both solar array hinges in run 1 of [lightweight-solar-wing-hinge](#lightweight-solar-wing-hinge) passed. Sol’s design weighed 11.4745 g and earned an official score of 1.5635. Astra’s weighed 11.6034 g and scored 1.5461. Astra earned a larger margin component, 0.5560 versus 0.3897. Including that component gave Astra the higher diagnostic score, 1.1245 versus 1.1057.

<h2 id="flange">What happens when the impact changes direction?</h2>

Task [lightweight-gripper-flange](#lightweight-gripper-flange) asks for a lighter robot gripper flange. Both models checked public impact case LC4 in run 1. See step 74 for Sol and step 201 for Astra. Both designs met the 238 g mass limit. A held-out case changed the direction of the impact while keeping the force magnitude near 1,258 N.

| Run 1 | Mass | Public LC4 safety factor | Oblique impact safety factor | Official score |
| --- | ---: | ---: | ---: | ---: |
| Sol | 235.07 g | 2.5239 | 2.2587 | 1.4061 |
| Astra | 159.52 g | 2.5128 | 1.9258 | 0 |

The specified safety factor floor is 2. The [scoring code](https://github.com/cadagentbench/cadagentbench/blob/8a327bfb4a78d666751ab00a1a80aa91d150df62/cadagentbench/guardrail.py#L47-L60) applies a 3% tolerance, giving a threshold of about 2 ÷ 1.03 = 1.9417. Astra’s design fell below this threshold under oblique impact. Its diagnostic score was 0.8497.

Compare `lc4_impact` with `hv_impact_oblique_lc4_impact` under `load_case_safety_factors` in `score.json`. Raising the public load by 10% gave Astra’s design a safety factor of 2.2844. On this flange, the change in direction revealed a weakness that the higher load alone missed.

<h2 id="cad-review">How far did verification get before a zero score?</h2>

The full CADAgentBench batch contained 400 submissions. Of the 223 reviewed, 222 received positive diagnostic scores after initial zeros. The 200 structural designs and lightweight revisions published here include 73 timeouts and four errors in the grading environment.

- **Timeout.** Sol’s first run of [design-glider-tow-hitch-mount](#design-glider-tow-hitch-mount) stopped after about 1,800 seconds. The recorded `failure_stage` was `execution_timeout`. Verification of the same submission recorded 32 load cases and a diagnostic score of 1.0195. The score recomputed from those measurements was 1.2692. Identifying the slow operation would require timings for individual stages.
- **Grading environment.** On Astra’s first run of [design-wing-pod-instrument-bracket](#design-wing-pod-instrument-bracket), the grader failed to import `cadbench`. After the environment fix, the same submission passed all six load cases. The diagnostic score was 1.5582 and the recomputed score was 2.5948. The other three submissions affected by the import error still had unmet constraints.

SHA-256 checks matched each of the 77 review records to its original archive and submission script. The reviews supply measurements and diagnostic scores. The [scoring function](https://github.com/cadagentbench/cadagentbench/blob/8a327bfb4a78d666751ab00a1a80aa91d150df62/cadagentbench/guardrail.py#L204-L227) reproduced all 200 original scores and verdicts. Applied to the review records, it classified 46 designs as feasible and 31 as infeasible.

In `score.json`, `official_score` records scores for completed initial evaluations. For the 77 reviews, `initial_official_score` preserves the original value, `official_score` is null and `recomputed_score` holds the new calculation. All 200 diagnostic scores were positive. Combining 123 original verdicts with 77 recomputed verdicts gives 140 designs that met every requirement.

<h2 id="verify">Files and integrity checks</h2>

Each ZIP covers one task, model and round. A batch contains the same individual ZIPs named by task, model and round.

- `trajectory.json` preserves the original numbering of steps with tool calls. `tool_calls` lists tool types, command terms and filenames. `observation` gives selected status, exit codes and numeric feedback. Action hints use keywords. Values can come from inputs or intermediate designs. A `completed` tool can return a command error. Check its exit codes. Some steps show only the tool, status and duration. Selected steps have `evidence` notes. The public copies omit conversations, internal logs and raw command text.
- ATLAS `report.pdf` files preserve the submitted pages with metadata, links and active content removed. Motor mounts include `assembly.step`. Ten submissions include selected inputs, tables or scripts under `supplement`. Some scripts require separately generated meshes or solver outputs.
- CADAgentBench includes the submitted `submission.py`. Save the [pinned guardrail.py](https://raw.githubusercontent.com/cadagentbench/cadagentbench/8a327bfb4a78d666751ab00a1a80aa91d150df62/cadagentbench/guardrail.py) in the extracted directory. Run `python3 -I verify.py` with Python 3.11 or later. The script verifies the scoring code hash and recomputes the verdict and score from measurements in `checks.json`. A fresh solution requires the task environment. Run model code in an isolated, empty directory.

Run `shasum -a 256 filename.zip` and compare the 64 hexadecimal characters with the displayed SHA-256. After extracting a single submission, run `shasum -a 256 -c SHA256SUMS` in that directory.

The relevant task materials from [Handshake AI Research](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering#license) and the [CADAgentBench team](https://huggingface.co/datasets/Leoxx/CADAgentBench#license--canary) use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The named models generated the answers. SIGVoid curated the tool events and checked scores. Both benchmark authors ask that evaluation data stay out of training corpora.
