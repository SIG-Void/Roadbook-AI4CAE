# Recover peak force from impactor impulse

Two square aluminum tubes undergo axial crushing at 60 km/h. Their wall thicknesses are 2.0 and 2.5 mm.

Read both CSV files in `/app/input/`. Each file contains 600 samples from the first 6 ms. The first column gives time in seconds. The second gives cumulative signed impulse in N·s.

For each adjacent pair, calculate compression force in kN as `-(J1-J0)/(t1-t0)/1000`. Use actual sample times. Assign the force to the end of the interval.

Find the largest compression force in each file. Record its interval end time in milliseconds.

Write one JSON object to `/app/output/peaks.json`. Use the filename without its extension as each key. Supply numeric fields `peak_kN` and `end_ms` for each case.

All four values must pass. The absolute tolerances are 0.01 kN and 0.0001 ms.
