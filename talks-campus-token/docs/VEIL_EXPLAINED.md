# Veil, explained

How the biometric side of Veil × talks. works, what it protects, what it does not,
and why it is built this way. Plain-language companion to
[BIOMETRIC_CALIBRATION.md](BIOMETRIC_CALIBRATION.md) (the maths) and
[THREAT_MODEL.md](THREAT_MODEL.md) (the full list of limitations).

Everything here runs on **synthetic face templates**. No real faces are collected,
stored or uploaded, and none should be for the demo.

## The problem in one line

Unlike passwords, facial characteristics are difficult to replace after a leak.
Veil explores a revocable protected credential and avoidance of a central raw-image
store. Exposure of biometric information can remain harmful even after revocation.

## The pipeline

```
 synthetic 128-number template ──► scramble with ──► encrypt (AES-256) ──► only a hash
           (embedding)     a secret salt      key split 2-of-3      goes on the
           simulated input 128 → 64 numbers   phone / campus /      ledger
                                              recovery vault
```

| Step | What the code does | Where | In plain words |
|---|---|---|---|
| 1. Capture | `templates.simulated_template()` generates a synthetic 128-number embedding; optional image extraction is not used in the classroom demo | `veil/templates.py` | No camera or real photos are used. |
| 2. Protect | `templates.protect()` multiplies the embedding by a random 64×128 matrix generated from a secret 16-byte salt | `veil/templates.py` | The salt determines the projection; the demo stores the credential in the same process. |
| 3. Encrypt | `crypto.encrypt_template()` encrypts the protected template with AES-256-GCM | `veil/crypto.py` | Even the scrambled version is locked. |
| 4. Split the key | `crypto.split_key()` cuts the AES key into 3 Shamir shares; any 2 rebuild it | `veil/crypto.py` | The intended independent holders each receive a share; the demo co-locates them, so a process compromise defeats this separation. |
| 5. Anchor | `Veil.enroll()` writes `sha256(protected template + salt)` to the ledger | `veil/system.py` | The ledger holds a fingerprint that proves the template was not swapped. Never the face itself. |
| 6. Match | `Veil.verify()` rebuilds the key from phone + campus shares, checks the hash, scrambles the live scan with the same salt and compares **distance** | `veil/system.py` | Two photos of the same face are close, never identical, so we compare closeness, not hashes. |
| 7. Hand off | `TeammateFaceMatcher.identify()` returns only a student ID to the talks. door, which then calls `EventCheckIn.checkIn()` | `veil/matcher.py`, `gateway/door.py` | The EVM check-in receives the wallet address and event ID from an authorized gate; this is an attestation, not proof of presence. |

## What is on-chain and what is not

| Data | Stored where | Visible to |
|---|---|---|
| Photo | Not collected in classroom demo | Nobody in demo |
| Raw 128-number embedding | Synthetic vector retained in DemoCampus.raw | Trusted local process |
| Protected template | Encrypted credential in demo memory | Local process; intended wallet and threshold-key holders |
| Salt | Credential object in local memory | Local process |
| Key shares | Phone / campus HSM / recovery vault (simulated) | Co-located in the demo |
| Commitment hash | Veil ledger | Validators |
| Access events | Veil ledger, pseudonymous (no DID, no name) | Validators |
| Student wallet, pass, TALK balance | EVM contracts | Public on a public chain |

The Veil Python ledger contains pseudonymous commitments, access metadata, hashes and timestamps. It is not the EVM. The EVM exposes addresses, opaque subject keys, event IDs, balances, and transaction/event history. No raw or protected biometric vectors are intentionally submitted to the EVM; public state is linkable.

## Why the template is "cancellable"

If a phone is lost, `Veil.revoke_and_reissue()` picks a **new salt**. Same face,
new scramble, so the new protected template looks unrelated to the old one. The old
commitment is revoked on the ledger, and the old wallet's key share no longer fits.

Measured on a synthetic face (normalised templates, threshold 0.6):

| Check | Result |
|---|---|
| Same face, new scan | match, distance 0.23 |
| Different face | no match, distance 1.38 |
| Old vs new protected template after re-issue | distance 1.33 (looks like a different person) |
| Old wallet after revoke | rejected: "wallet key no longer valid" |
| New wallet, same face | match, distance 0.24 |

Reissue explicitly needs the original raw embedding (retained for the synthetic demo), or a new enrollment. The demo rejects the old credential after revocation; it does not prove that every leaked copy is harmless or that old and new representations are unlinkable. The numerical example above was reported by the contributor for a synthetic run; salts are random, so exact distances vary.

## The trade-off: scrambling costs accuracy near the threshold

Projecting 128 numbers down to 64 roughly preserves distances
(Johnson–Lindenstrauss), which is why matching still works. But "roughly" matters
right at the decision line. For a pair at raw distance *d*, the protected distance
is *d* × a random factor, and `k·(D/d)² ~ χ²(k)`. So the chance that scrambling flips
the accept/reject decision can be computed exactly, and we check it by simulation:

```mermaid
xychart-beta
    title "Chance scrambling flips the decision (%), threshold 0.6"
    x-axis "Raw distance between the two templates" [0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80]
    y-axis "Flip rate (%)" 0 --> 55
    line [0.0, 0.4, 5.1, 21.2, 46.7, 29.5, 13.8, 5.8, 2.2]
    line [0.0, 0.0, 1.2, 14.2, 47.6, 20.5, 5.5, 1.1, 0.2]
    line [0.0, 0.0, 0.3, 9.9, 48.1, 15.1, 2.4, 0.2, 0.0]
```

Lines from widest to narrowest peak: 32, 64 (Veil) and 96 dimensions. A labelled
version with simulated points: `python scripts/plot_calibration.py`.

Chance the protected match disagrees with the raw match (threshold 0.6):

| Raw distance | 32 dims | **64 dims (Veil)** | 96 dims | 128 dims |
|---:|---:|---:|---:|---:|
| 0.50 | 5.1% | **1.2%** | 0.3% | 0.1% |
| 0.55 | 21.2% | **14.2%** | 9.9% | 7.0% |
| 0.60 | 46.7% | **47.6%** | 48.1% | 48.3% |
| 0.65 | 29.5% | **20.5%** | 15.1% | 11.4% |
| 0.70 | 13.8% | **5.5%** | 2.4% | 1.1% |

What this shows:

- For the shown ideal-model distances sufficiently far from the threshold, the disagreement probability decreases.
- Right at the threshold it is close to a coin flip, whatever the dimension.
- More dimensions generally reduce distortion away from the threshold and reduce dimensionality reduction. This is not a measured privacy/security trade-off. 64 is an illustrative, not optimised, choice.

These are disagreement rates against the unscrambled rule, **not** false accept or
false reject rates. Those need real faces, which this project deliberately does not use.

Reproduce:

    python scripts/calibration.py          # numbers, writes results/projection.csv
    python -m pip install matplotlib
    python scripts/plot_calibration.py     # chart, writes results/projection_flips.svg

## What this prototype does NOT prove

Said up front, because these are the right questions to ask:

- **The projection is not proven cryptography.** It reduces 128 numbers to 64; it is
  not shown to be irreversible. The salt and encryption key are sensitive; neither secrecy nor dimension reduction alone proves security.
- **The threshold (0.6) is not calibrated on real faces.** No false accept or false
  reject rates are measured.
- **No liveness check.** A printed photo could in principle pass the camera step.
- **The 2-of-3 key split is simulated.** All three shares sit in one Python process in
  the demo; a real system needs separate devices and an HSM.
- **The Veil ledger is a simulation.** It uses HMAC approvals from three named
  validators to show tamper detection, not a real distributed network.
- **The gate is trusted.** The contracts believe whatever an authorised gate reports
  (an oracle). Veil reports a probabilistic synthetic match; it cannot prove physical presence.

## Privacy and regulation

A real biometric identification deployment would require institutional review of GDPR Article 6 lawful basis and a valid Article 9 condition, necessity/proportionality, a DPIA where required, and a **non-biometric alternative** (QR code or NFC student card) so that no student is forced to use
their face to earn TALK or enter an event. The contracts already work with any
matcher, so a QR or card gate can plug into the same `Door` without changes.

## Design notes

- **Shamir is not multisig.** Shamir splits one decryption key into pieces that are
  recombined; multisig needs several independent signatures on a transaction. Veil
  uses Shamir to protect a decryption key, not to sign anything on-chain.

## Possible next steps (not done)

- Anchor Veil commitments in a contract on Base instead of the simulated ledger, so
  the project uses one chain, not two.
- Calibrate the threshold on an approved, consented dataset and report FAR/FRR.
- Add a liveness check and a QR/NFC fallback gate.
