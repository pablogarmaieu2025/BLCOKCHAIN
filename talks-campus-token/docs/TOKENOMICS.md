# TALK tokenomics — prototype and proposed pilot policy

**Contributors:** Luis and Carlos, based on their 12-page `TALK_Tokenomics.pdf`
(received 2 December 2026), consolidated with the existing V2.1 decision brief
and checked against the current contracts. AI-assisted Markdown adaptation and
consistency review. The PDF remains the group's source submission; this document
is the repository's reconciled explanation, not a verbatim transcription.

## 1. Purpose and economic cycle

TALK is a closed-loop utility reward and access token. Students are rewarded
for eligible campus participation and redeem tokens for optional benefits. It
is not an investment, stablecoin, native gas asset, promise of fiat conversion,
or legal entitlement to a real ticket. Students should not have to buy TALK.

Participation -> synthetic Veil authentication and eligibility -> authorized
event check-in -> issuance -> redemption -> full-price burn -> measurement
and adjustment. The gate is a trusted oracle: the system cannot prove physical
attendance. Student Pass establishes wallet eligibility, not human uniqueness
without a trusted registrar. The contract prevents a second reward for the
same registered subject and event, including after wallet recovery.

## 2. Current implementation vs policy proposals

| Parameter | Executable release | Proposed pilot policy / qualification |
|---|---|---|
| Initial supply | 0 TALK | Retain |
| Lifetime cumulative issuance ceiling | 1,000,000 TALK | Retain for prototype; choose continuation policy before real launch |
| Burn replenishes mint budget | No | No under fixed-lifetime policy |
| Standard seeded reward | 100 TALK | Retain as starting point |
| Configurable event reward | 1–1,000 TALK per eligible participant | Production tiers and budget need validation |
| Event capacity / duration | Default 100 / 24h; maximum capacity 1,000 | Organizers configure per event |
| Duplicate check-in | No additional reward per subject/event | Retain |
| Daily subject earning cap | Not implemented | 200 TALK (two standard events) |
| Monthly subject earning cap | Not implemented | 600 TALK (six standard events) |
| Transfers | Active pass holder to active pass holder | Luis/Carlos recommend non-transferable rewards |
| Reputation | +1 per check-in, non-transferable, survives recovery | Keep separate from redeemable TALK |
| Redemption | Entire price burned; at most one claim per subject/perk ID | Retain, review fairness and supplier capacity |
| Governance | Role-based admin, initially one admin signing account | Proposed 2-of-3 multisig, monitoring and possible timelock |

Sources: `contracts/StudentPass.sol`, `contracts/CampusToken.sol`,
`contracts/EventCheckIn.sol`, `contracts/Perks.sol`, `gateway/chain.py`,
`gateway/demo_campus.py`, `ui/catalog.py`. PDF pp. 2–3, 6–9, 12.

**Do not present the proposed daily/monthly caps, non-transferability, an
annual issuance cap, allocation buckets, or multisig as implemented.** The
source PDF explicitly lists transfers as enabled in its current-parameters
table and describes earning caps as proposed/not established in code. The
annual cap is mentioned but no value is specified. Implementing any of these
policies requires a separate contract change, explicit semantics, and tests.
A per-subject earning cap must survive wallet replacement; define time windows
(e.g. UTC day/calendar month versus rolling period), behavior when a reward
would exceed the remaining allowance, and interaction with the 1–1,000 event
reward range (rewards over 200 cannot fit the proposed daily cap). Decide
whether nonrewarded attendance still increments reputation. Non-transferability
would block ordinary transfers and transferFrom while retaining authorized
same-subject recovery, minting and burning.

The earlier suggested allocation (PDF p. 3) is historical, not executable:
60% student rewards (600,000), 15% university partnerships (150,000),
10% community initiatives (100,000), 10% contingency (100,000),
5% operations (50,000). There are no pre-minted reserves, allocation buckets
or treasury distribution mechanisms in the current contracts.

## 3. Supply and sustainability

Let L(t) be cumulative minted TALK, B(t) cumulative burned, and S(t) outstanding
supply. Starting at zero, S(t)=L(t)-B(t); for a period with issuance m and burns b,
S(t+1)=S(t)+m-b. The lifetime mint constraint is L(t)<=1,000,000. Transfers and
authorized recovery conserve supply. Outstanding supply is not necessarily
spendable/circulating supply (e.g. revoked balances may be unavailable).

Burning reduces S but not L, so the mint budget eventually runs out even if all
tokens are burned. A fixed-lifetime pilot can end at exhaustion; continuing
requires a separately designed and governed replacement/reissuance policy.
The current cap is immutable in this contract. No controlled reissuance exists.
Burning does not itself generate demand or imply market-price appreciation.

### Illustrative scenarios (not measured demand)

| Assumption | Base case | Stress case |
|---|---:|---:|
| Participating students | 500 | 1,000 |
| Rewarded check-ins per student per month | 4 | 4 |
| Reward per check-in | 100 | 100 |
| Requested monthly issuance (TALK) | 200,000 | 400,000 |
| Maximum burns from the initial seeded catalogue | 29,000 | 29,000 |
| Outstanding after first month if all seeded perks redeemed and initial supply zero | 171,000 | 371,000 |
| Lifetime budget / requested monthly issuance | 5 months | 2.5 months |

Assume sufficient eligible event capacity, individual balances and uptake;
the 29,000 figure is an upper bound, not a demand forecast. The catalogue
does not reset automatically. At the stated constant unconstrained rate the
cap blocks further issuance when exhausted. The proposed 600 monthly individual
cap alone would permit up to 600,000 TALK/month for 1,000 students, subject to
other limits; it does not solve the aggregate budget or perk shortage. A
credible pilot needs a duration, participation and supplier assumptions,
recurring inventory budget and issuance policy. No real supplier agreement,
cost data or adoption measurement has been established.

## 4. Spending and token sinks

| Seeded UI benefit | Price (TALK) | Inventory | Maximum possible burns |
|---|---:|---:|---:|
| Priority talks ticket | 200 | 50 | 10,000 |
| Campus cafe coffee | 50 | 200 | 10,000 |
| Study-room booking | 100 | 30 | 3,000 |
| Limited-edition hoodie | 300 | 20 | 6,000 |
| Total | — | 300 | 29,000 |

These are demo offers, not confirmed campus partnerships or monthly supply.
Other benefits (workshops, networking, exclusive events) are proposed only
if suppliers and capacity are secured. Perks validates active pass, availability,
one claim per subject/perk ID and sufficient balance; a successful transaction
burns the full price and records the claim. Failure reverts all changes.
The organizer must deliver the off-chain benefit; a claim is not delivery.
Existing perk IDs cannot be reset; new inventory is modeled with new IDs.

## 5. Incentive alignment, fairness and farming

Offer varied activities accessible across schedules and needs. Keep essential
university services available independent of TALK; provide non-biometric
alternatives for any real pilot. Make rules visible and manage oversubscribed
perks fairly. Non-transferable rewards would better connect personal attendance
to redemption and reduce informal markets, at the cost of gifting and flexibility.
The current prototype retains transfers between active pass holders; reputation
is already non-transferable. No automatic reputation-to-token conversion exists.

Event expiry, capacity, reward bounds, event-scoped gates, subject-based
duplicate protection and lifetime issuance limit constrain abuse. They do
not prevent an authorized compromised gate from falsely attesting attendance,
nor prove unique humans without a trusted registrar. Proposed daily/monthly
earning limits can mitigate farming but do not replace these assumptions.

## 6. Funding, business model and network effects

| Stakeholder | Potential benefit |
|---|---|
| Students | Optional perks and recognition |
| University | Higher meaningful participation, community and measured outcomes |
| Clubs and societies | Visibility and potentially greater attendance |
| External partners | Brand visibility and student engagement, subject to agreements |

Potential funding sources: university engagement budget, sponsorships, external
partners, existing facilities. Organizations that benefit should fund perks;
students should not need to purchase TALK. Costs include gas, development and
maintenance, biometric infrastructure, security review/audits, staffing,
inventory and supplier provision. Test ETH is not a real-world cost estimate.
No revenue projections, confirmed funding or supplier commitments are claimed.

Potential flywheel: more active students -> more interested partners -> more
activities and benefits -> greater TALK utility -> more active students. This is
a network-effect hypothesis, not a guaranteed outcome. Bootstrap with a limited
pilot; compare against ordinary points. If IE is the sole trusted operator, a
database may be simpler and more private. Shared verifiable issuance and
redemption across independent organizers is the blockchain hypothesis to test.

## 7. Measurement and policy responses

| KPI | Definition / interpretation |
|---|---|
| Legitimate participation uplift | Compare to pre-programme or comparison baseline |
| Redemption rate | Define denominator: issued or outstanding TALK, over specified period |
| Period redemption ratio | b/m when m>0; may exceed 100% using older balances; undefined if m=0 |
| Repeat participation | Share returning for additional activities |
| Repeat usage after rewards decline | Distinguish durable engagement from farming |
| Inventory utilization | Redeemed inventory / available capacity |
| Cost per incremental participant | Programme cost / estimated additional attributable participants (if positive) |
| Outstanding and cumulative minted supply | Supply pressure and remaining mint budget |

If demand is low, reduce future rewards, improve affordable and accessible
benefits with actual supplier capacity, review pricing and variety. Do not
arbitrarily burn student balances. Target participation, student satisfaction
and efficient resource use rather than token-price appreciation.

## 8. Contract architecture, governance, privacy and limitations

- StudentPass: issuer-authorized eligibility and stable opaque subject key;
  one identity per verified student relies on the registrar.
- CampusToken: ERC-20 reward units; mint role initially granted to EventCheckIn;
  administrator can change roles. Lifetime cap is enforced in mint regardless
  of minter role. Active-pass transfers, role-restricted burning and
  same-subject recovery are implemented.
- EventCheckIn: organizer reward/capacity/expiry, gate authorization and
  one reward per subject/event; reputation increments on successful check-in.
- Perks: inventory, active credential, one claim per subject, atomic full burn.

Administrative trust remains: the prototype does not implement a multisig.
Luis/Carlos propose 2-of-3 governance involving university administration,
a student representative and an independent technical administrator. Review
role assignments, reward budgets, perk inventory and any future reissuance
through explicit policy, monitoring and possible timelock; a DAO is not required.

Raw biometric information stays off the EVM. Public wallet addresses, opaque
subject identifiers and transaction history can still reveal patterns.
Veil uses synthetic matching in one local process with a simulated credential
ledger, not proven real-world biometric privacy or accuracy. See
[THREAT_MODEL.md](THREAT_MODEL.md) and [VEIL_EXPLAINED.md](VEIL_EXPLAINED.md).

For production, test proposed earning limits at boundaries, recovery and direct
contract calls; ensure alternate privileged mint paths are included in the
threat model. Current tests validate the implemented rules only. Actual
supplier agreements, lawful biometric processing, adoption, custody and
operational governance remain unvalidated.

## 9. Course connections and presentation

Utility, emission, scarcity, sinks, incentive alignment, bootstrapping,
network effects, governance, interoperability, on/off-chain separation and
product-market fit are the course concepts identified in the PDF (pp. 11–12).
Explain the difference between observed prototype state and hypothetical pilot
economics. The core narrative is earn -> spend -> burn; the purpose is campus
engagement rather than investment. Show the lifetime-cap and inventory
constraint and describe the daily/monthly caps and non-transferability as
proposed improvements, not features of the currently tested release.

## 10. Decision status

Economic analysis received and integrated. Baseline settings and UI catalogue
match the PDF. No smart contract, deployment, UI or test behavior has been
changed by this documentation update. Group sign-off is still needed on the
pilot policy (especially caps, transferability, benefit budget and end of
the lifetime issuance programme). Preserve the tested demo unless a deliberate
implementation change is made and revalidated.
