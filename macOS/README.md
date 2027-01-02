# ChessPublisher for macOS — Apple Silicon release center

**Primary desktop development focus: native macOS on Apple Silicon (ARM64).**

ChessPublisher for macOS is a native Swift and SwiftUI tournament management application built by an arbiter for arbiters and organizers.

[Official website](https://chess-publisher.org/) · [Tournament Hub](https://chess-publisher.org/tournaments) · [Download v1.3.6 (Build 27) Preview DMG](https://github.com/kbilyal/ChessPublisher/releases/download/macos-v1.3.6-b27/ChessPublisher-macOS-1.3.6-27.dmg) · [Release page](https://github.com/kbilyal/ChessPublisher/releases/tag/macos-v1.3.6-b27) · [Arbiter feedback](https://github.com/kbilyal/ChessPublisher/issues/1) · [ChessPublisher Web](https://chess-publisher.org/app/)

## Current preview release

| Item | Details |
| --- | --- |
| Version / Build | **1.3.6 (Build 27)** — Apple Silicon Preview |
| Platform | Apple Silicon (M-series), `arm64` |
| Minimum OS | macOS 26.0 or later |
| Download | [ChessPublisher-macOS-1.3.6-27.dmg](https://github.com/kbilyal/ChessPublisher/releases/download/macos-v1.3.6-b27/ChessPublisher-macOS-1.3.6-27.dmg) |
| File size | `55,052,877` bytes (`52.5 MiB`) |
| SHA-256 checksum | [ChessPublisher-macOS-1.3.6-27-SHA256.txt](https://github.com/kbilyal/ChessPublisher/releases/download/macos-v1.3.6-b27/ChessPublisher-macOS-1.3.6-27-SHA256.txt) (`af223fedf1060b6b2e59c9edd21903eb9f79b3e54882da498991f0dab9469add`) |
| Signing / Notarization | **Ad-hoc signed preview (not Apple Developer ID signed or notarized)** |
| Bundled pairing engines | Gacrux `1.12.66` and native `arm64` BBP `6.0.0` |
| Automatic updates | Sparkle `2.11.1` framework integrated (live `appcast.xml` held until Developer ID signing is installed) |
| Intel Mac version | Not announced |
| FIDE endorsement | Not claimed |

Previous preview releases remain preserved in [GitHub Releases](https://github.com/kbilyal/ChessPublisher/releases) (including [macos-v1.3.6-b26](https://github.com/kbilyal/ChessPublisher/releases/tag/macos-v1.3.6-b26), [macos-v1.3.6-b24](https://github.com/kbilyal/ChessPublisher/releases/tag/macos-v1.3.6-b24), [macos-v1.3.6-b22](https://github.com/kbilyal/ChessPublisher/releases/tag/macos-v1.3.6-b22), [macos-v1.3.3-b19](https://github.com/kbilyal/ChessPublisher/releases/tag/macos-v1.3.3-b19), [macos-v1.3.2-b18](https://github.com/kbilyal/ChessPublisher/releases/tag/macos-v1.3.2-b18), [macos-v1.3.1-b17](https://github.com/kbilyal/ChessPublisher/releases/tag/macos-v1.3.1-b17), [macos-v1.3.0-b16](https://github.com/kbilyal/ChessPublisher/releases/tag/macos-v1.3.0-b16), [macos-v1.3.0-b15](https://github.com/kbilyal/ChessPublisher/releases/tag/macos-v1.3.0-b15) and [macos-v1.3.0-b14](https://github.com/kbilyal/ChessPublisher/releases/tag/macos-v1.3.0-b14)). The macOS distribution repository contains no native application source. [ChessPublisher Web](https://chess-publisher.org/app/) and [Tournament Hub](https://chess-publisher.org/tournaments) remain supported separately. The native macOS source remains private; public distribution uses verified release assets.

## Installation & Gatekeeper instructions (preview build)

Because this preview build is **ad-hoc signed and not notarized**, macOS Gatekeeper may block opening it on first launch.

1. Download [ChessPublisher-macOS-1.3.6-27.dmg](https://github.com/kbilyal/ChessPublisher/releases/download/macos-v1.3.6-b27/ChessPublisher-macOS-1.3.6-27.dmg).
2. Verify the SHA-256 checksum in Terminal:
   ```bash
   shasum -a 256 ~/Downloads/ChessPublisher-macOS-1.3.6-27.dmg
   ```
   Expected value: `af223fedf1060b6b2e59c9edd21903eb9f79b3e54882da498991f0dab9469add`
3. Open the DMG and drag **ChessPublisher.app** into **Applications**.
4. Right-click (Control-click) **ChessPublisher.app** in **Applications** → **Open** → **Open**.  
   If macOS still blocks launch, open **System Settings → Privacy & Security**, scroll to the blocked notice for ChessPublisher, and click **Open Anyway**.

## What’s new in 1.3.6 (Build 27)

- Choose **View → Appearance → System, Light or Dark** in either workspace. System follows macOS.
- Import team rosters from Excel or CSV and reuse tournament settings with presets.
- Use additional team scoring options, board prizes, lineup sheets and result slips.
- Improved handling of tied teams in Chess-Results exports and retries when publishing to Tournament Hub.

## Included from 1.3.6 (Build 26)

- Combined Individual and Team preview in one Apple Silicon app. Team tournaments keep separate `.cpteam` files.
- File → Save stays available while a team tournament is open and writes unsaved Setup, Tie-Breaks, Schedule and Pin Board edits.
- Closing a team tournament, the window, or the app asks Save, Don't Save or Cancel when team changes are unsaved.
- Team Setup includes Tournament Type and FIDE rating-list selection. Pairing, lineup, result entry and round close follow the streamlined team workflow.
- Individual Swiss, Berger and TRF behavior remain unchanged. No FIDE Technical Acceptance or Endorsement is claimed.

## Included from 1.3.6 (Build 24)

- Quick Add and Add Manually now include FIDE ID, sex and birth date. Only the name is required.
- The host federation is selected by default and listed first in every federation picker.
- Birth dates use the TRF `YYYY/MM/DD` form. A year or partial date is accepted only for players with a FIDE ID.
- Added the Best Local Player special prize. Mark local players in the Starting List.
- Fixed clipped Bulk Participation, Participation, Arbiter record, Players XML export and rating list sheets.
- Pairing, tie-break order and TRF behavior are unchanged.

## Included from 1.3.6 (Build 22)

- Corrected Koya calculations after annulments in multi-cycle Berger events and 3–2–1 scoring for played losses versus unplayed rounds.
- Improved handling of imported tournament data and recovery after a pairing engine timeout.
- Keep the native tournament for official standings after annulments. A rating file alone may not preserve the arbiter’s ruling.

## Included from 1.3.5 (Build 21)

- **Arbiter-Workflow Sidebar Reorganization:** Groups the native SwiftUI sidebar into three subtle workflow sections (**PREPARATION**: Tournament Setup, Tie-Breaks, Schedule, Players; **TOURNAMENT**: Pairings & Results, Standings, Special Prizes; **OUTPUT**: Publishing, Export & Print), preserving player counts, round indicators, prize counts, SF Symbols, engine status, and light/dark native macOS appearance.
- **Cloud Tournaments under File & Organizer Account in Settings:** Removes **Cloud Tournaments** from the sidebar while preserving full Cloud functionality under **File → My Cloud Tournaments…** (`⇧⌘O`), **Upload Tournament to Cloud**, and **Download Latest from Cloud** (opening as a clean sheet); moves Google sign-in, Switch Account, Sign Out, and Account Recovery into native **Settings → Account** (`⌘,`) alongside **Updates**; protects Settings from `⌘W` closing the tournament; persists sidebar selection across restarts; aligns `View` shortcuts (`⌘1`–`⌘0`); and synchronizes the bundled Arbiter's Manual.
- **FIDE C.07 Tie-Break Compliance & Gacrux Parity Fixes:** Rejects unsupported `AOB/P`; fixes `KS` percentage `1...9` encoding; isolates repeated `DE`/`DE/P` values; validates multi-separator dates in `usesAugust2024TieBreakRules`; categorizes `"F"` unconditionally as category `1` for 3–1–0 FPB; adds per-criterion `validFrom2026` overrides in `TieBreakBreakdown`; infers `.legacy` for pre-`2026-03-01` `042` dates and preserves empty `212 PTS` in `TRFCodec`; aligns `GacruxEngine` `/V2024`/`/V2026` defaults; aligns tied `=` ranks in printed standings; and passes full tie-break context into `ResultCorrectionEngine.previewCorrection`.

## Included from 1.3.4 (Build 20), 1.3.3 (Build 19), 1.3.2 (Build 18), 1.3.1 (Build 17), and 1.3.0 (Builds 14–16)

- **Sidebar Navigation Order (1.3.4 Build 20):** Earlier cosmetic sidebar reorder superseded by the grouped arbiter-workflow sidebar in 1.3.5 (Build 21).

- **Tie-Break Accuracy, Workspace Responsiveness & Hub Regulations (1.3.3 Build 19):** Fixed option resets (`countForfeits = false`, `unratedRating = 0`, Koya limits) on TRF-imported criteria, per-criterion `validFrom2026` evaluation, and explicit `/V2026` / `/V2024` Gacrux alignment; moved `Export & Print` / `Customize Export` PDF & TRF previews off the main thread, switched `Pairings & Results` to fast score-only updates, added O(1) lookups in `Players` and `Inspector`, revision-keyed `AppState` caches, and coalesced workspace saves; and added Replace/Remove workflows for Hub regulations attachments.
- **Tournament Officials, Pin Board, FIDE Reports & Multi-Authority Rating Lists (1.3.2 Build 18):** Dedicated **Chief arbiter**, **Deputy chief arbiter**, and multiline **Arbiter(s)** fields across Setup, `.TUNX`, Chess-Results XML, and Hub; unified **Pin Board**; timezone-neutral Hub round schedules; native FIDE Title Norm (`IT1`), Arbiter Norm (`FA1`/`IA1`), and `IT3` PDF/ZIP reports; and separated FIDE, National Federation, and Custom rating databases.
- **Workspace performance (1.3.1 Build 17):** Manual Pairing reuses scores, prior opponents, and forbidden pairs while editing; reduced repeated calculations across standings, report previews, bulk participation, schedule planning, and Cloud library rows.
- **Security & cached-account hardening:** Ephemeral, cookie-free, non-caching, redirect-blocking TLS 1.2+ sessions for Cloud, Hub, Chess-Results, and FIDE downloads; automatic purge of legacy HTTP caches/cookies and revoked credentials on HTTP 401; `ThisDeviceOnly` Keychain and atomic `0600`/`0700` encrypted local vault & APFS-safe SHA-256 `Cloud Recovery` folders; strict HTTPS + allowlisted-host external URL validation; `HubAPI` path-traversal & CR/LF header/token guards; and ZIP option/glob injection guards.
- **Organizer account isolation & unified Publishing workspace:** Server-verified Google sign-in, strict account isolation for downloaded Cloud copies and recovery snapshots, Account Recovery for legacy credentials, unified **Publishing** sidebar item for **Chess-Results** (`⌘8`) and **Tournament Hub** (`⌘9`) with independent persistent identities, fresh Hub browser navigation, and cached standings.
- **Manual Pairing Mode & Forbidden Pairings:** Interactive Manual Pairing workspace and Forbidden Pairings rules integrated with Gacrux `1.12.66`, BBP `6.0.0`, constrained Berger Round Robin schedules, and Cloud/Hub snapshots.
- **FIDE compliance, rating & pairing hardening:** Unified FIDE C.07 (2026) / MTB26 `TieBreakRegistry`, Baku C.04.7 acceleration, BBP `6.0.0` integrity gates, explicit FIDE Mode + 7-class PIBE audit trail, complete Gacrux/BBP process-output draining, per-category FIDE B.02 `sk`/`rk`/`bk` K-factor isolation, lossless TRF26/TRF16/TRF06 support, and synchronized offline Arbiter's Manual.
- **Included from 1.3.0 (Builds 14–15):** ChessPublisher Online Hub & live Worker alignment, Chess-Results `/unlink` + `/delete-authorize` & TNR conflict resolution, FIDE rating-list cycle hardening, **Other** menu & DGT PGN Skeleton export (`⇧⌘D`), Fixed Board Assignment, and Special Prizes cutoffs & policies.
- **Known limits before full production release:** Apple Developer ID signing/notarization (and live Sparkle in-place updates) are pending certificate installation; perform a dry run with venue printers and DGT LiveChess / Lichess Broadcaster before round 1.

## Arbiters and organizers: feedback

We welcome real tournament scenarios, reproducible issues, and feedback in the [public feedback thread](https://github.com/kbilyal/ChessPublisher/issues/1). Avoid including confidential player data.

**Project website:** https://chess-publisher.org/ · **Tournament Hub:** https://chess-publisher.org/tournaments
