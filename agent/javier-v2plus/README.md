# javier-v2plus (HappyRobot branch, head 01a22219-b7ac)
Forked from `javier` so the held-out tests exist on it. Content is Pablo's deployed v2 (prompt, price_quote and create_order descriptions) with our offer-selection section added in Phase 1:
- Replaced "don't waste time with questions, present the best plan" with: turns of three short sentences or fewer, use what they said, ask the most useful missing question, ask budget if price is uncertain.
- New "Choosing the offer" section: compare base plans plus necessary extras from get_catalog, rule out plans missing a minimum or including a ruled-out service, count included lines/data before extras, quote the lowest list-price option that fits, no mesh over the stated budget.
Opening message is `javier`'s, not v2's.
