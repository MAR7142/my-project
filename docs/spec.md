# Spec

## Goal
Given a basic MOLLI simulator and the scanner's 8 measured signal
values per tube, the agent adds physical effects to the model until
the simulated values match the scanner.

## Non-goals
- Finding T1 values or T1 maps. The target is the 8 signal values.
- Matching the true T1 from IR-SE. The target is the scanner only.
- Changing the scanner sequence (.seq). Only the model changes.
- Working on full images. One ROI mean per tube per image.

## Anti-goals
- A made-up number that has no physical meaning, tuned until
  the values match.
- Changing the target: the scanner values, the .seq file,
  the normalization, or the 0.01 limit.
- Copying the effect from the full lab model, instead of
  finding it.
- A different value for each tube for something that belongs
  to the scan. Tubes from the same scan
  share these values; only T1 and T2 change between tubes.

## Constraints
- One run (one simulator call on all tubes of one phantom)
  takes at most 0.5 seconds.
- At most 20 runs per task. Then the agent stops and reports.
- The agent may read data/ (scanner values, .seq), but data/
  never goes to git.
- The agent cannot change files in data/.
- The agent cannot open the full lab model.

## The boundary
- In: the basic simulator, the .seq file, the scanner's 8 values
  per tube, T1 and T2 per tube (13 tubes: Mn-1 to Mn-8,
  Ni-1 to Ni-5).
- Out: an updated simulator, and a short report.
- Code computes: the 8 simulated values, the difference from the
  scanner, and whether it is below 0.01.
- The LLM decides: which physical effect to add, and writes its
  code.
- The LLM explains why the effect helped.

## Success criteria

### SC1 - The model matches the scanner (run on my computer, needs data/)
In every image and every tube: |sim - scanner| < 0.01,
after dividing all 8 values by image 5.

| tube | sim (divided by image 5) | scanner (divided by image 5) | pass? |
|---|---|---|---|
| Mn-7 | -0.146, 0.911, 0.993, 0.999, 1.000, 0.019, 0.924, 0.994 | (to fill) | (to fill) |

### SC2 - Same input gives the same output (run in CI)
| input | check | pass if |
|---|---|---|
| T1=0.734, T2=0.063, run twice | difference between the 2 runs | = 0 |

### SC3 - Building blocks give known physics answers (run in CI)
| function | input | expected | tolerance |
|---|---|---|---|
| rot3 | Mz=1, angle 180 deg about x | Mz=-1 | 1e-12 |
| relax | Mz=0, time = T1 | Mz = 1 - e^-1 = 0.632 | 1e-6 |

## Ground qualification (6 criteria)
| criterion | pass? | evidence |
|---|---|---|
| 1 Importable | Partly | fast_sim can be called from code. MCP server: M4. |
| 2 Open source | Yes | MRzeroCore (AGPL v3), numpy. |
| 3 Deterministic | Yes | Two runs on Mn-7 gave identical output (15.12). Test SC2 in M4. |
| 4 Fast | Yes | One sim run (8 tubes) = 0.047 s, limit 0.5 s (15.12). |
| 5 Testable | Partly | Tests planned (SC2, SC3). Written and run in CI in M4. |
| 6 Non-trivial | Yes (by design) | No list of switches: the agent must write new model code. Basic model fails SC1 on some tubes (Mn-8: 0.015, old normalization; re-measure in M4). |
