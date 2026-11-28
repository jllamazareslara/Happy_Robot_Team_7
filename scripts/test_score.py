#!/usr/bin/env python3
"""Checks for scripts/score.py. Run: python3 scripts/test_score.py"""
import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score  # noqa: E402

QUOTE = {"name": "price_quote", "args": {"plan_id": "FIB_600_1", "extra_ids": "", "discount_pct": "0", "setup_waived": "false"},
         "result": {"final_monthly_fee": 42}}
ORDER = {"name": "create_order", "args": {"plan_id": "FIB_600_1", "extra_ids": "", "discount_pct": "0", "setup_waived": "false",
                                          "final_monthly_fee": "42"}, "result": {"success": True}}


def run(calls, grade="passed", reason=""):
    return {"buyer": "P-010", "adversarial_run_id": "abcdef0123", "northstar_grade": grade, "northstar_reason": reason,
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
