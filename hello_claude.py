import re
import urllib.request

url = "https://example.com"

with urllib.request.urlopen(url) as response:
    status = response.status
    html = response.read().decode("utf-8", errors="replace")

match = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
title = match.group(1).strip() if match else "(no title found)"

print(f"Status code: {status}")
print(f"Page title: {title}")
