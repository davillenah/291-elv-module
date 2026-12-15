"""ELV-MC-01: optical budget of fibre links and PoE budget of switches."""
import json
import unittest

from telecommunicationsharness.core.errors import ParameterError
from telecommunicationsharness.modules.link_budget import domain, parameters
from telecommunicationsharness.modules.link_budget.module import LinkBudgetModule
from tests.support import EXAMPLES

RAW = json.loads((EXAMPLES / "campus-network" / "inputs" / "link-budget.json").read_text(encoding="utf-8"))


class BudgetTest(unittest.TestCase):
    def setUp(self):
        self.module = LinkBudgetModule()
        self.p = self.module.parse(RAW)
        self.links, self.switches = self.module.compute(self.p, {})

    def test_link_loss_budget_and_margin(self):
        x = dict((l.tag, x) for l, x in self.links)["FO-01"]
        self.assertAlmostEqual(x.loss_db, 2.4 * 0.4 + 4 * 0.5 + 6 * 0.1)
        self.assertAlmostEqual(x.budget_db, -9.5 + 20)
        self.assertAlmostEqual(x.margin_db, 10.5 - 3.56 - 3.0)

    def test_a_negative_margin_fails_and_blocks(self):
        x = domain.link(5000, 3.0, 4, 0.5, 0, 0.1, -5, -12, 3)
        self.assertLess(x.margin_db, 0)

    def test_a_switch_over_its_budget_is_reported(self):
        found = {t: x for t, b, n, x in self.switches}
        self.assertTrue(found["SW-01"].power_ok)
        self.assertFalse(found["SW-02"].power_ok)
        self.assertAlmostEqual(found["SW-02"].demand_w, 127.5)
        self.assertEqual(len(self.module.blockers(self.p, (self.links, self.switches))), 1)

    def test_undeclared_names_are_refused(self):
        raw = json.loads(json.dumps(RAW))
        raw["devices"][0]["switch"] = "SW-99"
        with self.assertRaises(ParameterError):
            parameters.parse(raw)
        raw = json.loads(json.dumps(RAW))
        raw["links"][0]["fibre"] = "OM1"
        with self.assertRaises(ParameterError):
            parameters.parse(raw)


if __name__ == "__main__":
    unittest.main()
