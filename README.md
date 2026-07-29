# Automation Reliability Checklist

A small, vendor-neutral, machine-checkable starting point for reviewing an automation before it is relied on. It helps a team record the trigger, ownership, failure handling, observability, recovery, and change-control evidence that should be reviewed.

## What this is

- An original JSON checklist template plus a dependency-free Python validator.
- A planning and review aid for a single automation or workflow.
- Licensed under MIT; see `LICENSE`.

## What this is not

This repository does not certify a system, measure uptime, replace a production review, or guarantee reliability, availability, security, or compliance. Passing `validate_template.py` only proves that a checklist file has the expected structure. Do not put credentials, tokens, customer data, or private logs in the template or in an inquiry issue.

## Quick start

```bash
python validate_template.py automation-reliability.template.json
python tests/test_validator.py
```

Copy `automation-reliability.template.json`, replace the placeholder evidence references with links or identifiers that are safe for the intended review, and run the validator before sharing it.

## Bounded inquiry route

This repository has a GitHub issue template named **Diagnostic inquiry**. It is the only inquiry route provided here. A scope-fit request may ask about a fixed GBP 299 automation reliability diagnostic: a review of sanitized design and evidence followed by prioritized written recommendations. It excludes production access, remediation, ongoing monitoring, incident response, SLAs, availability guarantees, and certification. Opening an issue is not a purchase or a commitment; scope, payment, and delivery are agreed separately only if there is a fit.

## Contents

- `automation-reliability.template.json` - reusable checklist structure.
- `validate_template.py` - standard-library JSON structure validator.
- `tests/test_validator.py` - positive and negative validation tests.
- `.github/ISSUE_TEMPLATE/diagnostic-inquiry.yml` - bounded GitHub-native inquiry form.

## Use and rollback

Adopt only the copied template in your own repository. To stop using it, remove that copied file and any workflow that reads it. This repository itself has no hosted service, telemetry, credentials, production access, or customer data.
