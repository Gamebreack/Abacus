# Changelog

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html); see CONTRIBUTING.md (Releasing).

## [Unreleased]

### Added
- Repository scaffold.
- The `progress-display` skill: when to end a status message with a progress block, the header and checklist format, bar math, and the short-reply case.
- Validator content check `bars`: every example header bar in SKILL.md is 20 cells and matches its done/total and percent, with tests that prove it fails.

### Changed
- README links to the skill instead of copying its format.
- The `bars` check covers SKILL.md only and rejects a nonzero done count with a zero total, or done above total.
- `flow-map.md` stamp points at the commit that contains the skill.
