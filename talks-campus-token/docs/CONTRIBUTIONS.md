# Contributions and provenance

- Original talks. token team: four Solidity contracts, token gateway, rewards,
  participation reputation and perk redemption.
- Original Veil team: protected embeddings, encryption, Shamir sharing,
  simulated permissioned ledger, matcher adapter and standalone visualization.
- Teammate's independent merged archive (veil-talks-merged-2.zip, supplied by
  the group): integration approach, separate deploy.py local rehearsal,
  seeding and explorer/constructor-argument manifests, Standard JSON compiler
  export, correct-recipient and calldata privacy tests, calibration concern.
- AI-assisted V2 (branch veil-talks-v2, through commit 1dc3bcd): contract
  hardening, stable subjects and recovery, bounded issuance, scoped gates,
  inventory fixes, integrated UI, tests and documentation. Student ran all 36
  tests successfully locally and supplied output, plus successful CLI and UI startup.
- V2.1: AI-assisted adaptation of the teammate's deployment and verification
  tooling to the hardened V2 contracts, separate signing roles, receipt
  evidence, two additional integration regressions and synthetic projection
  experiment. The original contracts and original UI flow are retained.
  New EVM and deployment tests require execution on the group's environment.

Names are not inferred from filenames or accounts. The team should confirm
individual authorship and credit before submission. This is a technical
provenance record, not a substitute for individual contribution reporting.
Acknowledge ChatGPT use and relevant prompts/output according to the syllabus.
No actual testnet deployment, explorer verification or real biometric security
evaluation is claimed by this change.
- Biometric documentation (branch biometric-docs): plain-language Veil explainer
  (docs/VEIL_EXPLAINED.md, with an inline flip-rate chart) and a chart script
  (scripts/plot_calibration.py). AI-assisted (Claude); figures come from
  the existing calibration script and a synthetic Veil run. Author to confirm.
