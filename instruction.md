Read the Apache-style access log at /app/access.log and write a JSON traffic report to /app/report.json. Treat every non-empty line as one request. The client IP address is the first whitespace-separated field of each line. The requested path is the path following the HTTP method inside the quoted request field.

Success criteria:

1. /app/report.json must be valid JSON containing exactly these fields: total_requests as an integer, unique_ips as an integer, and top_path as a string.

2. total_requests must equal the number of non-empty records in /app/access.log, and unique_ips must equal the number of distinct client IP addresses appearing in those records.

3. top_path must be the path requested most frequently across the log. If multiple paths have the same highest count, use the path that appears first in /app/access.log.

Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.