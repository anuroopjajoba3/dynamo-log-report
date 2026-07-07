There is an Apache-style access log at /app/access.log. Each line is one HTTP request in common log format, e.g.:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Parse the log and write a summary report to /app/report.json. The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer): the total number of request lines in the log
- `unique_ips` (integer): the number of distinct client IP addresses (the first field of each line)
- `top_path` (string): the request path that appears most often in the log

Success criteria:

1. /app/report.json exists and parses as a single JSON object containing exactly the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` equals the number of request lines in /app/access.log.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.
