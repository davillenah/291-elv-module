"""Inputs of the budgets: fibre types, losses, transceivers and links; switches and powered devices."""
from dataclasses import dataclass

from telecommunicationsharness.core.errors import ParameterError
from telecommunicationsharness.core.parameters import ParameterReader


@dataclass(frozen=True)
class Link:
    tag: str
    fibre: str
    transceiver: str
    length_m: float
    connectors: int
    splices: int


@dataclass(frozen=True)
class Device:
    tag: str
    switch: str
    power_w: float


@dataclass(frozen=True)
class Parameters:
    fibres: dict  # name -> attenuation dB/km
    transceivers: dict  # name -> (minimum launch power dBm, receiver sensitivity dBm)
    connector_db: float
    splice_db: float
    safety_db: float
    losses_source: str
    links: tuple
    switches: dict  # tag -> (PoE budget W, PoE ports)
    devices: tuple
    sources: dict  # what each family of values comes from


def _unique(items, what):
    tags = [i.tag for i in items]
    if len(set(tags)) != len(tags):
        raise ParameterError(f"link-budget.{what}: each item needs its own tag")
    return items


def parse(raw):
    root = ParameterReader(raw, "link-budget")
    fib, trx, loss, sw = root.section("fibres"), root.section("transceivers"), root.section("losses"), root.section("switches")
    fibres = {f.text("name"): f.number("attenuation_db_km", 0.01, 10) for f in fib.items("types")}
    transceivers = {t.text("name"): (t.number("tx_min_dbm", -40, 20), t.number("rx_sensitivity_dbm", -60, 10)) for t in trx.items("types")}
    links = _unique(tuple(Link(x.text("tag"), x.text("fibre"), x.text("transceiver"), x.number("length_m", 0.1, 200000),
                               x.integer("connectors", 0, 100), x.integer("splices", 0, 1000)) for x in root.items("links")), "links")
    for l in links:
        if l.fibre not in fibres or l.transceiver not in transceivers:
            raise ParameterError(f"link-budget.links: {l.tag} names a fibre or a transceiver that is not declared")
    switches = {s.text("tag"): (s.number("poe_budget_w", 0), s.integer("poe_ports", 0, 1000)) for s in sw.items("items")}
    devices = _unique(tuple(Device(d.text("tag"), d.text("switch"), d.number("power_w", 0, 200)) for d in root.items("devices")), "devices")
    unknown = sorted({d.switch for d in devices} - set(switches))
    if unknown:
        raise ParameterError(f"link-budget.devices: switch {unknown[0]} is not declared")
    sources = {"fibres": fib.text("source"), "transceivers": trx.text("source"), "switches": sw.text("source")}
    return Parameters(fibres, transceivers, loss.number("connector_db", 0, 5), loss.number("splice_db", 0, 5),
                      loss.number("safety_margin_db", 0, 20), loss.text("source"), links, switches, devices, sources)
