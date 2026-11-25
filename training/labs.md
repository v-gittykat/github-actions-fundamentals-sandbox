# Draft learner exercises

These exercises require a reviewed sandbox and facilitator rehearsal before
delivery. Work in a personal copy or assigned branch.

## Lab 1: create a CI workflow

1. Run `python -m unittest discover -s tests -v` and confirm five tests pass.
2. Create `.github/workflows/ci.yml` using `training/ci.yml.example`.
3. Identify the events, job, runner, actions, permissions, and test command.
4. Commit and push your workflow. In Actions, open the run and its test step.
5. Record the run URL and explain which tests ran.

**Checkpoint:** the workflow runs five tests successfully. If the run does not
start, ask the facilitator to check Actions permissions and policy.

## Lab 2: investigate and recover

1. In `shop.py`, temporarily replace `return quantity * unit_price_cents` with
   `return quantity`. This intentionally introduces a bug.
2. Commit and push the change. Find the failed run and test-step output.
3. Identify a failing test and explain how the output relates to the bug.
4. Restore the multiplication, commit, and push the correction.
5. Open the **new** run for the corrected commit and confirm all five tests pass.
   Record both run URLs and explain the fix.

**Reset:** restore `shop.py` to its starting state and verify that the local
tests pass. The facilitator should supply a known-good checkpoint and a
fallback for participants unable to run Actions.

Never use an actual secret, personal credential, or production repository in
these exercises.
