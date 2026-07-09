There is an Apache-style access log at /app/access.log.

Analyze the log and generate a JSON report at /app/report.json.

Success criteria:

1. Read the input from /app/access.log without modifying it.
2. Create the output file at /app/report.json.
3. The output must be valid JSON.
4. Include a field named "total_requests" containing the total number of requests in the log.
5. Include a field named "unique_ips" containing the number of unique client IP addresses.
6. Include a field named "top_path" containing the most frequently requested URL path.