# Library loans

## Project facts

- Python 3 standard library only. Do not add dependencies.
- Money is integer cents. Never use floats for fees.
- Fee rules live in `loans/fees.py`. Reporting lives in `loans/report.py`.

## Commands

- Run all tests: `python3 -m unittest -v`
- Run one file: `python3 -m unittest tests.test_fees -v`

## Working rules

- Explore and propose a plan before editing more than one file.
- Every behavior change needs a test that fails before the change and passes after it.
- Never weaken, skip, or delete an existing test to make a change pass. If a test looks wrong, stop and explain why.
- Keep diffs small. Do not reformat unrelated code.
- Do not read or edit `.env` files or anything under `secrets/`.
