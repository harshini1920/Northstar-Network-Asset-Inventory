import csv
from pathlib import Path
from urllib.parse import urlparse

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "raw_urls.csv", newline="") as file:
    raw = list(csv.DictReader(file))

with open(BASE_DIR / "urls_clean.csv", newline="") as file:
    clean = list(csv.DictReader(file))

with open(BASE_DIR / "rejected_urls.csv", newline="") as file:
    rejected = list(csv.DictReader(file))

approved_hosts = {
    "northstar.test",
    "www.northstar.test",
    "api.northstar.test",
    "portal.northstar.test",
    "docs.northstar.test"
}

raw_count = len(raw)
clean_count = len(clean)
rejected_count = len(rejected)

hosts = set()
routes = set()

for row in clean:
    parsed = urlparse(row["canonical_url"])
    hosts.add(parsed.hostname)
    routes.add((parsed.hostname, parsed.path))

print("TASK 4 URL INVENTORY VERIFICATION")
print("--------------------------------")
print("Raw URL lines:", raw_count)
print("Cleaned canonical URLs:", clean_count)
print("Rejected URLs:", rejected_count)
print("Approved hosts:", len(hosts))
print("Distinct host + path routes:", len(routes))

print("\nCHECKS")

print("Raw count:", "PASS" if raw_count == 14 else "FAIL")
print("Cleaned count:", "PASS" if clean_count == 9 else "FAIL")
print("Rejected count:", "PASS" if rejected_count == 3 else "FAIL")
print("Approved hosts:", "PASS" if hosts == approved_hosts else "FAIL")
print("Route count:", "PASS" if len(routes) == 8 else "FAIL")

if raw_count == 14 and clean_count == 9 and rejected_count == 3 and hosts == approved_hosts and len(routes) == 8:
    print("\nOverall Result: PASS")
else:
    print("\nOverall Result: CHECK REQUIRED")
