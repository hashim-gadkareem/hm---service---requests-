# HM Service Requests

A Frappe / ERPNext custom app for managing service and maintenance requests:
intake, assignment, workflow tracking, on-site service visits, summary
reporting and printable work orders.

Author: Hashim Gadkareem

## Features

- **Service Request** DocType — customer, equipment, request type
  (Corrective / Preventive / Inspection), priority (Low / Medium / High /
  Urgent), assigned user, reported date, rich-text description, and a child
  table of service visits. Records are numbered automatically
  (`SR-YYYY-####`).
- **Service Visit** child DocType — visit date, technician, work done and
  parts used, recorded per visit on each request.
- **Service Request Workflow** — New → Assigned → In Progress → Completed →
  Closed, with dedicated workflow actions (Assign, Start Work, Complete,
  Close) restricted to the System Manager role. The workflow states and the
  workflow itself are created automatically by the app's `after_install`
  setup (`hm_service_requests/setup.py`).
- **Automatic completion date** — the `Service Request` controller stamps
  `completed_date` with the current date as soon as a request reaches the
  Completed state, and clears it if the request leaves that state.
- **Client script** — pre-fills the reported date on new requests, shows a
  red headline alert on Urgent requests, and warns the user when a request
  is set to Urgent priority.
- **Service Request Summary** script report — counts requests grouped by
  status and request type, including how many are Urgent.
- **Service Request Work Order** print format — a clean Jinja work-order
  layout with the request details, description, visits table and signature
  lines.
- Fully usable through the Frappe **REST API** (token authentication).

## Installation

```bash
bench get-app /path/to/hm_service_requests   # or clone into apps/
bench --site <site> install-app hm_service_requests
bench --site <site> migrate
```

Requires Frappe version-15. Developed and tested on Frappe 15.129.0 with
ERPNext 15.128.0 installed on the same site.

## License

MIT
