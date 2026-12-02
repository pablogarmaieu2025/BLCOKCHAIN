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
  experiment. The hardened V2 contracts and original UI flow were retained at V2.1.
  The 41 tests and signed local rehearsal passed on Pablo's Mac and GitHub CI.
- Consolidated release: Luca's seven-page UI and Rastin's explainer integrated.
  GitHub push and pull request workflows passed all 50 tests at 2cfdf30.

Names are not inferred from filenames or accounts. The team should confirm
individual authorship and credit before submission. This is a technical
provenance record, not a substitute for individual contribution reporting.
Acknowledge ChatGPT use and relevant prompts/output according to the syllabus.
No actual testnet deployment, explorer verification or real biometric security
evaluation is claimed by this change.
- Biometric documentation (branch biometric-docs): plain-language Veil explainer
  (docs/VEIL_EXPLAINED.md, with an inline flip-rate chart) and a chart script
  (scripts/plot_calibration.py). AI-assisted (Claude); figures come from
  the existing calibration script and a synthetic Veil run. Rastin (identified in the team conversation; PR #2).

## Individual contribution confirmation (2 December 2026)

Confirmed or reported in team messages; group members should check and expand this before submission.

| Member | Work evidenced or reported | Status |
|---|---|---|
| Pablo | Repository audit, AI-assisted V2/V2.1 implementation and coordination; local testing and signed rehearsal | Baseline verified |
| Noa Keseric | Joint integration and project coordination; independent merged archive credited at team level | Individual file authorship to confirm |
| Luca Sela | Redesigned Streamlit UI and presentation of on-chain state; supplied veil-ui-redesign.zip | Integrated from supplied ZIP; 50-test CI passed, manual browser walkthrough pending |
| Rastin | Biometric explainer and projection plot, PR #2; Claude-assisted | Integrated in release candidate with accuracy edits |
| Luis | Tokenomics analysis with Carlos: utility, supply, reward and perk policy, KPIs, funding, fairness and governance | 12-page PDF received 2 December; analysis integrated in docs/TOKENOMICS.md |
| Carlos | Tokenomics analysis with Luis: utility, supply, reward and perk policy, KPIs, funding, fairness and governance | 12-page PDF received 2 December; analysis integrated in docs/TOKENOMICS.md |
| Victor | Deployment work, as reported in group chat | Public deployment evidence not received |
| Gimeno | Contributed to project architecture, assisted in running tests to verify the correctness of values and expected results, and worked on presentation preparation and the release checklist | Architecture and testing contributions reported by the team; slides pending |

AI disclosure: ChatGPT assisted in reviewing the initial source and pitch against course material, implementing contract and UI corrections, writing tests, generating the synthetic projection experiment and drafting documentation. Rastin's PR explicitly acknowledges Claude Code; other members should record their own AI tools, representative prompts, outputs used, and independent verification. This is not a claim that AI-generated code was independently authored by students. Attach the course-required disclosure before submission.

Luis and Carlos's TALK_Tokenomics.pdf was consolidated into TOKENOMICS.md with AI-assisted consistency review. Their proposed 200 TALK/day, 600 TALK/month and non-transferability are distinguished from executable settings. Individual split and AI-use details remain for the authors to confirm.
