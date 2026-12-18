# CI/CD Simulation Studio

An offline, interactive educational simulator for continuous integration and deployment pipelines. Model build, test, security, approval and deployment stages; investigate failures and compare release strategies without touching actual infrastructure.

## Problem and background

Software delivery frequently fails because of broken dependencies, failing automated tests, resource contention, unsafe releases and missing rollback plans. CI/CD pipelines coordinate these activities using dependency graphs, automated checks and controlled deployments. This project makes those relationships observable in a local simulation.

## Features

- Editable pipeline dependency graph, with cycle and input validation.
- Deterministic, seeded simulation of parallel execution, retries and downstream skips.
- Configurable worker capacity, approval gates and stage failure probabilities.
- Rolling, canary and blue-green deployment simulations with health checks and optional rollback.
- Timeline visualization, stage results, release events and instance state.
- Strategy comparison, SQLite-backed session history, JSON and CSV downloads.
- Responsive local dashboard with no external APIs or CDN dependencies.

## Technology

Python 3.10+ standard library, SQLite3, HTML5, CSS and vanilla JavaScript.

## Quick start (Windows PowerShell)

Extract the archive, open PowerShell in the project folder, then run:

```powershell
python app.py
```

Open http://127.0.0.1:8000 in a browser. Keep PowerShell running. Do not open index.html directly: it uses the local Python API. To stop the server, press Ctrl+C. No pip packages or API keys are needed.

## Demonstration

1. Run the healthy preset and review the timeline.
2. Change the worker count or retry limit and run again.
3. Use the release failure preset to observe unhealthy instances and rollback.
4. Compare release strategies using the same configuration and seed.
5. Inspect history and export a run.

## Verification

```powershell
python -m unittest discover -s tests
```

The generated benchmark suite covers a Cartesian grid of configuration values and asserts simulated scheduler, dependency and release invariants. To recreate it:

```powershell
python tools/generate_benchmarks.py
```

See TEST_REPORT.txt and LOC_REPORT.json for the measured results and counting convention.

## Limitations and mitigation

- This simulator does not run real builds, shell commands, CI servers or cloud deployments. Its deterministic model permits safe experiments; use real pipeline staging tests before production releases.
- Fixed stage durations and probabilistic failures are illustrative, not forecasts. Adjust settings and compare multiple seeds to study sensitivity.
- SQLite is suitable for local use, not high-volume distributed workloads. Move to a managed datastore and authenticated deployment service if extending this to a multi-user production system.
- Loopback binding, session tokens, request validation and parameterized SQL reduce local exposure. They do not constitute a production authentication system or a comprehensive security audit.
- Generated tests form most of the physical LOC; this is not a claim of an equivalent amount of independently written application logic.

## Suggested repository

CICD-Simulation-Studio

Create an empty repository before pushing:

```powershell
git init
git add .
git commit -m "Add CI/CD pipeline simulation studio"
git branch -M main
git remote add origin https://github.com/somasundartadepalli60-pixel/CICD-Simulation-Studio.git
git push -u origin main
```

If the remote already has commits, integrate them safely before pushing.
