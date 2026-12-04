# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
This project has no version tags or releases yet, so every change is listed
under `Unreleased`.

## [Unreleased]

### Added

- The game itself: a pygame action game in which Asterix fights the Roman army and Julius Caesar, becoming invulnerable only while under the effect of the magic potion.
- Fullscreen gameplay with keyboard movement, magic-potion pickups, lives, score tracking, and a win/lose menu that restarts with Enter and exits with Esc.
- Configurable settings in [`src/settings.py`](src/settings.py) for characters, speeds, lives, super-power duration, army size, and image/music paths. See the [Russian README](README.md#настройки) or [English README](README.en.md#settings) for examples.
- Installation, launch, and configuration instructions in the [Russian README](README.md) and the [English README](README.en.md).
- BSD 2-Clause license.
- `ROADMAP.md` describing the project's goals: easy installation on any platform and documentation in English as well as Russian (#10).
- `CHANGELOG.md` to track notable changes (#15).

### Changed

- Moved the spawn tests to [`tests/test_spawn.py`](tests/test_spawn.py) ([#51](https://github.com/AlbertSabirzianov/Asterix/pull/51)). Run `python3 -m unittest discover` from the repository root to include them in the suite.

### Fixed

- [`start.sh`](start.sh) creates or reuses the project's `.venv`, then installs dependencies and launches the game inside it (#50).
- Removed the tracked `__pycache__/` directory from the repository and added `__pycache__/` and `*.pyc` to `.gitignore` (#5).
