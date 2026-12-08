# Product requirements

## Purpose
Telecommunications engineering harness: produce telecommunications engineering calculation reports and data from validated project inputs, with traceable results.

## Users
A designer who owns the project data, and the licensed professional who reviews and signs.

## In scope
- Structured cabling.
- Networks and CCTV.
- Access control.
- Reports in Spanish or English, rebuilt from templates on every run, and numbered simulations with fictitious data.

## Out of scope
- Power supply (`291-lv-module`).
- Fire alarm networks (`291-fp-module`).
- Approval of engineering.

## Requirements
1. A change in an earlier module propagates through the whole pipeline.
2. Templates hold no project data and are never written by code.
3. Offline runs are reproducible.
4. Nothing private is published to the repository.
5. No norm value is hard-coded: it is read from `knowledge/standards` and stays `pending review` until a person approves it.

## Epics
| ID | Epic | PRD |
|---|---|---|
| EP-001 | Foundation | `docs/specs/epics/EP-001-foundation.md` |
| EP-002 | Structured cabling | `docs/specs/epics/EP-002-structured-cabling.md` |
| EP-003 | Networks and CCTV | `docs/specs/epics/EP-003-networks-and-cctv.md` |
| EP-004 | Access control | `docs/specs/epics/EP-004-access-control.md` |
| EP-005 | Deliverables | `docs/specs/epics/EP-005-deliverables.md` |
| EP-006 | Contracts and integration | `docs/specs/epics/EP-006-contracts-and-integration.md` |
