# PyCheck — Core Availability Logger

A small, single-file Python utility that reads a list of websites, checks their HTTP availability using the `requests` library, and logs timestamped results (status codes or connection errors).

## Features

- Reads sites from a plain text file (one URL per line).
- Makes HTTP requests and records status codes or errors.
- Appends timestamped results to a log file for later review.

## Prerequisites

- Python 3.8+ (works with 3.8/3.9/3.10+)
- Install the `requests` library:

```bash
pip install requests
```

## File structure

- `website_checker.py` — main script that performs the checks and writes logs.
- `sites_to_check.txt` — input file containing one URL per line.
- `availability_log.txt` — output log file with timestamped results.
- `README.md`, `LICENSE`, etc. — repository metadata.

## Usage

1. Populate `sites_to_check.txt` with the websites you want to monitor, one per line. Example:

```text
https://example.com
https://another-site.org
```

1. Run the checker:

```bash
python website_checker.py
```

1. Review results in `availability_log.txt`.

## Notes

- The script appends to the log file; rotate or archive it periodically if used frequently.
- If you need scheduled checks, run the script from a scheduler (cron, Task Scheduler, CI pipeline, etc.).

## License

See the `LICENSE` file for license details.

Enjoy! 🚀