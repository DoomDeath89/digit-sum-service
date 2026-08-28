<!--
  Sync Impact Report
  - Version change: (new) → 1.0.0
  - Added sections: Core Principles, Technical Constraints, Development Workflow, Governance
-->
# Digit Sum Service Constitution

## Core Principles

### I. Testable Web Service
Every feature of the service must be independently testable through its HTTP interface.
Clear request/response contracts are required.

### II. Simplicity First (YAGNI)
Start with the simplest implementation that solves the stated problem. No speculative
features, libraries, or abstractions. Complexity must be justified, not assumed.

### III. Stateless Operation
The service MUST be stateless: each request is independent and produces the same result
given the same input. No shared mutable state between requests.

### IV. Clear Error Handling
The service MUST communicate valid input validation failures clearly to the caller.
User-friendly messages with appropriate fallbacks are required.

### V. Deterministic Behavior
Identical inputs MUST always produce identical outputs. No hidden randomness or
environment-dependent behavior.

## Technical Constraints

- Language: Python 3.x
- Framework: Flask (web framework)
- Validation: manual sobre el request JSON
- Server: Flask built-in / WSGI (e.g., gunicorn, waitress)
- The service exposes HTTP endpoints only.

## Development Workflow

- Feature branches based on `develop` (GitFlow model).
- Spec-Driven Development: every feature begins with a spec (funded by the /
  .opencode speckit workflow), then a plan, then tasks, then implementation.
- Tests must pass before a feature is merged.

## Governance

This constitution supersedes all other practices for this project. Amendments require
documentation and version bump. Complexity MUST be justified. All PRs must verify
compliance with the core principles.

**Version**: 1.0.0 | **Ratified**: 2026-08-28 | **Last Amended**: 2026-08-28
