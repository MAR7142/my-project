# AI-usage disclosure

This file is the running record of how you used AI tools in this project: what you
delegated to them, and where your own judgement stepped in. Add **one line at the end
of every exercise session**, commit it, and keep the file to the end of the course.

Each line says three things:

1. the week;
2. what you used an AI tool for (which tool and model, and what it did);
3. how you checked the result, and what you kept, changed or rejected.

If you used no AI tool in a session, say so in the line.

The format, with an example (copy the shape, not the words):

```text
- WNN · <tool and model> · Used for: <what it did> · Checked by: <how you checked it; what you changed or rejected>
- W02 · none · Used for: nothing; I made the changes myself · Checked by: reading the files on GitHub after the merge
```

## My log
- W01 · Claude (Opus 5.5) · Used for: helped me phrase and structure my project proposal · Checked by: I read every section, made sure I can explain it myself, and changed what didn't match my project
- W02 · Claude (Opus 5.5) · Used for: guided me through the tutorial steps (fork, clone, branches) and explained them; I ran every command myself · Checked by: comparing each step to the slides and checking the result on GitHub
- W03 · GitHub Copilot CLI + Claude (Opus 5.5) · Used for: Copilot wrote a skill (SKILL.md) and made an agent commit with Assisted-by on a branch; Claude explained the harness, skills and hooks · Checked by: git diff before the commit; opened a PR develop→main and checked that CI passed
- W04 · GitHub Copilot CLI + Claude (Opus 5.5) · Used for: ran the agent inside the sandbox wall and tested it with a canary file outside the project and a control file inside · Checked by: the canary was blocked and the control was reachable, checked after every change
- W05 · GitHub Copilot CLI + Claude (Opus 5.5) · Used for: Copilot built the shop-helper agent from the six blocks, wrote total_wait_days, tests/test_total_wait.py and docs/total-wait.md, and made the commit; Claude explained the slides · Checked by: copilot skill list, the hook by hand (deny), /env showing preToolUse: 1 hook, git show --stat HEAD (9 files)
- W06 · Claude (Opus 5.5) · Used for: explained the tutorial loop up to slide 31 · Checked by: ran the loop myself (8/8, 2 of 12 runs)
- W07 · Claude Code (Opus 5.5) · Used for: wrote GLOSSARY.md and AGENTS.md · Checked by: read and edited both files before commit
- W07 · Claude (Opus 5.5) · Used for: guided spec.md (I wrote it), the simulator, tests SC2/SC3, and the MCP server (it wrote sim/server.py and make_small_reps on my request, then explained them) · Checked by: simulator vs MR-Zero (max diff 0.0031); pytest 4 passed locally and in CI; Claude Code called simulate and got the same 8 values as a direct run

- W08 · GitHub Copilot CLI 1.0.129 + Claude Code (Opus 5.5) · Used for: Claude guided me step by step to add the course template parts to my MCP server (call record runs/calls.jsonl, input limits, refused input as text, boundary tests); Claude Code answered one question through the simulate tool · Checked by: pytest 6 passed locally; the record stayed at 2 lines after the tests; Claude Code's 3 calls are all in runs/calls.jsonl with the same T1 values