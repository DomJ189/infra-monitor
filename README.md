# infra-monitor

A Python tool for checking whether selected hosts are reachable and recording response times. Multi-host checks save results to SQLite.

## Status

Early development. Single-host and multi-host checks work. Multi-host results are stored in SQLite.

## Requirements

- Linux with the `ping` command (tested on Ubuntu Server 26.04)
- Python 3

## Setup

```bash
git clone git@github.com:DomJ189/infra-monitor.git
cd infra-monitor
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
```

## How to run

Check one host:

```bash
python check_host.py 8.8.8.8
```

It prints `UP <host> <ms> ms` or `DOWN <host>`. Exit codes: `0` if the host replied, `1` if it did not (or the name could not be resolved), `2` for wrong usage.

Check every host listed in `hosts.txt` (one per line):

```bash
python check_all.py
```

Example output:

```text
UP 8.8.8.8 27.5 ms
UP 1.1.1.1 12.3 ms
DOWN not-a-real-host.invalid
DOWN 10.255.255.1
2 up, 2 down
```

Only add hosts you own or public servers such as DNS resolvers.

## Results

`check_all.py` saves each host check to the SQLite database `monitor.db`, including the host, whether it was reachable, the response time, and a UTC timestamp. The database is created automatically when the monitor runs and is excluded from Git.

To view the stored results from the project folder:

```bash
sqlite3 monitor.db "SELECT * FROM results;"
```

## Run the tests

```bash
pytest -v
```

## Limitations

- Linux `ping` only; the flags differ on macOS and Windows.
- `check_all.py` reads `hosts.txt` from the current folder, so run it from the project folder.
- Hosts are checked one at a time, so long lists are slow.
- Results are stored in `monitor.db`, but the application does not yet provide a way to view the history.

## Planned

- A small FastAPI backend to view results
- Docker, Terraform, and a CI/CD pipeline