# Task 3 - Activity Classification

## Activity Classification

| Activity | Classification | Reason |
|---|---|---|
| Reading a certificate export | Passive | Uses previously collected certificate records |
| Reading an archive export | Passive | Uses previously collected archived URL records |
| Sending a request to a lab HTTP server | Active | Directly interacts with the HTTP server |
| Querying the lab authoritative DNS server directly | Active | Directly queries DNS infrastructure |

## Important DNS and HTTP Observations

### WWW Redirect
D02 identifies www.northstar.test as a CNAME
of northstar.test.

H02 records a 301 redirect to:
https://northstar.test/

### External Documentation Provider
D05 identifies docs.northstar.test as a CNAME
of help.vendor.invalid.

The external provider is not part of the approved scope.
H05 records a 200 response for /guides.

### Old Hostname
D06 records NXDOMAIN for old.northstar.test at T0.
This does not establish permanent unavailability.

### Portal Hostname
H04 records a 403 response for the root path (/).
This does not establish the response for /login
or any other portal route.

### API Hostname
H03 records a 200 response for /health.
This does not establish availability of other API routes.

## Conclusion

The supplied DNS and HTTP records represent observations
from one lab session at T0. They do not establish permanent
availability or confirm security vulnerabilities.
