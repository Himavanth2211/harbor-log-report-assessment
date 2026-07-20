Please analyze the Apache access log located at `/app/access.log`. I need a summary of the traffic saved as a JSON file to exactly `/app/report.json`.

Please ensure your report meets the following criteria:
1. It contains a `total_requests` key with the integer count of all requests.
2. It contains a `unique_ips` key with the integer count of unique client IP addresses.
3. It contains a `top_path` key with the string value of the most frequently requested path.