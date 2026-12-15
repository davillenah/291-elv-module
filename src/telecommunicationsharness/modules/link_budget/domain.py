"""Fibre link loss against the transceiver budget, and PoE demand against the switch budget. Pure."""
from dataclasses import dataclass


@dataclass(frozen=True)
class LinkResult:
    loss_db: float
    budget_db: float
    margin_db: float  # budget minus loss minus the declared safety margin; negative fails


@dataclass(frozen=True)
class SwitchResult:
    demand_w: float
    ports_used: int
    power_ok: bool
    ports_ok: bool


def link(length_m, attenuation_db_km, connectors, connector_db, splices, splice_db, tx_min_dbm, rx_sensitivity_dbm, safety_db):
    loss = length_m / 1000 * attenuation_db_km + connectors * connector_db + splices * splice_db
    budget = tx_min_dbm - rx_sensitivity_dbm
    return LinkResult(loss, budget, budget - loss - safety_db)


def switch(budget_w, ports, powers_w):
    demand = sum(powers_w)
    return SwitchResult(demand, len(powers_w), demand <= budget_w, len(powers_w) <= ports)
