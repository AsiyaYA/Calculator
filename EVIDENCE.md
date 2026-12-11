# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 4a1833cbe07183e04b583e26f20c1f5c36df9604

- Reused lab files, tests and examples: calculator.py, test_calculator.py, requirements-dev.txt
- Feature branch and PR: Name - Coursework [, URL and saved PR file in evidence/]
- Self-review: [what you checked in the diff and the outcome]
 
## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R number - R5, R7; test file/function - test_batch_calculator.py/test_process_calculation
- Expected result and actual failure: Expected - A result of OK, 11(showing correct addition) and ""; Actual faliure - NotImplementedError
- Before/fix commits: Before - 5399f5c4c99ceca6789ee0d18bef6556409ec74d; After - 
- Failing/passing local runs: Failing: command - python3, -m pytest -v; outcome - 1 failed test, 6 passed tests; local log - evidence/local-before.txt
                              Passing: command - python3, -m pytest -v; outcome - 7 passed tests; local log - evidence/local-after.txt
- Failing/passing CI runs: https://github.com/AsiyaYA/Calculator/actions/runs/48806394059/job/150057801929
- CI diagnosis: event - push; runner - ubuntu-latest; job - tests; failed step - Run the tests; useful log message - NotImplementedError
- Cause and implementation fix: cause - the function process_calculation was not implemented; fix - implement the function for all given operators with required error messages to help debug if there is an error

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: Normal run command - python3 batch_runner.py data/normal.csv results.csv; Outcome - 6 passed calculations no errors; Output - evidence/native-normal.csv; Log - evidence/native-normal.log
                            Mixed run command - python3 batch_runner.py data/mixed.csv mixed-results.csv; Outcome - 4 passed calculation, 4 expected errors; Output - evidence/native-mixed.csv; Log - evidence/native-mixed.log
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: the 2nd calculation failed becuase of division by 0, the 4th calculation failed becuase power is not a listed operator, the 5th calculation failed because hello is not a valid number, the 8th calculation failed because the first input (a_text) was empty
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
