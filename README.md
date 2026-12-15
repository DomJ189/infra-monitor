# infra-monitor

A Python tool that checks whether selected hosts are reachable, records
response times, and (soon) stores the results in SQLite.

## Status

Early development. Single-host and multi-host checks work. Storing results
in SQLite is the next step.

## Requirements

- Linux with the `ping` command (tested on Ubuntu Server 26.04)
- Python 3

## Setup

```
git clone git@github.com:<your-github-username>/infra-monitor.git
cd infra-monitor
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
```

## How to run

Check one host:

```
python check_host.py 8.8.8.8
```

It prints `UP <host> <ms> ms` or `DOWN <host>`. Exit codes: `0` if the host
replied, `1` if it did not (or the name could not be resolved), `2` for
wrong usage.

Check every host listed in `hosts.txt` (one per line):

```
python check_all.py
```

Example output:

```
UP 8.8.8.8 27.5 ms
UP 1.1.1.1 12.3 ms
DOWN not-a-real-host.invalid
DOWN 10.255.255.1
2 up, 2 down
```

Only add hosts you own or public servers such as DNS resolvers.

## Run the tests

```
pytest -v
```

## Limitations

- Linux `ping` only; the flags differ on macOS and Windows.
- `check_all.py` reads `hosts.txt` from the current folder, so run it from
  the project folder.
- Hosts are checked one at a time, so long lists are slow.
- Results are printed, not stored yet.

## Planned

- Store each result with a timestamp in SQLite
- A small FastAPI backend to view results
- Docker, Terraform and a CI/CD pipeline