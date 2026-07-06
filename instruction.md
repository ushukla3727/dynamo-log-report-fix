There is an Apache-style access log at `/app/access.log`.

Parse the log and produce a JSON summary report at `/app/report.json` with
exactly these fields:

- `total_requests` (integer) — total number of request log lines.
- `unique_ips` (integer) — number of distinct client IP addresses.
- `top_path` (string) — the request path (e.g. `/index.html`) requested most often.

## Success criteria

1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` equals the actual number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the actual number of distinct IP addresses in the log.
4. `top_path` equals the single most frequently requested path in the log.