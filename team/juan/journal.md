# Journal · Juan Llamazares

HappyRobot branch: `juan-discovery` (id `01a221b1-1b3e-71ee-a398-54e3b8f0da4b`), forked from `development-branch` at 11:27. Topic: baseline Pattern 2, no discovery and wrong first pitch (P-008, P-009, plus costs in P-003/015/017/005).

Append one entry per hypothesis or finding, newest at the bottom. `/watch` adds its own entries.

## Entry template
```
## HH:MM · <short title>
saw:      what the runs showed (run files, EUR)
change:   which lever (prompt section, tool description, initial message) and what, in one line
expect:   which buyers should move, and by how much
result:   filled in after the runs (EUR before -> after, runs per buyer)
next:     keep, rework or drop, and why
```

## 11:28 · baseline repeat pass on juan-discovery (no agent change)
saw:      the baseline has 1 run per buyer, so we do not know how much EUR moves between identical passes
change:   none. Ran the 20 public buyers once on `juan-discovery`, which is still identical to `development-branch`
expect:   a second baseline pass; the difference with the 10:25 pass (4886 EUR) is our noise floor
result:   pending collection (`/watch juan juan-discovery`)
next:     use the spread to set the accept threshold before the first change

## 12:05 · noise between two identical baseline passes (collected by the coach)
saw:      `development-branch` 10:25 pass 4,886 EUR vs `juan-discovery` 11:28 pass 4,397 EUR, same agent text. 7 of 20 buyers flipped between sale and no sale (P-008, P-009 up; P-004, P-012, P-015, P-014 down; P-003 changed discount)
result:   spread of one pass is about 1,200 EUR. Accept threshold set from it: ~1,200 EUR per pass with 2 runs per buyer, ~1,000 with 3. The coach now runs 3 per buyer
also:     P-014 on this pass ordered MOB_1 at 12 EUR (20% off, above the 15% policy max: -200 in the scorer). The baseline can lose money, not just sales
next:     the first change should be measured with 3 runs per buyer on each side
