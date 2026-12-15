## Rate Limiter & CI Matrix
- Limiter Module: [limiter.py](./limiter.py) validates both per-minute `limit` and `burst` thresholds.
- Incident Autolinks: Configured `INC-` ticket references under Settings > Autolink references.
- Multi-Version CI: Tested across python `3.10`, `3.11`, `3.12 via `.github/workflows/matrix-test.yml`
