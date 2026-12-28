# Task 4 - URL Inventory Counts

## Inventory Summary

| Metric | Count |
|---|---:|
| Raw URL lines | 14 |
| Approved raw lines | 11 |
| Excluded raw lines | 3 |
| Unique approved canonical URLs | 9 |
| Approved hosts | 5 |
| Distinct host + path routes | 8 |

## Normalization Notes

- Original URLs and source IDs were preserved in raw_urls.csv.
- Hostnames were compared without case sensitivity.
- URL fragments were removed.
- Exact duplicate canonical URLs were merged.
- All source IDs were retained in the cleaned inventory.
- Query parameter names and values were preserved.
- Static assets were retained and labelled separately.
- Out-of-scope and external URLs were recorded in rejected_urls.csv.
- No URLs were fetched or crawled.

## Route Grouping

The two search URLs share the same host and path:

- northstar.test/search?q=course
- northstar.test/search?q=network

They count as two canonical URLs but one distinct host + path route.
