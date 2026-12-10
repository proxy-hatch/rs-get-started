# rs-get-started architecture

## Purpose and context

rs-get-started is a practice repository for trying the rapid-ship Kit from scratch. It has no product, and only people trying the Kit use it.

The package `rs_get_started` is for a small command-line program. The program has no command yet: a later pull request adds its one command, `hello`, test-first. The code has no runtime dependencies. It uses no files, storage or network, and only `settings.py` reads the process environment.

## Main parts

| Part | Where | What it does |
| --- | --- | --- |
| Errors | `src/rs_get_started/errors.py` | Defines `UsageError`, which carries a problem the user can fix and the next step. |
| Inputs | `src/rs_get_started/inputs.py` | Turns log-level text into a `Level`, or raises a `UsageError` that lists the allowed levels. |
| Settings | `src/rs_get_started/settings.py` | Reads `LOG_LEVEL` and `WORKERS` from the environment into a checked `Settings`. |
| Profiling | `src/rs_get_started/profiling.py` | Runs a workload under the py-spy profiler. No check times it. |

The Kit supplied these four modules as the reference code for the Patterns in `docs/patterns/`. The program has no other code yet.

## How data moves

No request enters the program yet, because it has no command. The one flow is configuration. `load_settings` reads `LOG_LEVEL` and `WORKERS` from the environment and checks each value. `parse_level` turns the `LOG_LEVEL` text into a `Level`. A bad value stops `load_settings` with a `UsageError`. Otherwise `load_settings` returns a `Settings` to its caller, and nothing is stored.

`profiling.workload` calls `load_settings` with a fixed environment, so py-spy has code to sample.

## Decisions

The decisions behind these parts are ADRs in `docs/adr/`. Link each ADR here when you add it.

## Work on the code

Start at [AGENTS.md](AGENTS.md). It lists the commands, the directory guides and the Rules. `./devctl check` runs every check CI requires.
