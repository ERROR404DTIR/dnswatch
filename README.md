# dnswatch

DNSWatch is a tiny local DNS drift tracker. Run it from cron or a scheduled task to keep a history of A and AAAA answers and notice when a domain begins resolving to a different address.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/runtime-standard%20library-16A34A) ![License](https://img.shields.io/badge/license-MIT-8B5CF6)

<img src="assets/flow.svg" alt="dnswatch animated workflow" width="100%">

## Features

- Capture IPv4 and IPv6 answers with the system resolver.
- Compare each observation with the previous snapshot.
- Keep a per-host JSON history on disk; no account or hosted service.
- Print a readable change summary or machine-readable JSON.

## Requirements

- Python 3.10 or newer
- No third-party runtime dependencies

## Quick start

```bash
python3 main.py example.com --state ./data/dns-history.json
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Project layout

- `main.py` — command-line interface and core logic
- `tests/test_main.py` — regression tests for validation and core behavior
- `assets/flow.svg` — animated project workflow illustration

## Design notes

The tool is intentionally local-first. It does not require an account, send telemetry or store credentials. Network-facing tools make only the requests needed for the requested operation.

## Contributing

Please include a regression test for each behavior change. Keep the standard-library runtime dependency-free and document any change to command syntax or report fields.

## License

MIT. See [LICENSE](LICENSE).
