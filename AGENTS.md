# Public ChessPublisher distribution policy

This is the public release repository, immutable GitHub ID **1520417193**. The canonical repository is kbilyal/ChessPublisher (the migration from ChessPublisher-Releases is complete). It is not the native app source repository.

- Accept only already verified, explicitly authorized macOS DMG release assets, SHA-256 files, public release notes and documentation.
- Never commit, copy, mirror, tag or upload application source, Xcode projects, private test fixtures, signing keys, tokens or private tournament data here.
- Use `macos-v<VERSION>-b<BUILD>` and the matching versioned DMG/checksum filenames. Target a commit of this public documentation repository, not a private source revision. Do not overwrite existing release assets. All current ad-hoc builds are prereleases, not a stable Latest release.
- Update root README and `macOS/README.md` together, with link and checksum verification. Also synchronize the official website through the maintained Web repository and verify live links.
- Codex, Antigravity and human maintainers must follow the detailed release runbook in the private `kbilyal/ChessPublisher-macOS` source repository. This document does not authorize an installer or publication without the owner requesting it.
- Keep the historical Windows/Linux source separate and private, and do not republish their binaries here.

The automatically generated GitHub source archives refer only to this repository's public documentation and non-application maintenance history, not the native app source.
