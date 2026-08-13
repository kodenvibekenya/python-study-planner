# Study Session Planner mastery gate

You have completed this project only when all three parts are true:

- [ ] **Automated checks are green:** `python3 -B -I tests/run_tests.py` reports no
  failures or errors.
- [ ] **All manual checks below pass.**
- [ ] **All three explain-back prompts can be answered without notes.**

## Manual checks

- [ ] Run `python3 study_planner.py`; the fitted session stays within the
  printed time limit.
- [ ] Mark every sample task done; unfinished topics and the fitted session are empty.
- [ ] Add the same tag with different capitalisation; the displayed tag set still has
  one normalised value.
- [ ] Change a tag inside the fitted result and confirm `SAMPLE_TASKS` is unchanged.

## Explain back

1. Why is the whole plan a list while one task is a dictionary and the tag result is
   a set?
2. What aliasing bug could occur if `fit_session` returned the original dictionaries?
3. How does the loop decide whether to include, skip, or ignore each task?

## Evidence record

Copy this short record into a pull request, issue, or learning log:

- Commit checked:
- Automated command, date/time, and complete result:
- Manual result for each item:
- Reviewer and pass/revise result for prompts 1–3:
- Help, tools, examples, or references used:
- One remaining limitation or next improvement:

A reviewer should ask one follow-up when an explanation is unclear. See the
[free three-gate mastery guide](https://kodenvibe.tech/notes/mastery/) for the full
pass rule.

## Honest boundary

This is formative practice, not a certificate. Because a learner controls the code,
tests, and workflow, a green check proves only that one revision passed those visible
checks. It does not prove authorship, lasting understanding, or professional
readiness; the manual and explain-back gates still matter.
