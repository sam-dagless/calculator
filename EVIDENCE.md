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

- Starting commit: [e60479f1ba0ded472455978bca128dcd250c7fc0]
- Reused lab files, tests and examples: [ The supplied coursework files batch_calculator.py, batch_runner.py and the data/ folder were also copied into the project as starter materials.]
- Feature branch and PR: [cw-batch-calculator,github.com/sam-dagless/calculator/pull/7, evidence/pull_request.png ]
- Self-review: [checked the git diff, preserved the exsiting calculator functionality and confirmed all 7 test passed]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R1 test_bathch_calculator.py/ test_batch_addition]
- Expected result and actual failure: [expected result and actual failure: expeted(ok,5,) but at first got a error notIMpllementedError]
- Before/fix commits: [5fe75b9 before fix, 3992894 after fix]
- Failing/passing local runs: [python -m pytest -v initally 1 failed and 6 passed then 7 passed.Logs:evidence/local-before.txt and evidence/local-after.txt]
- Failing/passing CI runs: [Failing run: https:/github.com/sam-dagless/calculator/actions/run/50077926846, commit 1 cfa6dc. screenshot evidence/ci-before-failure.png successfu run URL and commit still adding/]
- CI diagnosis: [Push event, Ubuntu runner, tests job, run the test step. Eroor NotImplementedError]
- Cause and implementation fix: [The function was incomplete. I iplemented input validation, erro handling and the 4 arithmatic operations. all 7 tests now pass]

## 3. Repeatable checks and local hook

- Common check script: [scripts/check.sh , used locally using ./scripts/check.sh and by the pre-commit hook]
- Prerequisites and hook installation: [Python environment with pytest installed. Run chmod +x scripts/check .gitignore/pre-commit and git config core.hookPath .gitignore]
- Blocked commit attempt: [Attempted commit "Test pre-commit hook blocks failing tests2 . The hook ran 8 test; 1 failed on purpose and 7 passed so that the commit was blocked.Base commit: 3992894. Temporary change; test_hook_failure.py]
- Permitted commit after the fix: [All 7 test passed and the hook allowed the commit.commit: dc9b85d. A futher evidence commit was created; 780c7ad]
- Hook limitations and independent CI checks: [A developer can bypass loacl hooks, so they are not a security guaranted. Github actions independanlty runs the test on the push and pull requests]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [Ran python3 batch_runner.py data/normal.csv results.csv and python3 batch_runner.py data/mixed.csv mixed-results.csv. the evidence; evidence/noraml-results.csv, evidence/mixed-results.csv and evidence/mixed-run.txt]
- Container build/run commands and image tag: [Built using the docker build -t calculator:v1.0. Then ran both batches using docker run --rm with image calculator:v1.0]
- Input/output transfer: [Mounted teh local directiory at /data and the project directionary at / output using -v. input csv files were read from /data and ooutput csv files were saved to /output.]
- Mixed-run interpretation: [8 records were processed; 4 passed and 4 failed. record 2 had division_by_zero. Later record 6 and 7 still succeded, showing that one failed record did not stop subsequent processing]
- Python version and Docker environment: [Python 3.12.3 podman 4.9.3 using its docker compatible CLI]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [commit 3487794. Suecssfcul github actionsrun: https://github.com/sam-dagless/calculator/actions/runs/50107990643. Workflow: calculator CI, run Cw batch calculator #22/]
- Test gate, image build and smoke-test outcomes: [All 7 pyhton tests passed. the calculator:ci container image build successfully and the smoke test processed 3 records successfully]
- Smoke fixture and expected-output check: [Used data/ci-smoke.csv and data/ci-smoke-expected.csv.the generated csv was compare against the expected output aftre normalising line endings. Evidnce: Evidence/ci-smoke-input.csv, evidence/ci-smoke-expected.csv, evidence/ci-smoke-results.csv and evidence/ci-smoke-run.txt.]
- Failure handling: [THe workflow stops if python test fail, the container image cannot build, the batch command fails or the generated csv differs from the expected output]

## 6. Reproduction notes

- Checkout tested during development: [commit 3487794 on branch w-batch-calculator]
- Documented setup and commands tried: [README reference currently documents the running calculator.py using python3 calculator.py. the batch processig, automated tests, pre-commited checks and container commands will be documented beofre the final submission]
- Outcome and any limitations: [The original calculator and batch calculator have een tested. There were seven python tests that passed and the container smoke test successfully processed three recoreds. A fresh checkoutt of the final release commit is still required]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
