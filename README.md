# Calculator

A Python 3 calculator developed for SCCM4910 DevOps.

## Features

- Interactive calculator supporting addition, subtraction, multiplication and division.
- Batch processing of CSV files.
- Input validation and error handling.
- Automated unit tests.
- Pre-commit checks.
- Containerised batch execution.

## Requirements

- Python 3.11 or later.
- Git.
- Docker or a compatible container runtime for container execution.

## Run the interactive calculator

```bash
python3 calculator.py
```

Enter the first number, operator (+, -, *, /), and second number.

## Run the batch calculator

```bash
python3 batch_runner.py data/ci-smoke.csv results.csv
```

The input CSV must contain the columns:

```csv
operation,a,b
add,2,3
divide,7,2
```

The output CSV contains the row number, status, result and error code.

## Run automated tests

Run all tests:

```bash
python -m pytest -v
```

Alternatively, run the project check script:

```bash
./scripts/check.sh
```

## Pre-commit checks

Enable the Git pre-commit hook:

```bash
git config core.hooksPath .githooks
```

The hook runs `scripts/check.sh` before allowing a commit.

## Build and run the container

Build the image:

```bash
docker build -t calculator:v1.0 .
```

Run the batch calculator in a container:

```bash
docker run --rm \
  -v "$PWD/data:/data" \
  -v "$PWD/results:/output" \
  calculator:v1.0 \
  python batch_runner.py /data/ci-smoke.csv /output/results.csv
```

## Continuous integration

GitHub Actions runs the Python tests, builds the container image and executes a batch smoke test when changes are pushed or a pull request is updated.

Workflow: https://github.com/sam-dagless/calculator/actions/workflows/ci.yml

## Development and acknowledgements

This project builds on the calculator coursework and supplied lab materials. Reused or adapted material is acknowledged in the coursework evidence.
