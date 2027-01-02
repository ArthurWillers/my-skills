# Attribution (security)

This skill combines a light coding checklist with an explicit full-audit workflow adapted from two MIT-licensed projects:

- **Cloudflare `security-audit-skill`** (MIT License, Copyright (c) 2025-2026 Cloudflare, Inc.), https://github.com/cloudflare/security-audit-skill
  Full Audit Mode phases, deterministic coverage ledger, attack-class catalog, independent adversarial validation, strict separation between `confirmed` and `needs_validation`, diff review mode, and sandbox safety rules.
- **Addy Osmani `agent-skills` (`security-and-hardening`)** (MIT License, Copyright (c) 2025 Addy Osmani), https://github.com/addyosmani/agent-skills
  Light Mode structure (STRIDE threat model first, Always/Ask/Never rules) and hardening controls for SSRF, uploads, derived destructive paths, supply chain, and privacy.

## Conceptual References (No Text Copied)

- **Trail of Bits** (CC-BY-SA-4.0): concepts of variant analysis (checking sibling code after confirming a root cause) and reviewing insecure defaults. Ideas only; all text is original.
- **OWASP Top 10 (2025)**, **OWASP ASVS**, and **OWASP Top 10 for LLM Applications (2025)**.
