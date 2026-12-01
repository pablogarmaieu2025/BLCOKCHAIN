# Veil, explained

How the biometric side of Veil × talks. works, what it protects, what it does not,
and why it is built this way. Plain-language companion to
[BIOMETRIC_CALIBRATION.md](BIOMETRIC_CALIBRATION.md) (the maths) and
[THREAT_MODEL.md](THREAT_MODEL.md) (the full list of limitations).

Everything here runs on **synthetic face templates**. No real faces are collected,
stored or uploaded, and none should be for the demo.

## The problem in one line

A face is a password you can never change. If a database of face templates leaks,
every student in it is exposed for life. Veil's goal is to use a face for check-in
without ever creating that database, and to make a stolen template **replaceable**.

## The pipeline

```
 photo ──► 128 numbers ──► scramble with ──► encrypt (AES-256) ──► only a hash
           (embedding)     a secret salt      key split 2-of-3      goes on the
           photo deleted   128 → 64 numbers   phone / campus /      ledger
                                              recovery vault
```

| Step | What the code does | Where | In plain words |
|---|---|---|---|
| 1. Capture | `templates.template_from_image()` turns a photo into a 128-number embedding and deletes the image | `veil/templates.py` | We keep numbers, never pictures. |
| 2. Protect | `templates.protect()` multiplies the embedding by a random 64×128 matrix generated from a secret 16-byte salt | `veil/templates.py` | The numbers are scrambled with a key only the student's wallet holds. |
| 3. Encrypt | `crypto.encrypt_template()` encrypts the protected template with AES-256-GCM | `veil/crypto.py` | Even the scrambled version is locked. |
| 4. Split the key | `crypto.split_key()` cuts the AES key into 3 Shamir shares; any 2 rebuild it | `veil/crypto.py` | Phone, campus and recovery vault each hold one piece. No single party can open it, not even the university alone. |
| 5. Anchor | `Veil.enroll()` writes `sha256(protected template + salt)` to the ledger | `veil/system.py` | The ledger holds a fingerprint that proves the template was not swapped. Never the face itself. |
| 6. Match | `Veil.verify()` rebuilds the key from phone + campus shares, checks the hash, scrambles the live scan with the same salt and compares **distance** | `veil/system.py` | Two photos of the same face are close, never identical, so we compare closeness, not hashes. |
| 7. Hand off | `TeammateFaceMatcher.identify()` returns only a student ID to the talks. door, which then calls `EventCheckIn.checkIn()` | `veil/matcher.py`, `gateway/door.py` | The smart contracts only ever learn "valid student X is at event Y". |

## What is on-chain and what is not

| Data | Stored where | Visible to |
|---|---|---|
| Photo | Nowhere (deleted after step 1) | Nobody |
| Raw 128-number embedding | Nowhere after enrolment | Nobody |
| Protected template | Encrypted, in the student's wallet app | Nobody without 2 of 3 key shares |
| Salt | Student's wallet app | The student |
| Key shares | Phone / campus HSM / recovery vault (simulated) | One holder each |
| Commitment hash | Veil ledger | Validators |
| Access events | Veil ledger, pseudonymous (no DID, no name) | Validators |
| Student wallet, pass, TALK balance | EVM contracts | Public on a public chain |

Design rule: heavy or sensitive data stays off-chain, and only a hash plus a
timestamp goes on-chain to prove it is genuine.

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

No re-scan of the face is needed, and every leaked old copy becomes useless.
(The demo's simulated scan noise keeps same-face distances far below the threshold;
real cameras would be noisier, see the next section.)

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

- Far from the threshold, scrambling almost never changes the answer.
- Right at the threshold it is close to a coin flip, whatever the dimension.
- More dimensions means less distortion, but also less "scrambling", so accuracy and
  protection pull against each other. 64 is a middle choice, not an optimised one.

These are disagreement rates against the unscrambled rule, **not** false accept or
false reject rates. Those need real faces, which this project deliberately does not use.

Reproduce:

    python scripts/calibration.py          # numbers, writes results/projection.csv
    python -m pip install matplotlib
    python scripts/plot_calibration.py     # chart, writes results/projection_flips.svg

## What this prototype does NOT prove

Said up front, because these are the right questions to ask:

- **The projection is not proven cryptography.** It reduces 128 numbers to 64; it is
  not shown to be irreversible. Security rests on keeping the salt secret.
- **The threshold (0.6) is not calibrated on real faces.** No false accept or false
  reject rates are measured.
- **No liveness check.** A printed photo could in principle pass the camera step.
- **The 2-of-3 key split is simulated.** All three shares sit in one Python process in
  the demo; a real system needs separate devices and an HSM.
- **The Veil ledger is a simulation.** It uses HMAC approvals from three named
  validators to show tamper detection, not a real distributed network.
- **The gate is trusted.** The contracts believe whatever an authorised gate reports
  (an oracle). Veil decides who the person is; it cannot prove they were physically there.

## Privacy and regulation

Facial templates used to identify someone are special-category data under GDPR
(Article 9). A real deployment would need, at minimum, explicit consent or another
lawful basis, a necessity and proportionality assessment, and a **non-biometric
alternative** (QR code or NFC student card) so that no student is forced to use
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
