# rs-get-started

rs-get-started is a practice repository for trying the rapid-ship Kit from scratch. It has no product, and only people trying the Kit use it. It is a Python package, `rs_get_started`, for a small command-line program. The program has one command, `hello`.

## Run it

Install [uv](https://docs.astral.sh/uv/). From the repository root, run:

```sh
uv run python -m rs_get_started hello
```

The program prints `Hello, world!` and exits with status 0. The first `uv run` also sets up the environment.

## Check a change

`./devctl check` runs every check CI requires. Add `--tier fast` for the quick subset that the pre-commit hook runs. `./devctl doctor` reports the tools, settings and GitHub configuration this machine and repository lack.

## Work on it

Agent instructions start at [AGENTS.md](AGENTS.md), which lists the commands, the directory guides and the Rules. The parts of the system and how data moves between them are in [ARCHITECTURE.md](ARCHITECTURE.md).
