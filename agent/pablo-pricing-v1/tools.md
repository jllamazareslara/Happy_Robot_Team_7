<!-- snapshot of commit 01a221bf-de54-7cb6-b74c-17c3b1728e0f (v1). Changed: price_quote and create_order descriptions. Parameters unchanged. Baseline (01a21e9c-5b81) descriptions: price_quote "Gets the final price for a plan, applying the available discount."; create_order "Registers a new customer." -->
## price_quote (01a21e9c-5a29-7c7f-bf82-a0e066430ba1)
Returns the exact monthly price (final_monthly_fee) and the one-time setup fee due (setup_fee_due) for one plan plus optional extras. This is the only source of prices you may say to the customer.

When to call it:
- Before you say any price to the customer, every time.
- Again whenever the plan, the extras, the discount or the setup choice changes. The order must match the most recent quote.

How to fill it:
- discount_pct: ALWAYS send it explicitly. Send "0" unless a discount is needed to close. If you leave it empty the tool applies the maximum discount (15%) automatically, which gives money away. Only allowed values: 0, 5, 10, 15. Use the smallest step that brings the price within the monthly amount the customer told you they can pay, and only after you have checked that no cheaper plan covers everything they need. Never above 15.
- setup_waived: send "false" by default. Send "true" only when the plan has a setup fee and that fee is the customer's stated reason for not buying.
- extra_ids: only extras the customer actually needs, comma separated, or empty.

Say the result in plain words: the monthly price, and the setup fee if one is due.

Params: plan_id (required), extra_ids, discount_pct, setup_waived.

## create_order (01a21e9c-5a29-7c7f-bf82-a0dfeac2dfdd)
Places the customer's order. Call it exactly once per call, and only when all of these are true:
- You called price_quote for this exact plan, extras, discount and setup choice, and told the customer that price.
- The customer then clearly said yes to that price (for example "yes, go ahead", "sign me up"). Interest, a question or "sounds good, but..." is not a yes: answer first, then ask for the decision again.

Fill it with the same plan_id, extra_ids, discount_pct and setup_waived you sent in the last price_quote, and final_monthly_fee equal to the final_monthly_fee that quote returned. If anything changed after that quote, call price_quote again and get a new yes first.

Never call it a second time in the same call, not even to correct something. After it succeeds, confirm the plan and monthly price in one sentence, thank the customer and end the call.

Params: plan_id (req), extra_ids, discount_pct (req), setup_waived (req), final_monthly_fee (req).
