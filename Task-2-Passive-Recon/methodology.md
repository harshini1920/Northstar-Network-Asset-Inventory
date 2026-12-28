# Task 2 - Passive Reconnaissance

## Objective
Build a passive candidate inventory using the supplied
Certificate Transparency and archive records.

## Methodology
1. Extract hostnames from CT and archive records.
2. Convert DNS names to lowercase.
3. Merge duplicate candidates.
4. Preserve all original source IDs.
5. Compare candidates against the five approved hostnames.
6. Separate literal hostnames, wildcard patterns and external names.

## Scope Rules
Only the five hostnames listed in the assessment are approved.

Wildcard patterns are not treated as actual hostnames.
External domains are excluded from the approved scope.

## Availability Limitations
Passive certificate and archive records do not establish
current DNS resolution, service availability or authorization.

Current availability is therefore recorded as Unknown.

## Result
Nine unique candidates were identified and classified.

