# EP-002 Structured cabling
Harness: `291-elv-module` · Priority: 1 · Status: in progress

## Goal
Design the cabling of the building.

## Scope
- Outlet counts by room.
- Cable lengths and pathway fill.
- Racks and patch panels.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] Research of the discipline.
- [ ] `outlet-layout` module.
- [x] `link-budget` module, the fibre budget of `cabling-sizing` with the PoE balance of the switches (CHG-001 keeps what is open).

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
