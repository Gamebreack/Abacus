# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html); see [CONTRIBUTING.md](CONTRIBUTING.md) (Releasing).

## [Unreleased]

## [0.2.0] - 2026-11-29

### Changed
- **Breaking:** the skill is renamed from `progress-display` to `abacus` to match the repository (folder `skills/abacus/`, invoked as `/abacus`). Reinstall or relink it under the new name.

## [0.1.0] - 2026-11-29

First release.

### Added
- **The `progress-display` skill:** ends each status message during multi-step work with a progress block: a header with a 20-cell bar, percent and current state, then a checklist of every item.
- **Validator content check `bars`:** checks the example header bar in the skill and in the README: 20 cells, halves rounded up, matching done/total and percent, and a state after ` · `. `0/0` is the only zero-total form.
- **Repository tooling:** standard-library validator (frontmatter, links, content check) with tests; pre-commit and push hooks (secret scan, `.env` and home-path guards, doc line limits); a SHA-pinned CI workflow.
- **Docs:** README with a diagram and a sample, `flow-map.md`, CONTRIBUTING and SECURITY, the MIT LICENSE, and issue and pull request templates.

[Unreleased]: https://github.com/Gamebreack/Abacus/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/Gamebreack/Abacus/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Gamebreack/Abacus/releases/tag/v0.1.0
