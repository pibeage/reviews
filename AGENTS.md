# Development rules

Read [DATA_ACQUISITION.md](DATA_ACQUISITION.md) for the current acquisition gate and separate open-license adapter. First-party storage rules apply only to review-intel.
Work only in pibeage/reviews. Read PROJECT_STATUS.md, SOURCES.md, ARCHITECTURE.md and ROADMAP.md first. Stay in Phase 1 until pilot validation. Use synthetic fixtures exclusively in Git, including issues, logs and CI. Never commit secrets, real reviews, customer identifiers, databases or exports. Never bypass access controls. Document authorization separately from technical feasibility.

Run installation, unittest discovery and the README demo with a fresh database. Check Windows and Linux results and disclose skips. Review the diff, update status, decisions and changelog, and commit meaningful changes. Do not claim live validation from fixtures.
