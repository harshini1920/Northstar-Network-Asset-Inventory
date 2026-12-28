# Task 5 - Attack Surface Review Priorities

## Priority 1 - Portal Login Route

**Host:** portal.northstar.test  
**Route:** /login  
**Priority:** High

- **Exposure:** The login route was found in the supplied URL export.
- **Inputs:** Authentication-related input may be present, but the supplied evidence does not identify the actual form fields.
- **Uncertainty:** H04 records HTTP 403 only for the portal root path (/). The response for /login is unverified.
- **Reason for priority:** Authentication entry points deserve careful review during an authorized assessment.

## Priority 2 - API Catalog Route

**Host:** api.northstar.test  
**Route:** /v1/catalog  
**Priority:** High

- **Exposure:** The catalog route was identified in the supplied URL export.
- **Inputs:** The URL contains the query parameter `page`.
- **Uncertainty:** H03 confirms a 200 response only for /health. The catalog route has no direct HTTP observation.
- **Reason for priority:** API routes and their input parameters should be reviewed during an authorized assessment.

## Priority 3 - Search Route

**Host:** northstar.test  
**Route:** /search  
**Priority:** High

- **Exposure:** Two search URLs were identified in the supplied export.
- **Inputs:** The `q` query parameter contains the values `course` and `network`.
- **Uncertainty:** No direct HTTP observation was supplied for this route.
- **Reason for priority:** User-controlled search inputs are useful areas for future authorized review.

## Review Limitations

- Priorities are based on supplied offline evidence only.
- No live requests, crawling, scanning, or exploitation were performed.
- No vulnerabilities are confirmed by route names, parameters, or status codes.
- Future validation requires an authorized live lab session and approved scope.
