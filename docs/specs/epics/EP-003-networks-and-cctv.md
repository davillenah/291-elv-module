# EP-003 Networks and CCTV
Harness: `291-elv-module` · Priority: 2 · Status: open

## Goal
Design the network and the cameras.

## Scope
- Network architecture and switches.
- Camera coverage and storage.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `network-design` module.
- [ ] `cctv-design` module.

## Source in EPC-291
none: written for this harness. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).
