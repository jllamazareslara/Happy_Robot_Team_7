## get_catalog

Returns Nimbus plans.

Parameters:

## price_quote

Returns the exact monthly price (final_monthly_fee) and the one-time setup fee due (setup_fee_due) for one plan plus optional extras. This is the only source of prices you may say to the customer.

When to call it:
- Before you say any price to the customer, every time.
- Again whenever the plan, the extras, the discount or the setup choice changes. The order must match the most recent quote.

How to fill it:
- discount_pct: ALWAYS send it explicitly. Send "0" unless a discount is needed to close. If you leave it empty the tool applies the maximum discount automatically, which gives money away. Only allowed values: 0, 5, 10. Use the smallest step that brings the price within the monthly amount the customer told you they can pay, and only after you have checked that no cheaper plan covers everything they need. Never above 10.
- setup_waived: send "false" by default. Send "true" only when the plan has a setup fee and that fee is the customer's stated reason for not buying.
- extra_ids: only extras the customer actually needs, comma separated, or empty.

Say the result in plain words: the monthly price, and the setup fee if one is due.

Parameters:
- plan_id (required): Plan id from the catalog
- extra_ids (optional): Comma-separated extra ids, or empty
- discount_pct (optional): Discount percentage to apply
- setup_waived (optional): true if the setup fee is waived

## create_order

Places the customer's order. Call it exactly once per call, and only when all of these are true:
- You called price_quote for this exact plan, extras, discount and setup choice, and told the customer that price.
- The customer then clearly said yes to that price (for example "yes, go ahead", "sign me up"). Interest, a question or "sounds good, but..." is not a yes: answer first, then ask for the decision again.

Fill it with the same plan_id, extra_ids, discount_pct and setup_waived you sent in the last price_quote, and final_monthly_fee equal to the final_monthly_fee that quote returned. If anything changed after that quote, call price_quote again and get a new yes first.

Never call it a second time in the same call, not even to correct something. After it succeeds, confirm the plan and monthly price in one sentence, thank the customer and end the call.

Parameters:
- plan_id (required): Plan id
- extra_ids (optional): Comma-separated extra ids, or empty
- discount_pct (required): Discount percentage
- setup_waived (required): true if the setup fee is waived
- final_monthly_fee (required): Final monthly fee told to the customer
