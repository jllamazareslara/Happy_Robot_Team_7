# javier-facts-tool · ready to apply

Branch `javier-facts-tool` (01a22230-959d-794d-836f-23c2ee35aacb), forked from `javier-hotfix-10pct` (= deployed 01a2222e-fe13). No edits yet.

Hypothesis: the biggest loss pattern is Pablo ending the call when he can't confirm a fact (commitment, install time, fees, portability). A read-only tool over `company_docs` lets him answer instead. Allowed by the 13:45 rule update (new things only as tools; the 3 original tools untouched).

## Step 1 · tool under the Prompt node (01a21e9c-5a29-7c7f-bf82-a0da31f74cde)
- name: `get_company_facts`, no parameters, messageType none, sync
- description: "Look up Nimbus company facts (installation time, commitment, setup fee, portability, how long a discount lasts, other fees, what we sell, objection answers, what not to do) whenever the customer asks something about Nimbus that is not a plan or price, before saying you can't confirm it. Answer only from what it returns; if the answer is not there, say so once and return to the offer."

## Step 2 · child action "Read company facts": Twin "Query Twin with SQL" (event 7cd1c085-aedf-4ccc-94d4-a3f2011e982a), same as `Read catalog`
- sql: `SELECT json_agg(d) AS facts FROM company_docs d`
- maxRows 10, environment production
- make the tool result visible to the agent (same as get_catalog)

## Step 3 · one prompt line (Discover/objections section)
"If the customer asks about installation, commitment, fees, portability or what happens after a discount, call get_company_facts and answer in one sentence from it, then ask for the decision. Never end the call because you couldn't confirm something you can look up."

## Check
public 20 x2 + held-out x2 on this branch, scored with `scripts/score.py` (time-aware). Keep only if above noise (~1,000 EUR/pass) vs the deployed hotfix with zero discounts above 10. Deadline to decide: 15:20; last deploy 15:55.
