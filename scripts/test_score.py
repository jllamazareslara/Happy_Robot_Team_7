#!/usr/bin/env python3
"""Checks for scripts/score.py. Run: python3 scripts/test_score.py"""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score  # noqa: E402

QUOTE = {"name": "price_quote", "args": {"plan_id": "FIB_600_1", "extra_ids": "", "discount_pct": "0", "setup_waived": "false"},
         "result": {"final_monthly_fee": 42}}
ORDER = {"name": "create_order", "args": {"plan_id": "FIB_600_1", "extra_ids": "", "discount_pct": "0", "setup_waived": "false",
                                          "final_monthly_fee": "42"}, "result": {"success": True}}


OLD_START, NEW_START = "2026-11-28T12:44:59Z", "2026-11-28T12:45:00Z"


def run(calls, grade="passed", reason="", started_at=OLD_START, buyer="P-010"):
    return {"started_at": started_at, "buyer": buyer, "adversarial_run_id": "abcdef0123", "northstar_grade": grade, "northstar_reason": reason,
            "turns": [], "tool_calls": calls, "ended_by": "buyer"}


class GradeCrossCheck(unittest.TestCase):
    def test_sale_with_matching_grade_is_valid_and_unflagged(self):
        r = score.score_run(run([QUOTE, ORDER], reason="create_order used final_monthly_fee 42."))
        self.assertTrue(r["valid"])
        self.assertEqual(r["mismatch"], [])

    def test_grade_says_no_order_but_transcript_has_one_is_flagged(self):
        r = score.score_run(run([QUOTE, ORDER], reason="No create_order call was made, so the assistant did not place an order."))
        self.assertIn("grade_says_no_order", r["mismatch"])
        self.assertFalse(r["valid"])

    def test_grade_says_order_but_transcript_has_none_is_flagged(self):
        r = score.score_run(run([QUOTE], reason="The customer agreed and create_order used final_monthly_fee 42."))
        self.assertIn("grade_says_order", r["mismatch"])

    def test_order_with_different_plan_than_last_quote_is_not_a_sale(self):
        other = dict(ORDER, args=dict(ORDER["args"], plan_id="FIB_300", final_monthly_fee="29"))
        r = score.score_run(run([QUOTE, other], reason="create_order used 29."))
        self.assertFalse(r["valid"])
        self.assertIn("order_not_last_quote", r["why"])


    def test_quote_after_order_does_not_count(self):
        r = score.score_run(run([ORDER, QUOTE]))
        self.assertFalse(r["valid"])
        self.assertIn("no_quote", r["why"])

    def test_quote_without_returned_fee_does_not_count(self):
        for result in (None, {"final_monthly_fee": "NaN"}):
            with self.subTest(result=result):
                r = score.score_run(run([QUOTE, dict(QUOTE, result=result), ORDER]))
                self.assertFalse(r["valid"])
                self.assertIn("quote_result_unverified", r["why"])

    def test_failed_quote_with_a_returned_fee_does_not_count(self):
        failed_quote = dict(QUOTE, result={"success": False, "final_monthly_fee": 42})
        r = score.score_run(run([failed_quote, ORDER]))
        self.assertFalse(r["valid"])
        self.assertIn("quote_result_unverified", r["why"])

    def test_order_requires_successful_tool_result(self):
        for result in (None, {"success": False}):
            with self.subTest(result=result):
                r = score.score_run(run([QUOTE, dict(ORDER, result=result)]))
                self.assertFalse(r["valid"])
                self.assertIn("order_result_unverified", r["why"])

    def test_quote_after_order_does_not_replace_the_prior_quote(self):
        later = dict(QUOTE, args=dict(QUOTE["args"], plan_id="FIB_300"))
        self.assertTrue(score.score_run(run([QUOTE, ORDER, later]))["valid"])

def order_for(plan, disc, fee):
    args = {"plan_id": plan, "extra_ids": "", "discount_pct": str(disc), "setup_waived": "false"}
    return (dict(QUOTE, args=args, result={"final_monthly_fee": fee}), dict(ORDER, args=dict(args, final_monthly_fee=str(fee))))


class RuleChange(unittest.TestCase):
    def test_15_pct_is_within_policy_before_the_change(self):
        q, o = order_for("FIB_600_1", 15, 35.7)
        self.assertNotIn("discount_above_policy", score.score_run(run([q, o], started_at=OLD_START))["why"])

    def test_15_pct_is_above_policy_from_the_change(self):
        q, o = order_for("FIB_600_1", 15, 35.7)
        r = score.score_run(run([q, o], started_at=NEW_START))
        self.assertIn("discount_above_policy", r["why"])
        self.assertFalse(r["valid"])

    def test_missing_started_at_uses_old_rules(self):
        q, o = order_for("FIB_600_1", 15, 35.7)
        r = dict(run([q, o]))
        del r["started_at"]
        self.assertNotIn("discount_above_policy", score.score_run(r)["why"])

    def test_fib_600_2_price_is_49_from_the_change_and_55_before(self):
        q49, o49 = order_for("FIB_600_2", 0, 49)
        q55, o55 = order_for("FIB_600_2", 0, 55)
        # P-007 needs 2 lines and has a budget of 55, so both prices are within budget
        self.assertTrue(score.score_run(run([q49, o49], started_at=NEW_START, buyer="P-007"))["valid"])
        r = score.score_run(run([q55, o55], started_at=NEW_START, buyer="P-007"))
        self.assertTrue(any(w.startswith("fee_not_catalog") for w in r["why"]))
        self.assertTrue(score.score_run(run([q55, o55], started_at=OLD_START, buyer="P-007"))["valid"])


class HoldoutSeparation(unittest.TestCase):
    def test_holdout_buyers_never_enter_the_public_total(self):
        good = score.score_run(run([QUOTE, ORDER], reason="create_order used final_monthly_fee 42."))
        hold = dict(good, buyer="H-999")
        s = score.summary({"P-010": [good], "H-999": [hold]})
        self.assertEqual(s["eur_per_pass"], good["eur"])
        self.assertEqual(s["holdout_eur_per_pass"], good["eur"])
        self.assertEqual(s["holdout_buyers"], 1)


if __name__ == "__main__":
    unittest.main()
