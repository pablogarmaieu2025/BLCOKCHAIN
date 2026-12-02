# TALK economics (proposed V2 parameters)

TALK is an application reward and access token, not a stablecoin, investment,
legal entitlement to a ticket, or native gas asset. Genesis issuance is zero.
Only the configured check-in contract initially has the mint role, and the
admin can alter role assignments. Each event has capacity, expiry, scoped gates
and a reward between 1 and 1,000. Lifetime issuance is capped at 1,000,000 TALK;
burns do not replenish the issuance budget. Demo reward: 100, perk cost: 200.

Supply identity: S(t+1) = S(t) + sum of event rewards - sum of redemption costs.
Transfers and same-subject recovery conserve supply. Lifetime minted is separately
observable. Participation reputation is nontransferable and survives recovery.
TALK transfers require active sender and recipient; transfers can create informal
markets and weaken personal attendance incentives. Retained for prototype
compatibility; the team should decide whether to disable them.

Example monthly scenario: 500 students x 4 eligible events x 100 = 200,000 issued.
200 redemptions x 200 = 40,000 burned. Net growth 160,000. At that pace the
lifetime issuance budget is exhausted after five months, even if burns occur.
This cap is an illustrative design decision, not a requirement or sustainable
long-term monetary policy. A production program would budget rewards against
available perks, measured demand and cohort fairness, and revisit the cap through
explicit governance. No speculative market or DEX is necessary.

Success metrics: legitimate participation uplift vs baseline, redemption rate,
repeat usage after rewards decline, inventory utilization and cost per incremental
participant. Token scarcity is not proof of product-market fit.

## Current executable parameters — discussion brief for Luis and Carlos

These are the existing code settings, not an agreed economic policy. The
team should return a decision on each item before changing the implementation.

| Parameter | Current implementation |
|---|---|
| Initial supply | 0 TALK |
| Lifetime cumulative issuance cap | 1,000,000 TALK; burns do not replenish it |
| Standard seeded event reward | 100 TALK; organizer can configure 1–1,000 per eligible participant |
| Default demo event capacity / lifetime | 100 participants / 24 hours; capacity ceiling 1,000 |
| Duplicate check-in | No additional reward for the same subject/event |
| Reputation | +1 per check-in, nontransferable |
| TALK transfers | Between active pass holders |
| Redemption | Full price burned; at most one claim per subject per perk ID |

### Seeded UI catalogue (illustrative, not committed partner benefits)

| Perk | Price (TALK) | Inventory | Maximum possible burns (TALK) |
|---|---:|---:|---:|
| Priority talks ticket | 200 | 50 | 10,000 |
| Campus café coffee | 50 | 200 | 10,000 |
| Study room booking | 100 | 30 | 3,000 |
| Limited-edition hoodie | 300 | 20 | 6,000 |
| Total | — | 300 | 29,000 |

Source: contracts/StudentPass.sol, contracts/CampusToken.sol,
contracts/EventCheckIn.sol, contracts/Perks.sol, gateway/chain.py,
gateway/demo_campus.py and ui/catalog.py. The catalogue above is the UI's
seeded inventory, not monthly recurring capacity, and it can be edited via
new perk IDs. No campus supplier agreements have been established.

### Economic stress test and decisions

Illustrative scenario: 1,000 active students × 4 rewarded events/month × 100
TALK = 400,000 TALK issued/month, if eligible capacity permits. At a constant
unconstrained issuance rate, the 1m cumulative budget would last 2.5 months;
in practice the cap blocks further minting. Even selling out the entire seeded
catalogue burns at most 29,000 TALK, leaving 371,000 outstanding from the first
month's issuance if starting from zero and all those claims are funded. Do not
assume that this inventory automatically resets monthly.

Decide: (1) pilot size and period, (2) issuance cap and how a program continues
after exhaustion, (3) reward schedule and abuse prevention, (4) benefit suppliers
and their actual costs, (5) recurring perk budget, prices and redemption rules,
(6) transferability and fairness, (7) why a shared ledger and token outperform
ordinary points for the proposed multi-organizer setting. Provide a base case
and sensitivity scenario, separating assumptions from observed evidence.
Use S(t+1)=S(t)+M(t)-B(t), M(t) cumulative <= cap and feasible burns bounded by
available balances and inventory. No speculative token price or fiat backing
is assumed. No contract or UI settings have been changed by this brief.
