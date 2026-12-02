# Veil × talks. — consolidated release candidate

A classroom prototype for authenticated campus participation and programmable
rewards. Original V1 remains in Git history. This release candidate integrates both team prototypes.

## Run locally (Python 3.12, Node 20 recommended)

From this directory:

```sh
python -m venv .venv
source .venv/bin/activate
npm ci
python -m pip install -r requirements.txt
npm run compile
python demo.py
python -m pytest -q tests veil-python/tests
streamlit run app.py
```

Windows: activate .venv using the platform-specific activation script.
The app is a trusted, ephemeral classroom simulation with synthetic identities.
Do not upload faces or use real funds. No public deployment is claimed.

## Classroom walkthrough (redesigned UI)

The CLI and Streamlit each start their own fresh local chain. Open the redesigned
seven-page interface with `streamlit run app.py` from this directory. The sidebar
selects a synthetic student and a page; it is not login or access control.

1. Home: explain the campus participation problem and the synthetic demo scope.
2. Veil check-in: select Sara and SG debate, authenticate (100 TALK).
3. Repeat the same event (0 extra), then scan Climate talk (200 total).
4. My pass: balance 200, reputation 2; Rewards: redeem the priority ticket.
5. Blockchain evidence: 200 minted, 200 burned, 0 outstanding and 49 tickets left
   if no other transactions have occurred. Show actual local receipt hashes.
6. Admin: revoke Sara and attempt Hackathon check-in; no reward.
7. Reset demo in the sidebar for a fresh local chain.

Events and rewards are illustrative, not confirmed campus partnerships. Prices
and balances are read from contracts; names and event descriptions are display
metadata. Extra UI inventory is 200 coffees (50 TALK each), 30 study rooms
(100 each), and 20 hoodies (300 each). These are proposed demo parameters,
not the final economic policy. The signed CLI smoke rehearsal remains separate.
The UI deliberately uses synthetic vectors only, no camera or real biometrics.

## Architecture

Veil synthetic vector -> protected template comparison -> local student registry
-> StudentPass eligibility -> event-scoped authorized gate -> EventCheckIn ->
TALK issuance and reputation -> Perks redemption and burn.

Four Solidity contracts implement application state. Veil's separate HMAC-linked
Python ledger simulates biometric credential commitments; it is not a real
distributed network and no cross-chain bridge is needed. The local EVM is also
a test environment. An Ethereum signing account is distinct from a Veil wallet.

## Files

- contracts/: StudentPass, CampusToken, EventCheckIn, Perks.
- gateway/: registrar, transaction wrapper and door. DemoFaceMatcher is a unit test double only.
- veil-python/veil/: the biometric group's packaged experimental implementation.
- demo.py: integrated CLI entry point.
- gateway/demo_campus.py: uniquely named shared synthetic campus fixture.
- app.py and ui/: Luca's redesigned seven-page interface, corrected security claims, contract-backed event/reward views and synthetic authentication trace.
- tests/test_ui.py: read-model regressions and seven Streamlit AppTest page-render checks.
- tests/: contract and integrated regression suites.
- veil-python/tests/: biometric and simulated ledger tests.
- scripts/deploy.py: signed local rehearsal, optional explicit testnet deployment, seeding and public manifest.
- scripts/calibration.py: synthetic random-projection experiment.
- docs/VEIL_EXPLAINED.md: plain-language guide to the biometric pipeline, its limits and the flip-rate chart.
- docs/BIOMETRIC_CALIBRATION.md and docs/CONTRIBUTIONS.md: mathematical analysis and provenance.
- docs/TOKENOMICS.md and docs/THREAT_MODEL.md: design and explicit limitations.
- docs/DEMO_GUIDE.md: presentation walkthrough and technical questions.
- docs/RELEASE_CHECKLIST.md: validated and pending release tasks.

## Signed deployment rehearsal (no public transactions)

    npm run compile
    python scripts/deploy.py --local --smoke
    python scripts/calibration.py
    python -m pytest -q tests veil-python/tests

The rehearsal generates three distinct disposable local signing keys, deploys
and checks roles, seeds two events and a perk, runs Veil matching and check-ins,
rejects duplicate rewards and redeems a perk. Local manifest addresses are
ephemeral, not explorer links. It does not reuse the Streamlit chain.

## Public Base Sepolia (optional, not executed)

Use only disposable test wallets, funded with free test ETH. Copy .env.example
to .env locally and set separate TESTNET_ADMIN_KEY and TESTNET_GATE_KEY
(and TESTNET_STUDENT_KEY for --smoke). Never commit or share keys or use real
wallets. BASE_SEPOLIA_RPC_URL defaults to https://sepolia.base.org. Confirm that
you have sufficient test ETH for fees. Run the local rehearsal first.

    python scripts/deploy.py --base-sepolia --seed

Optional --smoke also executes synthetic check-ins and redemption on the testnet.
No public write occurs without the explicit --base-sepolia flag. A manifest
records addresses, deployment/setup receipts, compiler version, constructor
arguments and explorer links. A public manifest must be archived before another
deployment. If a deployment fails before a manifest exists, inspect account
transaction history before retrying; deployment/setup transactions are not atomic.

For each deployed contract, open its BaseScan address and use Verify & Publish
with Solidity Standard JSON Input, the exact build/compiler.txt version and
build/standard-input.json, the manifest's fully qualified source and encoded
constructor arguments if requested. The compiler exports all dependency sources
and checks that recompiling the input reproduces creation bytecode. Preserve
the exact artifacts used for deployment (manifest includes SHA-256 of JSON).
Explorer verification is manual and separate from successful deployment.
The UI remains a local simulation, not a testnet frontend.

## Course defense

Session 2–3: authorization, state transitions, public vs permissioned applications,
oracle trust, explorer evidence and finality. Session 4: utility, reward, supply,
sources/sinks, distribution, farming and token necessity. Session 7: custody and
recovery; Shamir is not multisig. Session 8: privacy and regulatory uncertainty.
Sessions 10–12: shared institutional state, protocol-market fit, and admin governance.
Compare with SQL and ordinary points. Do not claim decentralization or biometric
security solely because blockchain/encryption are used.

## Release status and acknowledgement

The V2.1 baseline (7e2e840) passed 41 tests on a Mac and in GitHub CI, including signed local deployment. The redesigned UI added nine tests. All 50 passed on GitHub Actions at commit 2cfdf30 (both push and pull request workflows), including seven page-render checks. The signed local rehearsal and calibration script also passed. Complete a manual browser walkthrough before submission. Subsequent code or economic changes need revalidation. Luis and Carlos's tokenomics analysis (2 December) is integrated in [docs/TOKENOMICS.md](docs/TOKENOMICS.md). The 1,000,000 lifetime cap, 100 TALK standard reward and existing perk prices match the prototype; 200 TALK/day, 600 TALK/month and non-transferability are proposed pilot policies, not implemented. No executable behavior changed. No real ETH is required. Public testnet deployment is optional and not yet demonstrated.

V2.1 builds on V1, the tested V2 and the teammate's independent merge.
See docs/CONTRIBUTIONS.md for provenance and AI-assistance disclosure.
Students must inspect, run, understand, verify and acknowledge AI assistance per
the course syllabus. See the threat model before making presentation claims.
No real campus partnership, biometric performance or public deployment established.
