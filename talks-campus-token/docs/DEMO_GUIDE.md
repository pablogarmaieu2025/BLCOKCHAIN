# Presentation demo guide

## Before the presentation

From talks-campus-token: activate the existing veil-v2 environment, run npm ci,
python -m pip install -r requirements.txt, npm run compile, then
python -m pytest -q tests veil-python/tests. The V2.1 baseline passed 41;
the redesigned release adds 9 UI checks. Record actual output, not expected claims.
Run python scripts/deploy.py --local --smoke for a separately signed rehearsal.
Run python scripts/calibration.py for the mathematical experiment. For the graph,
install matplotlib optionally and run python scripts/plot_calibration.py.
Start streamlit run app.py, open localhost:8501 and reset the demo.

## Suggested 2–3 minute walkthrough (adjust to professor's allotted time)

| Action | Expected evidence | Concept |
|---|---|---|
| Home, then My pass | Sara valid, balance zero | Permissioned credential; local state |
| Veil check-in: Sara, SG debate | Synthetic distance within threshold; +100 TALK and receipt | Off-chain oracle, authorization and issuance |
| Repeat same check-in | No new reward | Contract-enforced uniqueness (subject and event) |
| Climate talk | +100, balance 200, reputation 2 | Incentive and reputation |
| Rewards: priority ticket | 200 burned; 49 of 50 remaining | Atomic redemption, sources/sinks |
| Blockchain evidence | Lifetime minted 200; burned 200; supply zero | State and event logs, not public explorer |
| Admin: revoke Sara; scan Hackathon | Denial and no further reward | Two-store revocation; trusted issuer |

Show unknown visitor denial if time permits. The scanner shows synthetic vectors
and the credential-matching threshold; the visual sequence is explanatory,
not a real-time camera or proof that a person attended. Separate local
deployment rehearsal and UI use different ephemeral networks. A public testnet
manifest is a separate artifact only if actually produced and verified.
Do not use real student data or imply that IE/talks. has approved the project.

## What to say when questioned

- Why blockchain? Shared auditable issuance and redemption across independent
  organisers is a design hypothesis. If IE is the sole trusted operator, a
  normal database and points system may be simpler and more private.
- Who is trusted? Registrar verifies uniqueness, gates attest attendance,
  organisers set rewards, admin controls roles. Blockchain cannot verify
  physical presence or biometric accuracy.
- What is Veil? Synthetic 128-dimensional embeddings projected to 64,
  AES-GCM encryption, 2-of-3 Shamir decryption key shares in a simulated
  local process, and a simulated HMAC-linked credential ledger.
- Is the math accuracy? Projection disagreement against a raw threshold
  is not FAR/FRR on real faces. Non-injective projection is not a security proof.
- Is TALK money? Utility reward units with no euro backing or promise of
  convertibility. Lifetime cap and example prices need team economic rationale.
