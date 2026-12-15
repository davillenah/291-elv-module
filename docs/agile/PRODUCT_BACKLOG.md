# Product backlog

Macro backlog: one line per epic. Each epic has its PRD with the stories; the stories enter the sprint backlog only when
the epic is started. `CHG` is a change left open by an earlier modification. Priority: 1 highest. Status: open,
in progress, blocked, done. No project data here.

Scope: telecommunications engineering harness. One discipline is finished before the next starts.

## Epics
| ID | Epic | Goal | PRD | Priority | Status |
|---|---|---|---|---|---|
| EP-001 | Foundation | Engine ready and the shared facts of every telecommunications study in one design basis, fed by standards data. | `docs/specs/epics/EP-001-foundation.md` | 1 | in progress |
| EP-002 | Structured cabling | Design the cabling of the building. | `docs/specs/epics/EP-002-structured-cabling.md` | 1 | in progress |
| EP-003 | Networks and CCTV | Design the network and the cameras. | `docs/specs/epics/EP-003-networks-and-cctv.md` | 2 | open |
| EP-004 | Access control | Design doors, readers and controllers. | `docs/specs/epics/EP-004-access-control.md` | 2 | open |
| EP-005 | Deliverables | Issue the documents of the discipline in Spanish and English, rebuilt from templates on every run. | `docs/specs/epics/EP-005-deliverables.md` | 3 | open |
| EP-006 | Contracts and integration | Exchange data with the other harnesses only through the versioned communication contract. | `docs/specs/epics/EP-006-contracts-and-integration.md` | 2 | open |

## Changes
| ID | Change | Impact | Paths | Priority | Status |
|---|---|---|---|---|---|
| CHG-001 | `link-budget` (ELV-MC-01): optical loss of fibre links (attenuation by length, connectors, splices) against the transceiver budget with a safety margin, and PoE demand and ports against each switch. Values declared with their source. Still open: the base standards the owner chose (TIA-568, TIA-569, TIA-606, IEEE 802.3) are not in the library, so no channel limit, PoE class or cabling length is taken from them; copper channels, raceway fill, outlet layout. | First calculation of the discipline. | `src/telecommunicationsharness/modules/link_budget/` | 1 | in progress |
