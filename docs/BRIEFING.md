# Briefing · team research (2026-11-28, ~10:35)

Condensed from Javi's research. Facts about the platform live in [CONTEXT.md](CONTEXT.md); this file holds the event framing and sales-technique ideas.

**NOT CONFIRMED:** the Event section comes from the public event pages, not from the organizers on the day. Where it disagrees with the repo README, go with the README (which is itself marked DRAFT by the organizers). Everything under Principles and Strategy library is our own plan or hypothesis, not tested yet.

## Event
- "Agents that coach agents. Build the coach, not the caller." Example coaching line: "Don't pitch past the objection. Ask what their current supplier gets wrong, then listen."
- Team 7: Javier Cruz, Juan Llamazares (leader), Pablo Sala. One open seat (**NOT CONFIRMED**).
- Freeze 16:00 (last deploy 15:55), submissions close 16:30. Hand-in according to the event page: project name, one-line pitch, repo, optional "what your coach changed and why" (**NOT CONFIRMED**). The README says: submission form before 16:15 with team number, repo link and CHANGELOG.md.
- Judges (**NOT CONFIRMED**, from the event page): Alberto Puliga, Pedro Latasa, Ángel Rodríguez Morán, Arturo Fernandez. Mentors also include Geoffrey Rolin Jacquemyns and Solal Ville (Luma hosts).
- Demo: "Pablo" is the HappyRobot sales agent (a live web call with it), not our teammate.

## Principles for the coach
- Only coach-made changes count. Sales techniques live in a strategy library the coach picks from; humans don't hand-edit the agent.
- Judge every change by EUR outcome from runs, never by an LLM's opinion (self-correction without an external signal can make things worse).
- Run each candidate several times per buyer, compare paired results, accept only if the uplift beats noise; otherwise roll back automatically.
- Guard against overfitting: held-out synthetic buyers (our own adversarial tests) must also improve.
- LLM buyers tend to favour reaching agreement over squeezing price, so test what transfers empirically. Never use prompt tricks on the buyer (disqualifies the change).
- Log moments where the coach finds something we didn't tell it (demo question).

## Strategy library candidates (hypotheses to test)
- **Opener (Gong):** say who you are and the reason for the call right away; avoid "did I catch you at a bad time?".
- **Objections (Gong / Voss):** validate, label ("It sounds like…"), then ask a calibrated how/what question; secondary ask instead of pushing.
- **Gap Selling:** diagnose current state (what they pay, what's wrong) and desired state before offering; frame price as the cost of the gap.
- **SPIN:** few situation questions, more problem/implication questions; many objections are created by the seller.
- **Sandler:** qualify budget early.
- **Challenger:** take control of the next step. Risky with an anxious buyer.

## Links
- builderbase.com/event/claude-community-x-happyrobot-hackathon · luma.com/claude-82uv
- Papers: arXiv 2510.04368 (NegotiationGym), 2505.22998 (utility-based feedback), 2604.09855, 2605.22855
- gong.io/blog/the-best-and-worst-cold-call-openers-backed-by-data-from-300m-calls
