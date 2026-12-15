"""Plugin facade of the fibre and PoE budgets."""
from pathlib import Path

from telecommunicationsharness.contracts.envelope import Output
from telecommunicationsharness.core import language
from telecommunicationsharness.core.formatting import compact
from telecommunicationsharness.core.module import Module
from telecommunicationsharness.core.storage import read_json
from telecommunicationsharness.modules.link_budget import domain, parameters

HERE = Path(__file__).parent


def words():
    return read_json(HERE / f"words.{language.current()}.json")


def _n(value, digits=2):
    return compact(round(value, digits))


class LinkBudgetModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        links = tuple((l, domain.link(l.length_m, p.fibres[l.fibre], l.connectors, p.connector_db, l.splices, p.splice_db,
                                      *p.transceivers[l.transceiver], p.safety_db)) for l in p.links)
        switches = tuple((tag, budget, ports, domain.switch(budget, ports, [d.power_w for d in p.devices if d.switch == tag]))
                         for tag, (budget, ports) in p.switches.items())
        return links, switches

    def outputs(self, p, r):
        links, switches = r
        return [Output("telecom.fibre_links", [dict(tag=l.tag, loss_db=round(x.loss_db, 2), budget_db=round(x.budget_db, 2),
                                                    margin_db=round(x.margin_db, 2), ok=x.margin_db >= 0) for l, x in links], "-"),
                Output("telecom.poe_budget", [dict(switch=t, demand_w=round(x.demand_w, 1), budget_w=b, ports_used=x.ports_used, ports=n,
                                                   ok=x.power_ok and x.ports_ok) for t, b, n, x in switches], "-")]

    def _problems(self, r, w):
        links, switches = r
        found = [w["matters"]["link"].format(tag=l.tag, margin=_n(x.margin_db)) for l, x in links if x.margin_db < 0]
        found += [w["matters"]["power"].format(tag=t, demand=_n(x.demand_w, 1), budget=_n(b, 1)) for t, b, n, x in switches if not x.power_ok]
        found += [w["matters"]["ports"].format(tag=t, used=x.ports_used, ports=n) for t, b, n, x in switches if not x.ports_ok]
        return found

    def markers(self, p, r):
        w, (links, switches) = words(), r
        table = [w["link_header"], "|---|---|---|---|---|---|---|---|"]
        table += [f"| {l.tag} | {l.fibre} · {l.transceiver} | {_n(l.length_m, 0)} | {l.connectors} / {l.splices} | {_n(x.loss_db)} | "
                  f"{_n(x.budget_db)} | {_n(x.margin_db)} | {w['ok' if x.margin_db >= 0 else 'fail']} |" for l, x in links]
        poe = [w["poe_header"], "|---|---|---|---|---|"]
        poe += [f"| {t} | {_n(x.demand_w, 1)} / {_n(b, 1)} | {x.ports_used} / {n} | {_n(b - x.demand_w, 1)} | "
                f"{w['ok' if x.power_ok and x.ports_ok else 'fail']} |" for t, b, n, x in switches]
        matters = self._problems(r, w)
        return {"LINKS": str(len(links)), "SWITCHES": str(len(switches)), "CONNECTOR": _n(p.connector_db), "SPLICE": _n(p.splice_db),
                "SAFETY": _n(p.safety_db), "LOSSES_SOURCE": p.losses_source, "FIBRES_SOURCE": p.sources["fibres"],
                "TRANSCEIVERS_SOURCE": p.sources["transceivers"], "SWITCHES_SOURCE": p.sources["switches"],
                "LINK_TABLE": "\n".join(table), "POE_TABLE": "\n".join(poe),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in matters) or w["no_matters"]}

    def serialize(self, p, r):
        links, switches = r
        return dict(links=[dict(tag=l.tag, margin_db=x.margin_db) for l, x in links],
                    switches=[dict(tag=t, demand_w=x.demand_w) for t, b, n, x in switches])

    def blockers(self, p, r):
        return self._problems(r, words())
