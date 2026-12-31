# Changelog

All notable changes to Nexus are documented here.

## [Unreleased]

### Fixed
- A corrupt `known_devices.json` no longer crashes Nexus on startup; the
  unreadable file is moved to `known_devices.json.bak` and a fresh registry
  is started.
- The registry is now saved atomically, so stopping Nexus mid-save cannot
  leave a half-written JSON file behind.
- Devices that answer an ARP request more than once are reported once per
  scan instead of once per reply.
- A scan that fails with an OS error (for example, the network interface
  disappearing) is logged and retried on the next cycle instead of crashing.
- The dashboard tolerates registry entries with missing fields (for example
  after hand-editing `known_devices.json`).

### Added
- Unit tests for the registry, notifier, and dashboard (`tests/`), plus a
  GitHub Actions CI workflow that byte-compiles all modules and runs the
  tests on Python 3.11 and 3.12.
- Issue templates and a `.gitignore` that keeps the local device registry
  and secrets out of git.

## [0.1.0] - 2026-12-31

First release: ARP-based discovery of devices on the local subnet, a
known-device registry keyed by MAC address, a Rich terminal dashboard, and
optional Telegram alerts when an unrecognized device appears.
