Source: HappyRobot UI, read-only browser copy at 14:10 CET (team/javier/browser-dump-1410.md).

--- TOOL: get_catalog ---
DESCRIPTION: Look up Nimbus plans and extras before recommending an option. Use the catalog to select a plan and any extras that cover the customer’s stated needs. Use price_quote for the actual offer price.
PARAMETERS: none
MESSAGE: none
--- TOOL: price_quote ---
DESCRIPTION: Quote before stating a price, and requote any change. Always pass discount_pct explicitly. Use 0 by default, or the smallest policy step (5 or 10) that closes a stated monthly gap. Never more than 10. Set setup_waived only to resolve a setup charge objection. Use the returned monthly fee and setup fee.
PARAMETERS:
plan_id | Plan id from the catalog | required
extra_ids | Comma-separated extra ids, or empty | optional
discount_pct | Discount percentage to apply | optional
setup_waived | true if the setup fee is waived | optional
MESSAGE: none
--- TOOL: create_order ---
DESCRIPTION: Call exactly once, only after the customer explicitly authorizes the order at the current quoted terms. Copy the plan, extras, discount, setup waiver and final_monthly_fee from the latest quote. If the terms change, requote and get fresh consent before ordering.
PARAMETERS:
plan_id | Plan id | required
extra_ids | Comma-separated extra ids, or empty | optional
discount_pct | Discount percentage | required
setup_waived | true if the setup fee is waived | required
final_monthly_fee | Final monthly fee told to the customer | required
MESSAGE: none
