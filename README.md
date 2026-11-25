# GitHub Actions Fundamentals sandbox

This private starter repository supports a beginner CI exercise with a small
Python project. It is an initial sandbox, not a production-ready offering.
The instructor must confirm access, policies, billing, and the exercise reset
process before using it with learners.

## What is here

- `shop.py`: a simple subtotal calculation, expressed in cents.
- `tests/`: standard-library `unittest` checks; no package installation needed.
- `training/ci.yml.example`: a reference workflow that is not active in this
  location. Learners create their own file in `.github/workflows/`.
- `training/labs.md`: draft learner exercises.

## Run locally

Requires Python 3.12 for the reference CI workflow. To run the checks:

```shell
python -m unittest discover -s tests -v
```

Confirm that the output reports multiple tests; a run discovering zero tests
is not a successful exercise.

## Start the workflow exercise

Use your assigned copy or branch; do not overwrite another learner's work.
Create `.github/workflows/ci.yml` from `training/ci.yml.example` and review
the trigger, permissions, action references, Python version, and test command.
Commit and push the file, then open the run in the repository's Actions tab.

The reference uses GitHub-hosted runners and GitHub's published checkout and
setup-python actions pinned to release commits. The repository owner must
confirm allowed actions and available Actions minutes. Runs may incur charges
after included usage is exhausted. No deployment credentials are required.

For the failure exercise, follow `training/labs.md` in an isolated branch.
Change the code back after observing the failure and push a new commit. A
re-run of the original run uses its original commit; it will not test a later
fix.

## Initial sandbox validation

On November 25, 2026, the reference workflow was tested in this private
repository on a GitHub-hosted Ubuntu runner using Python 3.12.16:

- [Passing baseline](https://github.com/v-gittykat/github-actions-fundamentals-sandbox/actions/runs/45671514141): all five tests ran.
- [Controlled failure](https://github.com/v-gittykat/github-actions-fundamentals-sandbox/actions/runs/45671625979): the test step reported
  the seeded defect.
- [Recovery](https://github.com/v-gittykat/github-actions-fundamentals-sandbox/actions/runs/45671705385): a new run for the corrected
  commit passed all five tests.

These are push-triggered runs, not a validation of the pull request event,
learner access, course timing, or delivery readiness. The `main` branch
intentionally has no active workflow; the tested workflow is on
`validation/ci`. SME and facilitator review is still required.

## Before teaching

- Review the workflow and action references against current policies.
- Test starting states, the failure, recovery, access, and reset instructions.
- Decide how each participant gets an isolated repository or branch.
- Prepare an authentic run/log capture and an offline fallback.
- Have the technical SME and facilitator review the exercises.

Reference: [GitHub Actions documentation](https://docs.github.com/en/actions).
