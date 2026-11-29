# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html); see CONTRIBUTING.md (Releasing).

## [Unreleased]

## [0.1.0] - 2026-11-29

First release.

### Added
- **The `progress-display` skill:** ends each status message during multi-step work with a progress block: a header with a 20-cell bar, percent and current state, then a checklist of every item.
- **Validator content check `bars`:** the skill and the README each carry an example header bar, and every one is 20 cells, rounds halves up, matches its done/total and percent, and ends with a state after ` · `; `0/0` is the only zero-total form.
- **Repository tooling:** standard-library validator (frontmatter, links and the content check) with tests, pre-commit and push hooks (secret scan, `.env` and home-path guards, doc line limits), and a SHA-pinned CI workflow.
- **Docs:** README with a diagram and a sample, `flow-map.md`, CONTRIBUTING, SECURITY, the MIT LICENSE, and issue and pull request templates.

[Unreleased]: https://github.com/Gamebreack/Abacus/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/Gamebreack/Abacus/releases/tag/v0.1.0
