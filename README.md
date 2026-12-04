<p align="center"><img src="plugins/hardhat/.claude-plugin/icon.png" width="160" alt="Hardhat icon"></p>

# Hardhat for Claude 🦺

A Claude plugin for general contractors and construction teams, whether you are a one-person startup, a 20-year veteran, or a project engineer three weeks into the job.

Hardhat drafts, reviews, and tracks the paperwork that eats a builder's week: estimates, site walk reports, constructability reviews, RFIs, change orders, submittals, pay apps, meeting minutes, daily reports, master schedules (CPM, MS Project export), lookaheads, specialty and regulated work (healthcare, schools, prevailing wage, tanks and hazmat), sub rosters and bid lists, subcontract scopes, and closeout. It also handles the small-business back office and coaches people growing their careers.

See [plugins/hardhat/README.md](plugins/hardhat/README.md) for the full skill list.

## Install

### Claude Code

```bash
/plugin install hardhat --marketplace johnellis420/hardhat
```

Older Claude Code versions:

```bash
/plugin marketplace add johnellis420/hardhat
/plugin install hardhat@hardhat-marketplace
```

### Claude desktop app / claude.ai

Download `hardhat.plugin` from the Releases page (or zip the `plugins/hardhat` folder) and add it as a plugin from the app's plugin settings, if your plan and organization allow custom plugins.

## First run

```
/hardhat:start-here
```

Answer a few questions (your role, what you build, markups, tools). Every other skill reads that profile.

## Repository layout

```
.claude-plugin/marketplace.json   # lets people install straight from this repo
plugins/hardhat/
  .claude-plugin/plugin.json      # plugin manifest
  skills/<skill>/SKILL.md         # one folder per skill
  skills/<skill>/references/      # checklists, templates, glossary
  README.md
  CONNECTORS.md
```

## Contributing

Pull requests welcome, especially trade-specific scope templates, state-specific checklists (with sources), and company log formats. Keep skills tool-agnostic and never hardcode legal deadlines; point to current official sources.

## Disclaimer

Hardhat produces drafts for professional review. It is not legal, tax, or engineering advice. Verify contract terms, lien and notice deadlines, licensing, and code requirements for your jurisdiction.

## License

MIT
